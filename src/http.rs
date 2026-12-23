//! HTTP entry points for LiteLLM.

use axum::{Json, Router, extract::State};

use crate::decision::DecisionError;
use crate::llama::LlamaClient;
use crate::systemone::{Request, Response};

pub(crate) fn router(_client: LlamaClient) -> Router {
    Router::new()
}

/// Planned handler for POST /v1/systemone.
pub(crate) async fn handle(
    _client: State<LlamaClient>,
    _request: Json<Request>,
) -> Result<Json<Response>, DecisionError> {
    Err(DecisionError::NotImplemented)
}
