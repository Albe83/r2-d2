//! Native llama.cpp /completion client. Only the distribution drives the decision.

use std::{collections::HashMap, time::Duration};

use reqwest::{Client, Url};
use serde::Deserialize;
use serde_json::json;

use crate::prompt::Label;

#[derive(Clone)]
pub(crate) struct LlamaClient {
    http: Client,
    endpoint: Url,
}

#[derive(Debug)]
pub(crate) struct Observation {
    pub(crate) probabilities: HashMap<char, f64>,
    pub(crate) input_tokens: u64,
    pub(crate) output_tokens: u64,
}

#[derive(Debug, PartialEq)]
pub(crate) enum ReadError {
    Timeout,
    Unavailable,
    InvalidReadout,
}

impl From<reqwest::Error> for ReadError {
    fn from(error: reqwest::Error) -> Self {
        if error.is_timeout() {
            Self::Timeout
        } else if error.is_decode() {
            Self::InvalidReadout
        } else {
            Self::Unavailable
        }
    }
}

impl LlamaClient {
    pub(crate) fn new(endpoint: Url, timeout: Duration) -> Result<Self, reqwest::Error> {
        let http = Client::builder()
            .timeout(timeout)
            .redirect(reqwest::redirect::Policy::none())
            .retry(reqwest::retry::never())
            .build()?;
        Ok(Self { http, endpoint })
    }

    pub(crate) async fn read(
        &self,
        prompt: &str,
        labels: &[Label],
    ) -> Result<Observation, ReadError> {
        let body = completion_body(prompt, labels);
        let response = self
            .http
            .post(self.endpoint.clone())
            .json(&body)
            .send()
            .await?;
        if !response.status().is_success() {
            return Err(ReadError::Unavailable);
        }
        response.json::<Readout>().await?.extract(labels)
    }
}

fn completion_body(prompt: &str, labels: &[Label]) -> serde_json::Value {
    let letters: String = labels.iter().map(|label| label.letter).collect();
    json!({
        "prompt": prompt,
        "grammar": format!("root ::= [{letters}]"),
        "n_probs": labels.len(),
        "n_predict": 1,
        "post_sampling_probs": true,
        "stream": false,
        "temperature": 1.0,
        "top_k": 0,
        "top_p": 1.0,
        "min_p": 0.0,
        "repeat_penalty": 1.0
    })
}

#[derive(Deserialize)]
struct Readout {
    tokens_evaluated: u64,
    tokens_predicted: u64,
    completion_probabilities: [Position; 1],
}

#[derive(Deserialize)]
struct Position {
    top_probs: Vec<Candidate>,
}

#[derive(Deserialize)]
struct Candidate {
    token: char,
    prob: f64,
}

