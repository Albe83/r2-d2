//! Native llama.cpp /completion client. Only the distribution drives the decision.

use std::collections::HashMap;

use reqwest::{Client, Url};
use serde::Deserialize;
use serde_json::json;

use crate::{
    config::{LlamaConfig, ReasoningEffort, SamplingConfig},
    prompt::Label,
};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Route {
    Completion,
    Chat,
}

#[derive(Clone)]
pub(crate) struct LlamaClient {
    http: Client,
    endpoint: Url,
    route: Route,
    model: String,
    reasoning_effort: ReasoningEffort,
    sampling: SamplingConfig,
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
    pub(crate) fn new(settings: LlamaConfig) -> Result<Self, reqwest::Error> {
        let LlamaConfig {
            url: endpoint,
            timeout,
            model,
            reasoning_effort,
            sampling,
        } = settings;
        let http = Client::builder()
            .timeout(timeout)
            .redirect(reqwest::redirect::Policy::none())
            .retry(reqwest::retry::never())
            .build()?;
        let route = if endpoint.path().ends_with("/chat/completions") {
            Route::Chat
        } else {
            Route::Completion
        };
        Ok(Self {
            http,
            endpoint,
            route,
            model,
            reasoning_effort,
            sampling,
        })
    }

    pub(crate) async fn read(
        &self,
        prompt: &str,
        labels: &[Label],
    ) -> Result<Observation, ReadError> {
        match self.route {
            Route::Completion => self.read_completion(prompt, labels).await,
            Route::Chat => self.read_chat(prompt, labels).await,
        }
    }

