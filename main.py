"""One-line product review of being human.

Draft thinking: frame the human body as a shipped gadget. The freshest
everyday angle is the battery complaint everyone makes about phones,
mapped onto sleep: a full night "charging" that still wakes up nearly
empty. Add a warranty joke for the knees so the last clause lands a
consequence instead of just describing, and close with a two-star rating
that is part of the joke. Must stay one sentence, 25 words or fewer,
and under the 180-character gate.
"""

import os

# Revision: cut the padding ("in bed", "one wrong sleep position") so the
# punch lands faster, and escalate the ending twice — the warranty voids
# the knees AND the back leaves, a consequence landing on a person.
ENTRY = (
    "Gorgeous graphics, terrible battery: eight hours charging, wakes "
    "at 6%, and sleeping wrong voids the knees and divorces my back "
    "— ★★☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
