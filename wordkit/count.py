"""Counting words and sentences."""

import re

_SENTENCE_END = re.compile(r"[.!?]+(?=\s|\Z)")


def count_words(text: str) -> int:
    """Return the number of words in `text`, split at whitespace."""
    return len(text.split())


def count_sentences(text: str) -> int:
    """Return the number of sentences in `text`.

    A sentence ends at a run of `.`, `!` or `?` followed by whitespace or the
    end of the text. Words after the last end count as one more sentence.
    """
    *ended, rest = _SENTENCE_END.split(text)
    return len(ended) + (count_words(rest) > 0)
