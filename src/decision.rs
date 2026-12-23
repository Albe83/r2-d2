//! Evaluate the questions in one System One request.

use crate::llama::LlamaClient;
use crate::systemone::{Request, Response};

#[derive(Debug)]
pub(crate) enum DecisionError {
    NotImplemented,
}

pub(crate) async fn decide(
    _client: &LlamaClient,
    _request: Request,
) -> Result<Response, DecisionError> {
    Err(DecisionError::NotImplemented)
}
