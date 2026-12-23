//! HTTP entry point for LiteLLM.

use axum::{Json, Router, extract::rejection::JsonRejection, http::StatusCode, routing::post};
use serde_json::{Value, json};

use crate::decision;
use crate::systemone::{Request, Response};

pub(crate) fn router() -> Router {
    Router::new().route("/v1/systemone", post(handle))
}

type ApiError = (StatusCode, Json<Value>);

fn error(status: StatusCode, message: impl Into<String>) -> ApiError {
    (status, Json(json!({"error": message.into()})))
}

async fn handle(body: Result<Json<Value>, JsonRejection>) -> Result<Json<Response>, ApiError> {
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
    Ok(Json(decision::decide(request)))
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    async fn start() -> (reqwest::Client, String) {
        let socket = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
        let url = format!("http://{}/v1/systemone", socket.local_addr().unwrap());
        tokio::spawn(async move { axum::serve(socket, router()).await.unwrap() });
        (reqwest::Client::new(), url)
    }

    #[tokio::test]
    async fn fixed_answers_preserve_keys_and_order() {
        let (client, url) = start().await;
        let mut body = json!({
            "model":"test", "state":"first state", "questions":{
                "route":{"type":"choice","instructions":"choose","criteria":{"z":null,"a":"other"}},
                "ok":{"type":"noul","instructions":"yes?"},
                "level":{"type":"score","instructions":"rate","criteria":["low","high"]}
            }
        });
        let expected = json!({
            "model":"test","answers":{
                "route":{"type":"choice","choice":"z","probabilities":{"z":1.0,"a":0.0},"confidence":1.0},
                "ok":{"type":"noul","noul":0.5},
                "level":{"type":"score","score":0.0,"legend":{"0":"low","1":"high"},
                         "probabilities":{"0":1.0,"1":0.0},"confidence":1.0}
            },"usage":{"input_tokens":0,"output_tokens":0}
        });
        for state in ["first state", "different text"] {
            body["state"] = json!(state);
            let result = client.post(&url).json(&body).send().await.unwrap();
            assert_eq!(result.status(), StatusCode::OK);
            assert_eq!(result.json::<Value>().await.unwrap(), expected);
        }
    }

    #[tokio::test]
    async fn rejects_invalid_requests() {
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
