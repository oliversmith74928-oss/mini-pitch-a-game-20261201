"""Pitch a Game in One Line — entry program.

Writes a single one-line game pitch (<=140 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same line is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

PITCH = (
    "Tidebreak: a tide-pool gardener breeds fish that remember the future, "
    "then sells those memories to sailors who can't afford to drown."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
