#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives for dying at
one percent battery. The laptop dies at 1% and takes the Wi-Fi
password to the grave — and quits its unpaid job as the owner's
IT department.

Deterministic: same input file always produces the same bytes out.
No clock, no randomness, no network — the output depends only on
the entry file, so two runs in any order are byte-identical.
"""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_entry() -> str:
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main() -> None:
    text = load_entry()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line: no trailing newline, so the file's bytes
    # are the entry itself (gate: 1-200 UTF-8 chars, not only whitespace).
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back and confirm byte-identical, single line.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry.txt does not match the final line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
