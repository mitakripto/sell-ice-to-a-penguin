"""Sell Ice to a Penguin in One Line entry.

A penguin suitor presents an ordinary pebble, like every other suitor
in the colony. This program offers him a far better proposal gift: a
glacier-cut ice gem, huge and bright, with one merciful property --
if the answer is no, it melts and takes the embarrassment with it.
The pitch is written to entry.txt, identical on every run.
"""

import os

PITCH = (
    "She gets 200 pebbles a season. Buy the one she'll remember: "
    "a glacier-cut ice gem, 40x bigger, diamond-bright \u2014 and if she "
    "says no, it melts, taking the whole awkward story with it."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8, 1 to 199 characters, one line only,
    # and never just white space.
    assert 1 <= len(PITCH) <= 199, len(PITCH)
    assert "\n" not in PITCH and PITCH.strip() == PITCH
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
