//! Evaluate each question independently and preserve the original question IDs.

use crate::llama::{LlamaClient, ReadError};
use crate::prompt::{self, Label};
use crate::systemone::{Answer, Question, Request, Response, Usage};
use indexmap::IndexMap;
use std::collections::HashMap;

pub(crate) async fn decide(client: &LlamaClient, request: Request) -> Result<Response, ReadError> {
    let mut answers = IndexMap::with_capacity(request.questions.len());
    let mut usage = Usage::default();
    for (id, question) in request.questions {
        let (text, labels) = prompt::build(&request.state, &question);
        let obs = client.read(&text, &labels).await?;
        answers.insert(id, evaluate(question, labels, &obs.probabilities));
        usage.input_tokens = usage
            .input_tokens
            .checked_add(obs.input_tokens)
            .ok_or(ReadError::InvalidReadout)?;
        usage.output_tokens += obs.output_tokens;
    }
    Ok(Response {
        model: request.model,
        answers,
        usage,
    })
}

/// The client has checked that every requested letter occurs exactly once.
fn evaluate(question: Question, labels: Vec<Label>, p: &HashMap<char, f64>) -> Answer {
    let probabilities: IndexMap<_, _> = labels
        .into_iter()
        .map(|label| (label.key, p[&label.letter]))
        .collect();
    let n = probabilities.len() as f64;
    let peak = probabilities.values().copied().fold(0.0, f64::max);
    let confidence = ((n * peak - 1.0) / (n - 1.0)).clamp(0.0, 1.0);

    match question {
        Question::Noul { .. } => Answer::Noul {
            noul: probabilities["true"],
        },
        Question::Choice { .. } => {
            // Break ties in the original criteria order, never in backend rank order.
            let choice = probabilities
                .iter()
                .find(|(_, value)| **value == peak)
                .expect("validated nonempty distribution")
                .0
                .clone();
            Answer::Choice {
                choice,
                probabilities,
                confidence,
            }
        }
        Question::Score { criteria, .. } => {
            let score = probabilities
                .values()
                .enumerate()
                .map(|(i, p)| i as f64 * p)
                .sum();
            let legend = probabilities.keys().cloned().zip(criteria).collect();
            Answer::Score {
                score,
                legend,
                probabilities,
                confidence,
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn tied_choices_use_input_order() {
        let question = Question::Choice {
            instructions: "Choose".into(),
            criteria: IndexMap::from([("z".into(), None), ("a".into(), None)]),
        };
        let (_, labels) = prompt::build("state", &question);
        let answer = evaluate(question, labels, &HashMap::from([('B', 0.5), ('A', 0.5)]));
        let Answer::Choice {
            choice, confidence, ..
        } = answer
        else {
            panic!("expected choice")
        };
        assert_eq!(choice, "z");
        assert_eq!(confidence, 0.0);
    }

    #[test]
    fn score_is_expected_level_not_most_likely_level() {
        let question = Question::Score {
            instructions: "Rate".into(),
            criteria: vec!["low".into(), "medium".into(), "high".into()],
        };
        let (_, labels) = prompt::build("state", &question);
        let answer = evaluate(
            question,
            labels,
            &HashMap::from([('A', 0.1), ('B', 0.2), ('C', 0.7)]),
        );
        let Answer::Score { score, .. } = answer else {
            panic!("expected score")
        };
        assert!((score - 1.6).abs() < 1e-12);
    }
}
