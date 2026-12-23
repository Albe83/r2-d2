//! JSON types shared by the HTTP route and the decision loop.

use indexmap::IndexMap;
use serde::{Deserialize, Serialize};

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub(crate) struct Request {
    pub(crate) model: String,
    pub(crate) state: String,
    pub(crate) questions: IndexMap<String, Question>,
}

#[derive(Debug, Deserialize)]
#[serde(tag = "type", rename_all = "lowercase", deny_unknown_fields)]
pub(crate) enum Question {
    Choice {
        instructions: String,
        // The received order determines the letters assigned to options.
        criteria: IndexMap<String, Option<String>>,
    },
    Noul {
        instructions: String,
    },
    Score {
        instructions: String,
        criteria: Vec<String>,
    },
}

#[derive(Debug, Serialize)]
pub(crate) struct Response {
    pub(crate) model: String,
    pub(crate) answers: IndexMap<String, Answer>,
    pub(crate) usage: Usage,
}

#[derive(Debug, Serialize)]
#[serde(tag = "type", rename_all = "lowercase")]
pub(crate) enum Answer {
    Choice {
        choice: String,
        probabilities: IndexMap<String, f64>,
        confidence: f64,
    },
    Noul {
        noul: f64,
    },
    Score {
        score: f64,
        legend: IndexMap<String, String>,
        probabilities: IndexMap<String, f64>,
        confidence: f64,
    },
}

#[derive(Debug, Default, Serialize)]
pub(crate) struct Usage {
    pub(crate) input_tokens: u64,
    pub(crate) output_tokens: u64,
}

impl Request {
    pub(crate) fn validate(&self) -> Result<(), String> {
        if self.model.is_empty() {
            return Err("model must not be empty".into());
        }
        if self.questions.is_empty() {
            return Err("questions must contain at least one question".into());
        }
        for (id, question) in &self.questions {
            match question {
                Question::Choice { criteria, .. } if !(2..=26).contains(&criteria.len()) => {
                    return Err(format!("questions.{id}.criteria requires 2 to 26 choices"));
                }
                Question::Score { criteria, .. } if !(2..=10).contains(&criteria.len()) => {
                    return Err(format!("questions.{id}.criteria requires 2 to 10 levels"));
                }
                _ => {}
            }
        }
        Ok(())
    }
}
