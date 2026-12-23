"""Figures derived from the counts."""

from wordkit.count import count_sentences, count_words


def average_sentence_length(text: str) -> float:
    """Return the number of words per sentence in `text`.

    A text without sentences gives `0.0`.
    """
    sentences = count_sentences(text)
    return count_words(text) / sentences if sentences else 0.0
