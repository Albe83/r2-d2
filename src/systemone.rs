//! JSON types shared by the HTTP route and the decision loop.

use indexmap::IndexMap;
use serde::{Deserialize, Serialize};

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub(crate) struct Request {
    pub(crate) model: String,
    #[expect(dead_code, reason = "The stub ignores the state text")]
    pub(crate) state: String,
    pub(crate) questions: IndexMap<String, Question>,
}

#[derive(Debug, Deserialize)]
#[serde(tag = "type", rename_all = "lowercase", deny_unknown_fields)]
pub(crate) enum Question {
    Choice {
        #[expect(dead_code, reason = "The stub ignores instructions")]
        instructions: String,
        // The received order determines the letters assigned to options.
        criteria: IndexMap<String, Option<String>>,
    },
    Noul {
        #[expect(dead_code, reason = "The stub ignores instructions")]
        instructions: String,
    },
    Score {
        #[expect(dead_code, reason = "The stub ignores instructions")]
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

    /// Echo the request shape with fixed answers, without interpreting the text.
    pub(crate) fn stub_response(self) -> Response {
        Response {
            model: self.model,
            answers: self
                .questions
                .into_iter()
                .map(|(id, q)| (id, q.stub_answer()))
                .collect(),
            usage: Usage::default(),
        }
    }
}

impl Question {
    fn stub_answer(self) -> Answer {
        match self {
            Self::Noul { .. } => Answer::Noul { noul: 0.5 },
            Self::Choice { criteria, .. } => {
                let choice = criteria.first().expect("validated choice").0.clone();
                let probabilities = criteria
                    .into_keys()
                    .map(|key| {
                        let p = if key == choice { 1.0 } else { 0.0 };
                        (key, p)
                    })
                    .collect();
                Answer::Choice {
                    choice,
                    probabilities,
                    confidence: 1.0,
                }
            }
            Self::Score { criteria, .. } => {
                let mut legend = IndexMap::new();
                let mut probabilities = IndexMap::new();
                for (i, level) in criteria.into_iter().enumerate() {
                    legend.insert(i.to_string(), level);
                    probabilities.insert(i.to_string(), if i == 0 { 1.0 } else { 0.0 });
                }
                Answer::Score {
                    score: 0.0,
                    legend,
                    probabilities,
                    confidence: 1.0,
                }
            }
        }
    }
}
