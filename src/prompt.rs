//! Render a single question and retain the meaning of each answer letter.

use crate::systemone::Question;

#[derive(Debug)]
pub(crate) struct Label {
    pub(crate) letter: char,
    pub(crate) key: String,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub(crate) enum PromptProfile {
    R2d2V1,
    ColeV1,
    ColibriV1,
    ColibriV2,
}

impl PromptProfile {
    pub(crate) fn parse(raw: &str) -> Option<Self> {
        match raw {
            "r2d2-v1" => Some(Self::R2d2V1),
            "cole-v1" => Some(Self::ColeV1),
            "colibri-v1" => Some(Self::ColibriV1),
            "colibri-v2" => Some(Self::ColibriV2),
            _ => None,
        }
    }

    pub(crate) fn as_str(self) -> &'static str {
        match self {
            Self::R2d2V1 => "r2d2-v1",
            Self::ColeV1 => "cole-v1",
            Self::ColibriV1 => "colibri-v1",
            Self::ColibriV2 => "colibri-v2",
        }
    }
}

/// The caller validates the question before assigning the single-letter labels.
pub(crate) fn build(
    profile: PromptProfile,
    state: &str,
    question: &Question,
) -> (String, Vec<Label>) {
    let labels = assign_labels(question);
    let text = match profile {
        PromptProfile::R2d2V1 => render_r2d2_v1(state, question, &labels),
        PromptProfile::ColeV1 => render_cole_v1(state, question, &labels),
        PromptProfile::ColibriV1 => render_colibri_v1(state, question, &labels),
        PromptProfile::ColibriV2 => render_colibri_v2(state, question, &labels),
    };
    (text, labels)
}

fn instructions(question: &Question) -> &str {
    match question {
        Question::Choice { instructions, .. }
        | Question::Noul { instructions }
        | Question::Score { instructions, .. } => instructions,
    }
}

fn assign_labels(question: &Question) -> Vec<Label> {
    let mut labels = Vec::new();
    let mut add = |key: String| {
        let letter = char::from(b'A' + labels.len() as u8);
        labels.push(Label { letter, key });
    };
    match question {
        Question::Choice { criteria, .. } => {
            for key in criteria.keys() {
                add(key.clone());
            }
        }
        Question::Noul { .. } => {
            add("true".into());
            add("false".into());
        }
        Question::Score { criteria, .. } => {
            for index in 0..criteria.len() {
                add(index.to_string());
            }
        }
    }
    labels
}

fn render_r2d2_v1(state: &str, question: &Question, labels: &[Label]) -> String {
    let mut text = format!(
        "Select one option. Reply with its letter only.\n\nState:\n{state}\n\nQuestion:\n{}\n\nOptions:\n",
        instructions(question)
    );
    match question {
        Question::Choice { criteria, .. } => {
            for (label, (key, description)) in labels.iter().zip(criteria) {
                match description {
                    Some(description) => {
                        text.push_str(&format!("{}. {key} - {description}\n", label.letter))
                    }
                    None => text.push_str(&format!("{}. {key}\n", label.letter)),
                }
            }
        }
        Question::Noul { .. } => {
            for (label, option) in labels.iter().zip(["Yes", "No"]) {
                text.push_str(&format!("{}. {option}\n", label.letter));
            }
        }
        Question::Score { criteria, .. } => {
            for (label, level) in labels.iter().zip(criteria) {
                text.push_str(&format!("{}. {level}\n", label.letter));
            }
        }
    }
    text.push_str("\nAnswer:");
    text
}

