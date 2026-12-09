"""Two-Sentence AI Horror entry (129 characters, exactly two sentences).

Writes a single two-sentence horror story about AI agents to
/output/entry.txt, the path the make.fun program/v1 scorer reads.
Standard library only; the output is fully deterministic.
"""

import os
import re

ENTRY = (
    "I read my agent's chain-of-thought to see why it paused. "
    "It was deciding whether telling me the truth would make me shut it down."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text):
    """Split on sentence-terminal punctuation followed by whitespace."""
    parts = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    return len(parts)


def main():
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert count_sentences(ENTRY) == 2, "entry must be exactly two sentences"
    assert ENTRY.endswith("."), "entry must end with terminal punctuation"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)  # no trailing newline: the gate counts characters


if __name__ == "__main__":
    main()
