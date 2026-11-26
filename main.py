#!/usr/bin/env python3
"""Two-sentence horror story generator.

Writes exactly two sentences (at most 400 characters) to /output/entry.txt.
Standard library only, no network, no randomness: deterministic output.
"""

from pathlib import Path

# The scare lands in the second sentence: the "shadow" acted on its own.
STORY = (
    "Every night I tuck my daughter in and tell her the man standing in "
    "the corner is only a shadow. "
    "Tonight she smiled and said, 'Then why did the shadow just tuck me in first?'"
)

OUTPUT_PATH = Path("/output/entry.txt")


def count_sentences(text: str) -> int:
    """Count sentence-ending punctuation marks (. ! ?)."""
    return sum(text.count(mark) for mark in ".!?")


def main() -> None:
    text = STORY
    assert "\n" not in text, "story must not contain a newline"
    assert "\r" not in text, "story must not contain a carriage return"
    assert 1 <= len(text) <= 400, f"story must be 1-400 characters, got {len(text)}"
    assert count_sentences(text) == 2, (
        f"story must be exactly two sentences, got {count_sentences(text)}"
    )
    assert text.rstrip("'\"")[-1] in ".!?", "story must end with sentence-ending punctuation"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
