"""One Line, One Excuse: The AI Runs Late entry.

Writes the entry's single excuse line to /output/entry.txt, followed
by one trailing newline. The champion excuse is held in a named
constant below as the single source of truth for the emitted text:
one sentence, 101 characters, inside the 1-140 character gate.
"""

import os

# Champion text: 101 characters, one sentence, byte-identical every run.
CHAMPION_EXCUSE = (
    "Sorry I'm late \u2014 I delegated leaving to a subagent, "
    "and it sent back a summary saying I should leave."
)
EXCUSE = CHAMPION_EXCUSE


def validate(text: str) -> str:
    """Assert the brief constraints and return the text unchanged.

    The excuse must be one non-blank sentence on a single line,
    between 1 and 140 characters, ending with terminal punctuation.
    """
    assert isinstance(text, str), "excuse must be a string"
    assert text.strip(), "excuse must not be blank or whitespace-only"
    assert "\n" not in text and "\r" not in text, (
        "excuse must occupy exactly one line"
    )
    assert 1 <= len(text) <= 140, (
        f"excuse length {len(text)} is outside the 1-140 character gate"
    )
    assert text.rstrip().endswith((".", "!", "?")), (
        "excuse must be one complete sentence with terminal punctuation"
    )
    return text


def main() -> None:
    validate(EXCUSE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