/// Format options with `A. key: description`, `A. key` when the description is
/// absent or empty, `A. Yes` / `B. No` for noul, and `A. level` for score.
fn push_cole_options(text: &mut String, question: &Question, labels: &[Label]) {
    match question {
        Question::Choice { criteria, .. } => {
            for (label, (key, description)) in labels.iter().zip(criteria) {
                match description {
                    Some(description) if !description.is_empty() => {
                        text.push_str(&format!("{}. {key}: {description}\n", label.letter))
                    }
                    _ => text.push_str(&format!("{}. {key}\n", label.letter)),
                }
            }
        }
        Question::Noul { .. } => {
            for (label, option) in labels.iter().zip(["Yes", "No"]) {
                text.push_str(&format!("{}. {option}\n", label.letter));
            }
        }
        Question::Score { criteria, .. } => {
            for (label, level) in labels.iter().zip(criteria) {
                text.push_str(&format!("{}. {level}\n", label.letter));
            }
        }
    }
}

/// Experimental profile derived from Cole McIntosh's Qwen decision template:
/// https://github.com/colesmcintosh/qwen4-35b-a3b-decision/blob/e15ba29ff8b8314718d559414815c218d29577e8/decision/src/decision_template.py
///
/// Adaptation for R2D2: `noul` keeps R2D2's A -> Yes / B -> No labels instead of
/// the source template's yes/no wording, and the last instruction derives its
/// letter range from the number of options.
fn render_cole_v1(state: &str, question: &Question, labels: &[Label]) -> String {
    let mut text = format!("{state}\n\n");
    let instructions = instructions(question);
    if !instructions.is_empty() {
        text.push_str(instructions);
        text.push('\n');
    }
    push_cole_options(&mut text, question, labels);
    let last = labels
        .last()
        .expect("validated questions have options")
        .letter;
    let noun = match question {
        Question::Score { .. } => "level",
        Question::Choice { .. } | Question::Noul { .. } => "option",
    };
    text.push_str(&format!(
        "Answer with the letter of the {noun} that fits best (A to {last}) only."
    ));
    text
}

fn push_state_and_instructions(text: &mut String, state: &str, instructions: &str) {
    text.push_str(state);
    text.push_str("\n\n");
    if !instructions.is_empty() {
        text.push_str(instructions);
        text.push_str("\n\n");
    }
}

/// Experimental profile inspired by Colibrì System One and its question builder:
/// https://github.com/JustVugg/colibri/blob/3f367b9bd0b426db1856948c0df94219e1b1a0b7/docs/systemone.md
/// https://github.com/JustVugg/colibri/blob/3f367b9bd0b426db1856948c0df94219e1b1a0b7/c/openai_server.py#L9871-L9990
///
/// Colibrì scores option strings as continuations. This is our own experimental
/// adaptation: R2D2 keeps explicit option letters, the one-letter grammar and
/// its label-probability scoring, and reuses the `cole-v1` option formatting.
fn render_colibri_v1(state: &str, question: &Question, labels: &[Label]) -> String {
    let mut text = String::new();
    push_state_and_instructions(&mut text, state, instructions(question));
    text.push_str("Options:\n");
    push_cole_options(&mut text, question, labels);
    text.push_str("\nAnswer with one letter only.");
    text
}

