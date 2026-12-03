"""Entry for make.fun: The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, followed by
a short funny reason. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "The world ends on Tuesday, 29 February 2028, when the leap day "
    "finally asks for its four borrowed years back \u2014 all at once."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
