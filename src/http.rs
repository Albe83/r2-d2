//! HTTP entry point for LiteLLM.

use axum::{Json, Router, extract::rejection::JsonRejection, http::StatusCode, routing::post};
use serde_json::{Value, json};

use crate::decision;
use crate::llama::{LlamaClient, ReadError};
use crate::prompt::PromptProfile;
use crate::systemone::{Request, Response};
use axum::extract::State;

#[derive(Clone)]
struct AppState {
    client: LlamaClient,
    prompt_profile: PromptProfile,
}

pub(crate) fn router(client: LlamaClient, prompt_profile: PromptProfile) -> Router {
    Router::new()
        .route("/v1/systemone", post(handle))
        .with_state(AppState {
            client,
            prompt_profile,
        })
}

type ApiError = (StatusCode, Json<Value>);

fn error(status: StatusCode, message: impl Into<String>) -> ApiError {
    (status, Json(json!({"error": message.into()})))
}

fn inference_error(err: ReadError) -> ApiError {
    match err {
        ReadError::Timeout => error(StatusCode::GATEWAY_TIMEOUT, "Inference timed out"),
        ReadError::Unavailable => error(StatusCode::BAD_GATEWAY, "Inference request failed"),
        ReadError::InvalidReadout => {
            error(StatusCode::BAD_GATEWAY, "Invalid inference probabilities")
        }
    }
}

async fn handle(
    State(state): State<AppState>,
    body: Result<Json<Value>, JsonRejection>,
) -> Result<Json<Response>, ApiError> {
    let Json(value) = body.map_err(|e| error(e.status(), e.body_text()))?;
    // Serde also accepts positional arrays for structs. System One requires an object.
    if !value.is_object() {
        return Err(error(
            StatusCode::UNPROCESSABLE_ENTITY,
            "Expected a JSON object",
        ));
    }
    let request: Request = serde_json::from_value(value)
        .map_err(|e| error(StatusCode::UNPROCESSABLE_ENTITY, e.to_string()))?;
    request
        .validate()
        .map_err(|e| error(StatusCode::UNPROCESSABLE_ENTITY, e))?;
    decision::decide(&state.client, state.prompt_profile, request)
        .await
        .map(Json)
        .map_err(inference_error)
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn maps_backend_errors_to_gateway_responses() {
        for (error, expected) in [
            (ReadError::Timeout, StatusCode::GATEWAY_TIMEOUT),
            (ReadError::Unavailable, StatusCode::BAD_GATEWAY),
            (ReadError::InvalidReadout, StatusCode::BAD_GATEWAY),
        ] {
            let (status, Json(payload)) = inference_error(error);
            assert_eq!(status, expected);
            assert!(!payload["error"].as_str().unwrap().is_empty());
        }
    }

    async fn start() -> (reqwest::Client, String) {
        let socket = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
        let url = format!("http://{}/v1/systemone", socket.local_addr().unwrap());
        let backend = LlamaClient::new(crate::config::LlamaConfig {
            url: "http://127.0.0.1:1/v1/chat/completions".parse().unwrap(),
            timeout: std::time::Duration::from_secs(30),
            model: crate::config::DEFAULT_LLAMA_MODEL.into(),
            reasoning_effort: crate::config::ReasoningEffort::None,
            sampling: crate::config::SamplingConfig::default(),
        })
        .unwrap();
        tokio::spawn(async move {
            axum::serve(socket, router(backend, PromptProfile::R2d2V1))
                .await
                .unwrap()
        });
        (reqwest::Client::new(), url)
    }

    #[tokio::test]
    async fn loopback_rejects_invalid_requests() {
        let (client, url) = start().await;
        let choices: serde_json::Map<String, Value> =
            (0..27).map(|i| (i.to_string(), Value::Null)).collect();
        for questions in [
            json!({}),
            json!({"q":{"type":"unknown","instructions":"x"}}),
            json!({"q":{"type":"noul"}}),
            json!({"q":{"type":"noul","instructions":"x","extra":true}}),
            json!({"q":{"type":"choice","instructions":"x","criteria":{"a":null}}}),
            json!({"q":{"type":"choice","instructions":"x","criteria":choices}}),
            json!({"q":{"type":"score","instructions":"x","criteria":["x"]}}),
            json!({"q":{"type":"score","instructions":"x","criteria":vec!["x";11]}}),
        ] {
            let body = json!({"model":"m","state":"s","questions":questions});
            let res = client.post(&url).json(&body).send().await.unwrap();
            assert_eq!(res.status(), StatusCode::UNPROCESSABLE_ENTITY, "{body}");
            assert!(res.json::<Value>().await.unwrap()["error"].is_string());
        }
        let malformed = client
            .post(&url)
            .header("content-type", "application/json")
            .body("{")
            .send()
            .await
            .unwrap();
        assert_eq!(malformed.status(), StatusCode::BAD_REQUEST);
        let plain = client.post(&url).body("{}").send().await.unwrap();
        assert_eq!(plain.status(), StatusCode::UNSUPPORTED_MEDIA_TYPE);
    }
}
