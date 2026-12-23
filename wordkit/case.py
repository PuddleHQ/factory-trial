"""Change the case of a text."""

import re

# A run of letters, then whatever is attached to it by apostrophes.
_WORD = re.compile(r"([^\W\d_]+)((?:['’][^\W\d_]+)*)")


def title_case(text: str) -> str:
    """Return `text` in title case. Words after an apostrophe stay as they are: "don't" becomes "Don't"."""
    return _WORD.sub(lambda match: match[1].capitalize() + match[2], text)
