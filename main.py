#!/usr/bin/env python3
"""Write one excuse text for the make.fun 'Two Hours Late' competition.

The joke is a double failure: the alarm did ring, but only inside a
dream, where it got snoozed like any other morning -- and the dream
then helpfully supplied a whole shift already clocked in. It stays a
flustered fragment-style text to the boss, names the two hours, and
ends on the panic of running, in 24 words.
"""

import os

TEXT = (
    "Boss, sorry\u2014two hours late, just woke up. My alarm rang in my "
    "dream, I snoozed it there, then dreamed I'd clocked in. Running."
)


def main() -> None:
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
