//! Render a single question and retain the meaning of each answer letter.

use crate::systemone::Question;

#[derive(Debug)]
pub(crate) struct Label {
    pub(crate) letter: char,
    pub(crate) key: String,
}

/// The caller validates the question before assigning the single-letter labels.
pub(crate) fn build(state: &str, question: &Question) -> (String, Vec<Label>) {
    let instructions = match question {
        Question::Choice { instructions, .. }
        | Question::Noul { instructions }
        | Question::Score { instructions, .. } => instructions,
    };
    let mut text = format!(
        "Select one option. Reply with its letter only.\n\nState:\n{state}\n\nQuestion:\n{instructions}\n\nOptions:\n"
    );
    let mut labels = Vec::new();
    let mut add = |key: String, option: &str| {
        let letter = char::from(b'A' + labels.len() as u8);
        text.push_str(&format!("{letter}. {option}\n"));
        labels.push(Label { letter, key });
    };

    match question {
        Question::Choice { criteria, .. } => {
            for (key, description) in criteria {
                match description {
                    Some(description) => add(key.clone(), &format!("{key} - {description}")),
                    None => add(key.clone(), key),
                }
            }
        }
        Question::Noul { .. } => {
            add("true".into(), "Yes");
            add("false".into(), "No");
        }
        Question::Score { criteria, .. } => {
            for (index, level) in criteria.iter().enumerate() {
                add(index.to_string(), level);
            }
        }
    }
    text.push_str("\nAnswer:");
    (text, labels)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::systemone::Request;

    fn fixture(json: &str) -> Request {
        #[derive(serde::Deserialize)]
        struct Case {
            request: Request,
        }
        serde_json::from_str::<Case>(json).unwrap().request
    }

    #[test]
    fn incident_prompts() {
        let request: Request =
            serde_json::from_str(include_str!("../examples/request.json")).unwrap();
        request.validate().unwrap();
        let prefix = "Select one option. Reply with its letter only.\n\nState:\nThe production Kubernetes cluster is unreachable.\n\nQuestion:\n";
        let expected = [
            (
                "routing",
                "Which team should handle the incident?",
                "A. sre - Infrastructure and reliability\nB. developer - Application development\nC. helpdesk - End user support",
                vec!["sre", "developer", "helpdesk"],
            ),
            (
                "urgent",
                "Does the incident require immediate attention?",
                "A. Yes\nB. No",
                vec!["true", "false"],
            ),
            (
                "severity",
                "Rate the severity of the incident.",
                "A. Low\nB. Medium\nC. High\nD. Critical",
                vec!["0", "1", "2", "3"],
            ),
        ];
        for (id, instructions, options, keys) in expected {
            let (text, labels) = build(&request.state, &request.questions[id]);
            println!("--- {id} ---\n{text}\n{labels:?}\n");
            assert_eq!(
                text,
                format!("{prefix}{instructions}\n\nOptions:\n{options}\n\nAnswer:")
            );
            assert_eq!(labels.len(), keys.len());
            for ((label, key), letter) in labels.iter().zip(keys).zip('A'..='Z') {
                assert_eq!((label.letter, label.key.as_str()), (letter, key));
            }
        }
    }

    #[test]
    fn choice_order_follows_input_even_with_null_descriptions() {
        for (json, letter) in [
            (include_str!("../tests/cases/choice-first.json"), 'A'),
            (include_str!("../tests/cases/choice-last.json"), 'B'),
        ] {
            let request = fixture(json);
            let (text, labels) = build(&request.state, &request.questions["queue"]);
            let zulu = labels.iter().find(|row| row.key == "zulu").unwrap();
            assert_eq!(zulu.letter, letter);
            assert!(text.contains(&format!("\n{letter}. zulu\n")));
        }
    }

    #[test]
    fn last_choice_reaches_z() {
        let request = fixture(include_str!("../tests/cases/choice-26.json"));
        let (text, labels) = build(&request.state, &request.questions["target"]);
        assert_eq!(labels.len(), 26);
        assert_eq!(labels[25].letter, 'Z');
        assert_eq!(labels[25].key, "queue-26");
        assert!(text.ends_with("Z. queue-26\n\nAnswer:"));
    }

    #[test]
    fn shared_state_preserves_unicode_without_sibling_questions() {
        let request = fixture(include_str!("../tests/cases/mixed-unicode.json"));
        let (text, _) = build(&request.state, &request.questions["coda/IT"]);
        assert!(text.contains(&request.state));
        assert!(text.contains("B. reti - Connettività"));
        assert!(!text.contains("Il servizio è disponibile?"));
        assert!(!text.contains("Serve un intervento?"));
    }
}
