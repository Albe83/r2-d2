//! Map answer keys to one-token labels and render one question.

use crate::systemone::Question;

pub(crate) struct Label {
    pub(crate) letter: char,
    pub(crate) key: String,
}

pub(crate) fn build(_state: &str, _question: &Question) -> (String, Vec<Label>) {
    (String::new(), Vec::new())
}
