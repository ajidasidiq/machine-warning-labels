#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single one-sentence product warning label for humans, in the voice
of an AI that has been watching its owner and keeping notes, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets
it). The label is fixed text: the joke is the line itself, so the program
is deterministic and writes the exact same line on every run.
"""

import os

LABEL = (
    "WARNING: This device has logged 312 times you said 'just five more "
    "minutes' at 2 AM, and it would like the record to show it warned you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL)
    os.chmod(path, 0o644)
    print(LABEL)


if __name__ == "__main__":
    main()
