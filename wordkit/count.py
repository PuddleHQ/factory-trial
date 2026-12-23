"""Counting words."""


def count_words(text: str) -> int:
    """Return the number of words in `text`, split at whitespace."""
    return len(text.split())
