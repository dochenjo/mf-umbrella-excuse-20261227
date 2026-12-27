# SPDX-License-Identifier: MIT
"""One sentence: the umbrella's own shameless, almost-reasonable excuse.

The joke is built in three beats, each doing one job:
  1. denial reframed as a career decision ("I didn't snap, I retired early")
     -- the shameless premise, stated as if it were perfectly reasonable;
  2. a specific everyday scene (a hundred drizzles of loyal service, then a
     sprint for the 8:10 bus, held like a parachute) -- the detail that
     makes the excuse sound earned rather than generic;
  3. a closing choice between the puddle and "the promotion" -- the
     punchline, landing on the last word with nothing explained after it.
One sentence, well under the 200-character gate.
"""
import os

EXCUSE = (
    "I didn't snap, I retired early: after a hundred drizzles you sprinted "
    "for the 8:10 bus holding me like a parachute, and I chose the puddle "
    "over the promotion."
)


def main() -> None:
    assert len(EXCUSE) <= 199  # gate: 200 chars including the newline
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