impl Readout {
    fn extract(self, labels: &[Label]) -> Result<Observation, ReadError> {
        let [position] = self.completion_probabilities;
        if self.tokens_predicted != 1 || position.top_probs.len() != labels.len() {
            return Err(ReadError::InvalidReadout);
        }

        let mut probabilities = HashMap::with_capacity(labels.len());
        let mut total = 0.0;
        for Candidate { token, prob } in position.top_probs {
            if !(0.0..=1.0).contains(&prob) || probabilities.insert(token, prob).is_some() {
                return Err(ReadError::InvalidReadout);
            }
            total += prob;
        }
        if (total - 1.0).abs() > 1e-6
            || labels
                .iter()
                .any(|label| !probabilities.contains_key(&label.letter))
        {
            return Err(ReadError::InvalidReadout);
        }
        // Correct only rounding drift after checking the complete distribution.
        for probability in probabilities.values_mut() {
            *probability /= total;
        }
        Ok(Observation {
            probabilities,
            input_tokens: self.tokens_evaluated,
            output_tokens: self.tokens_predicted,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::Value;

    fn parse(rows: Value) -> Result<Observation, ReadError> {
        let labels = ['A', 'B'].map(|letter| Label {
            letter,
            key: letter.to_string(),
        });
        let data = json!({
            "content": "A", "tokens_predicted": 1, "tokens_evaluated": 23,
            "completion_probabilities": [{"top_probs": rows}]
        });
        serde_json::from_value::<Readout>(data)
            .map_err(|_| ReadError::InvalidReadout)?
            .extract(&labels)
    }

    #[test]
    fn reads_probabilities_by_letter_instead_of_sample_or_rank() {
        let obs = parse(json!([{"token":"B","prob":0.8},{"token":"A","prob":0.2}])).unwrap();
        assert_eq!(obs.probabilities[&'A'], 0.2);
        assert_eq!(obs.probabilities[&'B'], 0.8);
        assert_eq!((obs.input_tokens, obs.output_tokens), (23, 1));
    }

    #[test]
    fn rejects_incomplete_duplicate_or_invalid_candidates() {
        for rows in [
            json!([{"token":"A","prob":1.0}]),
            json!([{"token":"A","prob":0.2},{"token":"A","prob":0.8}]),
            json!([{"token":"A","prob":0.2},{"token":"X","prob":0.8}]),
            json!([{"token":" A","prob":0.2},{"token":"B","prob":0.8}]),
            json!([{"token":"A","prob":0.2},{"token":"B","prob":0.7}]),
            json!([{"token":"A","prob":-0.1},{"token":"B","prob":1.1}]),
        ] {
            assert_eq!(parse(rows).unwrap_err(), ReadError::InvalidReadout);
        }
    }

    #[test]
    fn completion_constrains_one_token_and_preserves_prompt() {
        let prompt = "Città Alta\nAnswer:";
        let labels = ['A', 'B', 'C'].map(|letter| Label {
            letter,
            key: format!("key-{letter}"),
        });
        assert_eq!(
            completion_body(prompt, &labels),
            json!({
                "prompt":prompt,"grammar":"root ::= [ABC]","n_probs":3,
                "n_predict":1,"post_sampling_probs":true,"stream":false,
                "temperature":1.0,"top_k":0,"top_p":1.0,"min_p":0.0,"repeat_penalty":1.0
            })
        );
        let binary = completion_body(prompt, &labels[..2]);
        assert_eq!(binary["grammar"], "root ::= [AB]");
        assert_eq!(binary["n_probs"], 2);
    }

    #[test]
    fn corrects_only_small_probability_rounding_errors() {
        let obs = parse(json!([{"token":"A","prob":0.25},{"token":"B","prob":0.7499995}])).unwrap();
        assert!((obs.probabilities.values().sum::<f64>() - 1.0).abs() < 1e-12);
        assert!((obs.probabilities[&'A'] - 0.25 / 0.9999995).abs() < 1e-12);
        let invalid = json!([{"token":"A","prob":0.25},{"token":"B","prob":0.74999}]);
        assert_eq!(parse(invalid).unwrap_err(), ReadError::InvalidReadout);
    }

    #[test]
    fn rejects_wrong_token_count_even_with_valid_candidates() {
        let labels = ['A', 'B'].map(|letter| Label {
            letter,
            key: letter.to_string(),
        });
        for count in [0, 2] {
            let data = json!({
                "tokens_predicted":count,"tokens_evaluated":10,
                "completion_probabilities":[{"top_probs":[{"token":"A","prob":0.4},{"token":"B","prob":0.6}]}]
            });
            let readout: Readout = serde_json::from_value(data).unwrap();
            assert_eq!(
                readout.extract(&labels).unwrap_err(),
                ReadError::InvalidReadout
            );
        }
    }

    #[test]
    fn requires_exactly_one_post_sampling_position() {
        let position = json!({"top_probs":[]});
        for positions in [
            json!([]),
            json!([position, position]),
            json!([{"top_logprobs":[]}]),
        ] {
            let data = json!({"tokens_evaluated":1,"tokens_predicted":1,"completion_probabilities":positions});
            assert!(serde_json::from_value::<Readout>(data).is_err());
        }
    }
}
