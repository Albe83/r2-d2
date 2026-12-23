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

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::{Value, json};

    fn request(question: Value) -> Request {
        serde_json::from_value(json!({
            "model":"test", "state":"", "questions":{"check":question}
        }))
        .unwrap()
    }

    #[test]
    fn rejects_empty_model_or_no_questions() {
        let mut body = request(json!({"type":"noul","instructions":"Ready?"}));
        body.model.clear();
        assert!(body.validate().is_err());
        body.model = "test".into();
        body.questions.clear();
        assert!(body.validate().is_err());
    }

    #[test]
    fn validates_choice_bounds_and_nullable_descriptions() {
        for (size, valid) in [(1, false), (2, true), (26, true), (27, false)] {
            let options: IndexMap<_, _> = (0..size).map(|i| (i.to_string(), Value::Null)).collect();
            let body = request(json!({"type":"choice","instructions":"Select","criteria":options}));
            assert_eq!(body.validate().is_ok(), valid, "{size} choices");
        }
    }

    #[test]
    fn validates_score_bounds_even_after_a_valid_question() {
        for (size, valid) in [(1, false), (2, true), (10, true), (11, false)] {
            let mut body = request(json!({"type":"noul","instructions":"Ready?"}));
            body.questions.insert(
                "severity".into(),
                Question::Score {
                    instructions: "Rate".into(),
                    criteria: vec!["level".into(); size],
                },
            );
            assert_eq!(body.validate().is_ok(), valid, "{size} levels");
        }
    }

    #[test]
    fn rejects_invalid_question_shapes_before_validation() {
        for q in [
            json!({"type":"unknown","instructions":"x"}),
            json!({"type":"noul"}),
            json!({"type":"noul","instructions":"x","criteria":{}}),
            json!({"type":"choice","instructions":"x","criteria":{"a":1,"b":null}}),
            json!({"type":"score","instructions":"x","criteria":["low",null]}),
        ] {
            assert!(
                serde_json::from_value::<Question>(q.clone()).is_err(),
                "{q}"
            );
        }
    }

    #[test]
    fn serializes_named_score_with_string_indices_and_usage() {
        let answer = Answer::Score {
            score: 0.25,
            confidence: 0.5,
            legend: IndexMap::from([("0".into(), "Off".into()), ("1".into(), "On".into())]),
            probabilities: IndexMap::from([("0".into(), 0.75), ("1".into(), 0.25)]),
        };
        let response = Response {
            model: "test".into(),
            answers: IndexMap::from([("power/1".into(), answer)]),
            usage: Usage {
                input_tokens: 17,
                output_tokens: 1,
            },
        };
        assert_eq!(
            serde_json::to_value(response).unwrap(),
            json!({
                "model":"test","usage":{"input_tokens":17,"output_tokens":1},
                "answers":{"power/1":{"type":"score","score":0.25,"confidence":0.5,
                    "legend":{"0":"Off","1":"On"},"probabilities":{"0":0.75,"1":0.25}}}
            })
        );
    }
}
