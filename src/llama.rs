//! Outbound HTTP client for the local llama.cpp server.

use crate::prompt::Label;
use std::collections::HashMap;

#[derive(Clone)]
pub(crate) struct LlamaClient {
    base_url: reqwest::Url,
}

pub(crate) struct Observation {
    pub(crate) probabilities: HashMap<char, f64>,
    pub(crate) input_tokens: u64,
    pub(crate) output_tokens: u64,
}

#[derive(Debug)]
pub(crate) enum ReadError {
    NotImplemented,
}

impl LlamaClient {
    pub(crate) fn new(base_url: reqwest::Url) -> Self {
        Self { base_url }
    }

    pub(crate) async fn read(
        &self,
        _model: &str,
        _prompt: &str,
        _labels: &[Label],
    ) -> Result<Observation, ReadError> {
        Err(ReadError::NotImplemented)
    }
}
