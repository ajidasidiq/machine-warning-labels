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

# The entry is one line; the sealed scorer takes 1-200 chars of UTF-8 text.
MAX_ENTRY_CHARS = 200


def validate_entry(line: str) -> None:
    """Self-check: the label must be a single non-empty line within the gate."""
    assert line, "entry line is empty"
    assert line.strip(), "entry line is only whitespace"
    assert "\n" not in line and "\r" not in line, "entry line must be one line"
    assert len(line) <= MAX_ENTRY_CHARS, "entry line exceeds the char gate"


def main() -> None:
    validate_entry(LABEL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader mounts /output mode 0777 owned by root: never chmod the
    # directory itself (EPERM as user 65534), only the file we create in it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)
    os.chmod(path, 0o644)
    # Read back and confirm the written bytes are exactly the label.
    with open(path, "rb") as f:
        assert f.read().decode("utf-8") == LABEL, "written entry differs"
    print(LABEL)


if __name__ == "__main__":
    main()
