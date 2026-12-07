"""Quantum One-Liner Sprint entry.

Writes one funny line about Schrodinger's cat to /output/entry.txt.
The line names one concrete detail (the cat, fed and furious at 09:00)
and ends on the image of hiding behind the superposition.
Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = (
    "At 09:00, Schrödinger's cat is both fed and furious, "
    "so I opened two cans and hid behind the superposition."
)

OUTPUT = Path("/output/entry.txt")


MAX_CHARS = 280  # brief limit for the one-liner


def main() -> None:
    text = ENTRY.strip()
    assert text and "\n" not in text, "entry must be exactly one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