    async fn read_completion(
        &self,
        prompt: &str,
        labels: &[Label],
    ) -> Result<Observation, ReadError> {
        let body = completion_body(prompt, labels, &self.sampling);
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

    async fn read_chat(&self, prompt: &str, labels: &[Label]) -> Result<Observation, ReadError> {
        let mut top_logprobs = chat_top_logprobs(labels);
        loop {
            let body = chat_body(
                prompt,
                labels,
                top_logprobs,
                &self.model,
                self.reasoning_effort,
                &self.sampling,
            );
            let response = self
                .http
                .post(self.endpoint.clone())
                .json(&body)
                .send()
                .await?;
            if !response.status().is_success() {
                return Err(ReadError::Unavailable);
            }
            let readout = response.json::<ChatReadout>().await?;
            match readout.extract(labels) {
                Err(ChatError::MissingLabels) if top_logprobs < MAX_CHAT_TOP_LOGPROBS => {
                    top_logprobs = top_logprobs.saturating_mul(2).min(MAX_CHAT_TOP_LOGPROBS);
                }
                Err(ChatError::MissingLabels | ChatError::Invalid) => {
                    return Err(ReadError::InvalidReadout);
                }
                Ok(observation) => return Ok(observation),
            }
        }
    }
}

const MIN_CHAT_TOP_LOGPROBS: u64 = 100;
const MAX_CHAT_TOP_LOGPROBS: u64 = 4096;

fn chat_top_logprobs(labels: &[Label]) -> u64 {
    (labels.len() as u64)
        .saturating_mul(20)
        .max(MIN_CHAT_TOP_LOGPROBS)
}

fn chat_body(
    prompt: &str,
    labels: &[Label],
    top_logprobs: u64,
    model: &str,
    reasoning_effort: ReasoningEffort,
    sampling: &SamplingConfig,
) -> serde_json::Value {
    let letters: String = labels.iter().map(|label| label.letter).collect();
    json!({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": false,
        "max_tokens": 1,
        "reasoning_effort": reasoning_effort.as_str(),
        "grammar": format!("root ::= [{letters}]"),
        "logprobs": true,
        "top_logprobs": top_logprobs,
        "temperature": sampling.temperature,
        "top_k": sampling.top_k,
        "top_p": sampling.top_p,
        "min_p": sampling.min_p,
        "repeat_penalty": sampling.repeat_penalty
    })
}

fn completion_body(prompt: &str, labels: &[Label], sampling: &SamplingConfig) -> serde_json::Value {
    let letters: String = labels.iter().map(|label| label.letter).collect();
    json!({
        "prompt": prompt,
        "grammar": format!("root ::= [{letters}]"),
        "n_probs": labels.len(),
        "n_predict": 1,
        "post_sampling_probs": true,
        "stream": false,
        "temperature": sampling.temperature,
        "top_k": sampling.top_k,
        "top_p": sampling.top_p,
        "min_p": sampling.min_p,
        "repeat_penalty": sampling.repeat_penalty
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

#[derive(Deserialize)]
struct ChatReadout {
    choices: Vec<ChatChoice>,
    usage: ChatUsage,
}

#[derive(Deserialize)]
struct ChatChoice {
    logprobs: ChatLogprobs,
}

#[derive(Deserialize)]
struct ChatLogprobs {
    content: Vec<ChatLogprob>,
}

#[derive(Deserialize)]
struct ChatLogprob {
    token: String,
    logprob: f64,
    top_logprobs: Vec<ChatCandidate>,
}

#[derive(Deserialize)]
struct ChatCandidate {
    token: String,
    logprob: f64,
}

#[derive(Deserialize)]
struct ChatUsage {
    prompt_tokens: u64,
    completion_tokens: u64,
}

#[derive(Debug, PartialEq)]
enum ChatError {
    MissingLabels,
    Invalid,
}

impl ChatReadout {
    fn extract(self, labels: &[Label]) -> Result<Observation, ChatError> {
        if self.choices.len() != 1 || self.usage.completion_tokens != 1 {
            return Err(ChatError::Invalid);
        }
        let choice = self.choices.into_iter().next().ok_or(ChatError::Invalid)?;
        if choice.logprobs.content.len() != 1 {
            return Err(ChatError::Invalid);
        }
        let position = choice
            .logprobs
            .content
            .into_iter()
            .next()
            .ok_or(ChatError::Invalid)?;
        if position.token.chars().count() != 1
            || !position.logprob.is_finite()
            || position.logprob > 0.0
        {
            return Err(ChatError::Invalid);
        }
        let expected: Vec<char> = labels.iter().map(|label| label.letter).collect();
        let mut label_logprobs = HashMap::with_capacity(expected.len());
        for candidate in position.top_logprobs {
            if !candidate.logprob.is_finite() || candidate.logprob > 0.0 {
                return Err(ChatError::Invalid);
            }
            let mut chars = candidate.token.chars();
            if let (Some(letter), None) = (chars.next(), chars.next())
                && expected.contains(&letter)
                && label_logprobs.insert(letter, candidate.logprob).is_some()
            {
                return Err(ChatError::Invalid);
            }
        }
        if label_logprobs.len() != expected.len() {
            return Err(ChatError::MissingLabels);
        }
        let peak = label_logprobs
            .values()
            .copied()
            .fold(f64::NEG_INFINITY, f64::max);
        let mut probabilities = HashMap::with_capacity(expected.len());
        let mut total = 0.0;
        for (letter, logprob) in label_logprobs {
            let probability = (logprob - peak).exp();
            if !probability.is_finite() {
                return Err(ChatError::Invalid);
            }
            total += probability;
            probabilities.insert(letter, probability);
        }
        if !total.is_finite() || total <= 0.0 {
            return Err(ChatError::Invalid);
        }
        for probability in probabilities.values_mut() {
            *probability /= total;
        }
        Ok(Observation {
            probabilities,
            input_tokens: self.usage.prompt_tokens,
            output_tokens: self.usage.completion_tokens,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::Value;
    use std::time::Duration;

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
        let sampling = SamplingConfig::default();
        assert_eq!(
            completion_body(prompt, &labels, &sampling),
            json!({
                "prompt":prompt,"grammar":"root ::= [ABC]","n_probs":3,
                "n_predict":1,"post_sampling_probs":true,"stream":false,
                "temperature":1.0,"top_k":0,"top_p":1.0,"min_p":0.0,"repeat_penalty":1.0
            })
        );
        let binary = completion_body(prompt, &labels[..2], &sampling);
        assert_eq!(binary["grammar"], "root ::= [AB]");
        assert_eq!(binary["n_probs"], 2);
    }

    #[test]
    fn request_bodies_use_configured_sampling() {
        let labels = ['A', 'B'].map(|letter| Label {
            letter,
            key: letter.to_string(),
        });
        let sampling = SamplingConfig {
            temperature: 0.2,
            top_k: 40,
            top_p: 0.9,
            min_p: 0.05,
            repeat_penalty: 1.1,
        };
        for body in [
            completion_body("prompt", &labels, &sampling),
            chat_body(
                "prompt",
                &labels,
                100,
                "qwen4-35b",
                ReasoningEffort::Low,
                &sampling,
            ),
        ] {
            assert_eq!(body["temperature"], 0.2);
            assert_eq!(body["top_k"], 40);
            assert_eq!(body["top_p"], 0.9);
            assert_eq!(body["min_p"], 0.05);
            assert_eq!(body["repeat_penalty"], 1.1);
        }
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

    fn client(url: &str) -> LlamaClient {
        LlamaClient::new(LlamaConfig {
            url: url.parse().unwrap(),
            timeout: Duration::from_secs(1),
            model: "r2d2".into(),
            reasoning_effort: ReasoningEffort::None,
            sampling: SamplingConfig::default(),
        })
        .unwrap()
    }

    #[test]
    fn selects_chat_route_from_endpoint_path() {
        let native = client("http://127.0.0.1:1/completion");
        assert_eq!(native.route, Route::Completion);
        let chat = client("http://127.0.0.1:1/v1/chat/completions");
        assert_eq!(chat.route, Route::Chat);
    }

    #[test]
    fn chat_body_disables_reasoning_and_requests_label_logprobs() {
        let labels = ['A', 'B', 'C'].map(|letter| Label {
            letter,
            key: letter.to_string(),
        });
        assert_eq!(chat_top_logprobs(&labels), 100);
        let body = chat_body(
            "Question\nAnswer:",
            &labels,
            520,
            "r2d2",
            ReasoningEffort::None,
            &SamplingConfig::default(),
        );
        assert_eq!(body["model"], "r2d2");
        assert_eq!(body["messages"][0]["role"], "user");
        assert_eq!(body["messages"][0]["content"], "Question\nAnswer:");
        assert_eq!(body["stream"], false);
        assert_eq!(body["max_tokens"], 1);
        assert_eq!(body["reasoning_effort"], "none");
        assert_eq!(body["grammar"], "root ::= [ABC]");
        assert_eq!(body["logprobs"], true);
        assert_eq!(body["top_logprobs"], 520);
        assert_eq!(body["temperature"], 1.0);
        assert_eq!(body["top_k"], 0);
        assert_eq!(body["top_p"], 1.0);
        assert_eq!(body["min_p"], 0.0);
        assert_eq!(body["repeat_penalty"], 1.0);

        let configured = chat_body(
            "prompt",
            &labels,
            100,
            "qwen4-35b",
            ReasoningEffort::High,
            &SamplingConfig::default(),
        );
        assert_eq!(configured["model"], "qwen4-35b");
        assert_eq!(configured["reasoning_effort"], "high");

        let many: Vec<Label> = ('A'..='Z')
            .map(|letter| Label {
                letter,
                key: letter.to_string(),
            })
            .collect();
        assert_eq!(chat_top_logprobs(&many), 520);
    }

    fn parse_chat(data: Value) -> Result<Observation, ChatError> {
        let labels = ['A', 'B', 'C'].map(|letter| Label {
            letter,
            key: letter.to_string(),
        });
        serde_json::from_value::<ChatReadout>(data)
            .map_err(|_| ChatError::Invalid)?
            .extract(&labels)
    }

    fn chat_response(top_probs: Value) -> Value {
        json!({
            "choices": [{
                "logprobs": {
                    "content": [{
                        "token": "A",
                        "logprob": -1.0,
                        "top_logprobs": top_probs
                    }]
                }
            }],
            "usage": {"prompt_tokens": 23, "completion_tokens": 1}
        })
    }

    #[test]
    fn chat_logprobs_are_renormalized_over_expected_labels() {
        let obs = parse_chat(chat_response(json!([
            {"token": "A", "logprob": -1.0},
            {"token": "B", "logprob": -2.0},
            {"token": "The", "logprob": -0.1},
            {"token": "C", "logprob": -2.0}
        ])))
        .unwrap();
        let e1 = (-1.0f64).exp();
        let e2 = (-2.0f64).exp();
        let total = e1 + 2.0 * e2;
        assert!((obs.probabilities[&'A'] - e1 / total).abs() < 1e-12);
        assert!((obs.probabilities[&'B'] - e2 / total).abs() < 1e-12);
        assert!((obs.probabilities[&'C'] - e2 / total).abs() < 1e-12);
        assert!((obs.probabilities.values().sum::<f64>() - 1.0).abs() < 1e-12);
        assert_eq!((obs.input_tokens, obs.output_tokens), (23, 1));
    }

    #[test]
    fn chat_rejects_missing_duplicate_or_malformed_candidates() {
        let missing = chat_response(json!([
            {"token": "A", "logprob": -1.0},
            {"token": "B", "logprob": -2.0}
        ]));
        assert_eq!(parse_chat(missing).unwrap_err(), ChatError::MissingLabels);

        let duplicate = chat_response(json!([
            {"token": "A", "logprob": -1.0},
            {"token": "A", "logprob": -1.5},
            {"token": "B", "logprob": -2.0},
            {"token": "C", "logprob": -2.0}
        ]));
        assert_eq!(parse_chat(duplicate).unwrap_err(), ChatError::Invalid);

        let mut wrong_usage = chat_response(json!([
            {"token": "A", "logprob": -1.0},
            {"token": "B", "logprob": -2.0},
            {"token": "C", "logprob": -2.0}
        ]));
        wrong_usage["usage"]["completion_tokens"] = json!(2);
        assert_eq!(parse_chat(wrong_usage).unwrap_err(), ChatError::Invalid);

        let positive = chat_response(json!([
            {"token": "A", "logprob": 0.1},
            {"token": "B", "logprob": -2.0},
            {"token": "C", "logprob": -2.0}
        ]));
        assert_eq!(parse_chat(positive).unwrap_err(), ChatError::Invalid);
    }
}
