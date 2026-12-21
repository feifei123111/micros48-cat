"""Cat's excuse for knocking something over, revised draft.

The gravity draft blamed physics but sounded like a narrator, not
the culprit. A cat never confesses -- it reframes the crime as a
favour and expects gratitude. Denial, noble motive, smug sign-off:
that is the whole feline legal defence in one breath.
"""

import os
from pathlib import Path

LINE = "I didn't knock it over; I freed it from its fear of heights. You're welcome."
LIMIT = 120


def checked(text: str) -> str:
    if "\n" in text or not 1 <= len(text) <= LIMIT:
        raise ValueError(f"gate failed: {len(text)} chars, limit {LIMIT}")
    return text


if __name__ == "__main__":
    target = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path(".")
    (target / "entry.txt").write_text(checked(LINE), encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")
