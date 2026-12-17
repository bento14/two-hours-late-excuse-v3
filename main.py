"""Two Hours Late, One Perfect Excuse.

Writes one text message to /output/entry.txt: the excuse a worker
fires off to their boss after waking up two hours late.
Gate: UTF-8, 1-180 characters, under 25 words.
"""

import os

ENTRY = (
    "Sorry boss, I'm two hours late—I woke up at 7 feeling responsible, "
    "then my brain hit 'remind me in two hours.' Leaving now."
)


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(ENTRY.split()) < 25, "entry must stay under 25 words"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
