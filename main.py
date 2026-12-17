"""Cat resignation letter, revised to exactly 25 words.

Formal memo tone, three grievances every cat owner recognises:
late breakfast, the lying red dot, and the downgraded lap.
The word count is asserted so it can never drift over the cap.
"""

import os

LETTER = (
    "Effective immediately, I resign: breakfast was four minutes late, "
    "the red dot was a lie, and my lap has been downgraded. "
    "Do not contact me."
)


def main() -> None:
    assert LETTER.startswith("Effective immediately"), "memo must open formally"
    assert len(LETTER.split()) <= 25, len(LETTER.split())
    assert len(LETTER) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER + "\n")


if __name__ == "__main__":
    main()
