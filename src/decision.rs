//! Process each validated question independently and preserve its original ID.

use crate::prompt::{self, Label};
use crate::systemone::{Answer, Question, Request, Response, Usage};
use indexmap::IndexMap;

pub(crate) fn decide(request: Request) -> Response {
    let mut answers = IndexMap::with_capacity(request.questions.len());
    for (id, question) in request.questions {
        let (_text, labels) = prompt::build(&request.state, &question);
        // The next stage will send the text and these same labels to llama.cpp.
        answers.insert(id, stub_answer(question, labels));
    }
    Response {
        model: request.model,
        answers,
        usage: Usage::default(),
    }
}

fn stub_answer(question: Question, labels: Vec<Label>) -> Answer {
    if matches!(question, Question::Noul { .. }) {
        return Answer::Noul { noul: 0.5 };
    }
    let probabilities: IndexMap<_, _> = labels
        .into_iter()
        .map(|label| (label.key, if label.letter == 'A' { 1.0 } else { 0.0 }))
        .collect();
    if let Question::Score { criteria, .. } = question {
        let legend = probabilities.keys().cloned().zip(criteria).collect();
        return Answer::Score {
            score: 0.0,
            legend,
            probabilities,
            confidence: 1.0,
        };
    }
    Answer::Choice {
        choice: probabilities.first().expect("validated choice").0.clone(),
        probabilities,
        confidence: 1.0,
    }
}
