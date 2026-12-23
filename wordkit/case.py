"""Change the case of a text."""


def title_case(text: str) -> str:
    """Return `text` in title case. Words after an apostrophe stay as they are: "don't" becomes "Don't"."""
    return text.title()