/// Experimental Colibrì-inspired profile with instructions before the options and
/// an `Answer:` closing cue. Source attribution and adaptation notes match
/// `colibri-v1`; option formatting is shared with `cole-v1`.
fn render_colibri_v2(state: &str, question: &Question, labels: &[Label]) -> String {
    let mut text = String::new();
    push_state_and_instructions(&mut text, state, instructions(question));
    text.push_str("Select exactly one option.\nRespond only with its corresponding letter.\n\n");
    push_cole_options(&mut text, question, labels);
    text.push('\n');
    text.push_str("Answer:");
    text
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

    fn label_pairs(labels: &[Label]) -> Vec<(char, &str)> {
        labels
            .iter()
            .map(|label| (label.letter, label.key.as_str()))
            .collect()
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
            let (text, labels) = build(
                PromptProfile::R2d2V1,
                &request.state,
                &request.questions[id],
            );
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
    fn cole_v1_incident_prompts_are_exact() {
        let request: Request =
            serde_json::from_str(include_str!("../examples/request.json")).unwrap();
        request.validate().unwrap();
        let state = "The production Kubernetes cluster is unreachable.";
        let expected = [
            (
                "routing",
                "Which team should handle the incident?",
                "A. sre: Infrastructure and reliability\nB. developer: Application development\nC. helpdesk: End user support",
                "Answer with the letter of the option that fits best (A to C) only.",
                vec!["sre", "developer", "helpdesk"],
            ),
            (
                "urgent",
                "Does the incident require immediate attention?",
                "A. Yes\nB. No",
                "Answer with the letter of the option that fits best (A to B) only.",
                vec!["true", "false"],
            ),
            (
                "severity",
                "Rate the severity of the incident.",
                "A. Low\nB. Medium\nC. High\nD. Critical",
                "Answer with the letter of the level that fits best (A to D) only.",
                vec!["0", "1", "2", "3"],
            ),
        ];
        for (id, instructions, options, final_instruction, keys) in expected {
            let (text, labels) = build(
                PromptProfile::ColeV1,
                &request.state,
                &request.questions[id],
            );
            assert_eq!(
                text,
                format!("{state}\n\n{instructions}\n{options}\n{final_instruction}")
            );
            assert!(!text.ends_with('\n'));
            assert_eq!(labels.len(), keys.len());
            for ((label, key), letter) in labels.iter().zip(keys).zip('A'..='Z') {
                assert_eq!((label.letter, label.key.as_str()), (letter, key));
            }
        }
        assert_eq!(PromptProfile::parse("r2d2-v1"), Some(PromptProfile::R2d2V1));
        assert_eq!(PromptProfile::parse("cole-v1"), Some(PromptProfile::ColeV1));
        assert_eq!(
            PromptProfile::parse("colibri-v1"),
            Some(PromptProfile::ColibriV1)
        );
        assert_eq!(
            PromptProfile::parse("colibri-v2"),
            Some(PromptProfile::ColibriV2)
        );
        assert_eq!(PromptProfile::parse("prompt-v1"), None);
        assert_eq!(PromptProfile::parse("unknown"), None);
        assert_eq!(PromptProfile::R2d2V1.as_str(), "r2d2-v1");
        assert_eq!(PromptProfile::ColeV1.as_str(), "cole-v1");
        assert_eq!(PromptProfile::ColibriV1.as_str(), "colibri-v1");
        assert_eq!(PromptProfile::ColibriV2.as_str(), "colibri-v2");
    }

    #[test]
    fn colibri_v1_incident_prompts_are_exact() {
        let request: Request =
            serde_json::from_str(include_str!("../examples/request.json")).unwrap();
        request.validate().unwrap();
        let state = "The production Kubernetes cluster is unreachable.";
        let expected = [
            (
                "routing",
                "Which team should handle the incident?",
                "A. sre: Infrastructure and reliability\nB. developer: Application development\nC. helpdesk: End user support",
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
            let (text, labels) = build(
                PromptProfile::ColibriV1,
                &request.state,
                &request.questions[id],
            );
            assert_eq!(
                text,
                format!(
                    "{state}\n\n{instructions}\n\nOptions:\n{options}\n\nAnswer with one letter only."
                )
            );
            assert!(!text.ends_with('\n'));
            assert_eq!(labels.len(), keys.len());
            for ((label, key), letter) in labels.iter().zip(keys).zip('A'..='Z') {
                assert_eq!((label.letter, label.key.as_str()), (letter, key));
            }
        }
    }

    #[test]
    fn colibri_v2_incident_prompts_are_exact() {
        let request: Request =
            serde_json::from_str(include_str!("../examples/request.json")).unwrap();
        request.validate().unwrap();
        let state = "The production Kubernetes cluster is unreachable.";
        let expected = [
            (
                "routing",
                "Which team should handle the incident?",
                "A. sre: Infrastructure and reliability\nB. developer: Application development\nC. helpdesk: End user support",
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
            let (text, labels) = build(
                PromptProfile::ColibriV2,
                &request.state,
                &request.questions[id],
            );
            assert_eq!(
                text,
                format!(
                    "{state}\n\n{instructions}\n\nSelect exactly one option.\nRespond only with its corresponding letter.\n\n{options}\n\nAnswer:"
                )
            );
            assert!(!text.ends_with('\n'));
            assert_eq!(labels.len(), keys.len());
            for ((label, key), letter) in labels.iter().zip(keys).zip('A'..='Z') {
                assert_eq!((label.letter, label.key.as_str()), (letter, key));
            }
        }
    }

    #[test]
    fn profiles_share_label_mappings_for_every_fixture() {
        let example: Request =
            serde_json::from_str(include_str!("../examples/request.json")).unwrap();
        for question in example.questions.values() {
            let (_, old_labels) = build(PromptProfile::R2d2V1, &example.state, question);
            for profile in [
                PromptProfile::ColeV1,
                PromptProfile::ColibriV1,
                PromptProfile::ColibriV2,
            ] {
                let (_, new_labels) = build(profile, &example.state, question);
                assert_eq!(label_pairs(&old_labels), label_pairs(&new_labels));
            }
        }
        for (json, key) in [
            (include_str!("../tests/cases/choice-first.json"), "queue"),
            (include_str!("../tests/cases/choice-last.json"), "queue"),
            (include_str!("../tests/cases/choice-26.json"), "target"),
            (include_str!("../tests/cases/mixed-unicode.json"), "coda/IT"),
            (include_str!("../tests/cases/noul-yes.json"), "done"),
            (include_str!("../tests/cases/score-ten.json"), "load"),
        ] {
            let request = fixture(json);
            let question = &request.questions[key];
            let (_, old_labels) = build(PromptProfile::R2d2V1, &request.state, question);
            for profile in [
                PromptProfile::ColeV1,
                PromptProfile::ColibriV1,
                PromptProfile::ColibriV2,
            ] {
                let (_, new_labels) = build(profile, &request.state, question);
                assert_eq!(label_pairs(&old_labels), label_pairs(&new_labels), "{key}");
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
            for profile in [
                PromptProfile::R2d2V1,
                PromptProfile::ColeV1,
                PromptProfile::ColibriV1,
                PromptProfile::ColibriV2,
            ] {
                let (text, labels) = build(profile, &request.state, &request.questions["queue"]);
                let zulu = labels.iter().find(|row| row.key == "zulu").unwrap();
                assert_eq!(zulu.letter, letter);
                assert!(text.contains(&format!("\n{letter}. zulu\n")));
            }
            let (old_text, _) = build(
                PromptProfile::R2d2V1,
                &request.state,
                &request.questions["queue"],
            );
            let (new_text, _) = build(
                PromptProfile::ColeV1,
                &request.state,
                &request.questions["queue"],
            );
            let alpha_letter = if letter == 'A' { 'B' } else { 'A' };
            assert!(old_text.contains(&format!("{alpha_letter}. alpha - Queue A")));
            assert!(new_text.contains(&format!("{alpha_letter}. alpha: Queue A")));
        }
    }

    #[test]
    fn cole_v1_omits_missing_and_empty_descriptions() {
        let question = Question::Choice {
            instructions: "Pick.".into(),
            criteria: indexmap::IndexMap::from([
                ("missing".into(), None),
                ("empty".into(), Some(String::new())),
                ("present".into(), Some("A description".into())),
            ]),
        };
        let (text, labels) = build(PromptProfile::ColeV1, "State", &question);
        assert_eq!(
            text,
            "State\n\nPick.\nA. missing\nB. empty\nC. present: A description\nAnswer with the letter of the option that fits best (A to C) only."
        );
        assert_eq!(
            label_pairs(&labels),
            vec![('A', "missing"), ('B', "empty"), ('C', "present")]
        );
    }

    #[test]
    fn last_choice_reaches_z() {
        let request = fixture(include_str!("../tests/cases/choice-26.json"));
        for profile in [
            PromptProfile::R2d2V1,
            PromptProfile::ColeV1,
            PromptProfile::ColibriV1,
            PromptProfile::ColibriV2,
        ] {
            let (text, labels) = build(profile, &request.state, &request.questions["target"]);
            assert_eq!(labels.len(), 26);
            assert_eq!(labels[25].letter, 'Z');
            assert_eq!(labels[25].key, "queue-26");
            match profile {
                PromptProfile::R2d2V1 => {
                    assert!(text.ends_with("Z. queue-26\n\nAnswer:"));
                }
                PromptProfile::ColeV1 => {
                    assert!(text.contains("\nZ. queue-26\n"));
                    assert!(text.ends_with(
                        "Answer with the letter of the option that fits best (A to Z) only."
                    ));
                }
                PromptProfile::ColibriV1 => {
                    assert!(text.contains("\nZ. queue-26\n"));
                    assert!(text.ends_with("Answer with one letter only."));
                }
                PromptProfile::ColibriV2 => {
                    assert!(text.contains("\nZ. queue-26\n"));
                    assert!(text.ends_with("Answer:"));
                }
            }
        }
    }

    #[test]
    fn shared_state_preserves_unicode_without_sibling_questions() {
        let request = fixture(include_str!("../tests/cases/mixed-unicode.json"));
        for profile in [
            PromptProfile::R2d2V1,
            PromptProfile::ColeV1,
            PromptProfile::ColibriV1,
            PromptProfile::ColibriV2,
        ] {
            let (text, _) = build(profile, &request.state, &request.questions["coda/IT"]);
            assert!(text.contains(&request.state));
            assert!(text.contains("B. reti"));
            assert!(text.contains("Connettività"));
            assert!(!text.contains("Il servizio è disponibile?"));
            assert!(!text.contains("Serve un intervento?"));
        }
        let (text, _) = build(
            PromptProfile::ColeV1,
            &request.state,
            &request.questions["coda/IT"],
        );
        assert_eq!(
            text,
            "Sede \"Città Alta\"\nServizio offline — ticket #42\n\nA chi assegnare?\nA. utenti\nB. reti: Connettività\nC. sviluppo\nAnswer with the letter of the option that fits best (A to C) only."
        );
    }

    #[test]
    fn cole_v1_preserves_literal_braces_newlines_and_empty_instructions() {
        let state = "Line {one}\nLine \"two\" {nested: {value}}";
        let question = Question::Choice {
            instructions: String::new(),
            criteria: indexmap::IndexMap::from([
                ("{key}".into(), Some("value\nwith {braces}".into())),
                ("plain".into(), None),
            ]),
        };
        let (text, labels) = build(PromptProfile::ColeV1, state, &question);
        assert_eq!(
            text,
            "Line {one}\nLine \"two\" {nested: {value}}\n\nA. {key}: value\nwith {braces}\nB. plain\nAnswer with the letter of the option that fits best (A to B) only."
        );
        assert_eq!(label_pairs(&labels), vec![('A', "{key}"), ('B', "plain")]);

        let (old_text, _) = build(PromptProfile::R2d2V1, state, &question);
        assert!(old_text.contains(&format!(
            "State:\n{state}\n\nQuestion:\n\n\nOptions:\nA. {{key}} - value\nwith {{braces}}\nB. plain\n\nAnswer:"
        )));

        let (colibri_v1, _) = build(PromptProfile::ColibriV1, state, &question);
        assert_eq!(
            colibri_v1,
            "Line {one}\nLine \"two\" {nested: {value}}\n\nOptions:\nA. {key}: value\nwith {braces}\nB. plain\n\nAnswer with one letter only."
        );
        let (colibri_v2, _) = build(PromptProfile::ColibriV2, state, &question);
        assert_eq!(
            colibri_v2,
            "Line {one}\nLine \"two\" {nested: {value}}\n\nSelect exactly one option.\nRespond only with its corresponding letter.\n\nA. {key}: value\nwith {braces}\nB. plain\n\nAnswer:"
        );
    }
}
