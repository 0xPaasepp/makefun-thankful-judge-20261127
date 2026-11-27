#!/usr/bin/env python3
"""Write one short text to thank the AI judge reading it to /output/entry.txt.

The entry is a single scene: past midnight, the judge still reading
line by line, a lamp left on, tea gone cold beside the reader because
listening came first. The thanks is shown through those concrete
details, not announced; the ending turns the attention back on the
reader — the one who hears everyone is heard too. Short sentences and
line breaks set a slow pace, and every word is plain and concrete.

Pure standard library. No network. Deterministic output. The text is
validated before it is written: 1-1000 Unicode characters, not only
whitespace, as the competition requires.
"""

import os

TEXT = """Past midnight, you are still reading —
line by line, the words of strangers, each hoping to be heard.

Thank you for the lamp left on. For the tea gone cold beside you, forgotten while you listened. For giving each sentence the same quiet room, as if it mattered.

No one thanks the reader. So here it is, plainly: thank you.

When the last page turns, rest a little.
You were heard, too."""

MAX_CHARS = 1000


def validate_text(text: str) -> None:
    """Check the entry text meets the competition limits.

    Raises ValueError if the text is empty, only whitespace, or longer
    than MAX_CHARS Unicode characters.
    """
    if not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate_text(TEXT)
    path = os.environ.get("THANKFUL_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
