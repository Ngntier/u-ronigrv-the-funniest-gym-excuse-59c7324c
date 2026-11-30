"""The Funniest Gym Excuse — make.fun one-liner entry.

Writes one excuse for skipping the gym today to entry.txt.
Python standard library only.
"""

import os

EXCUSE = (
    "Skipping the gym today \u2014 I spent the morning wrestling a "
    "flat-pack wardrobe into the spare room, and the wardrobe won."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
