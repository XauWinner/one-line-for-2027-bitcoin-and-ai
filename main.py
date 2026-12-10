"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction (1-200 chars, one line,
no trailing newline) to /output/entry.txt.
"""

import os
import sys

ENTRY = (
    "I expect Bitcoin above $150,000 by the end of 2027, as AI agents with "
    "their own wallets start paying each other in sats."
)

MAX_CHARS = 200


def validate_entry(text):
    """Enforce the sealed gate: UTF-8, 1-200 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the 200-char cap" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    try:
        text.encode("utf-8")  # raises on input that cannot be UTF-8 encoded
    except UnicodeEncodeError:
        raise ValueError("entry must be UTF-8 encodable")
    return text


def main():
    line = validate_entry(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("guard rejected entry: %s" % exc, file=sys.stderr)
        sys.exit(1)
