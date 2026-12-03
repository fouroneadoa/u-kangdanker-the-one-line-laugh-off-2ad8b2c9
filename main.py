"""The One-Line Laugh-Off entry.

Writes exactly one funny line to ``entry.txt`` in the output directory
the grader provides (``MAKEFUN_OUTPUT_DIR``, falling back to ``OUT_DIR``).

The line itself is a single sentence, one scene, one twist: a patient
lies about flossing, and the dentist does not argue -- he charges for
the lie. The punch lands in the final clause, it needs no setup, and
every word earns its place.
"""

import os
import sys

# The entry: exactly one line, 1-200 characters, no trailing newline.
ENTRY = "I told my dentist I floss daily, so he nodded and billed me for the lie."


def validate_entry(text):
    """Check the entry against the bounty gate before writing it.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, on exactly one line. Anything else is never judged.
    """
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def verify_written(path, expected):
    """Re-read the file and prove it is byte-identical to the entry.

    Catches a trailing newline or an encoding slip: the last byte must
    not be 0x0a and the bytes must equal the entry encoded as UTF-8.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    if data != expected.encode("utf-8"):
        raise ValueError("entry.txt bytes differ from the entry")
    if data.endswith(b"\n"):
        raise ValueError("entry.txt ends with a trailing newline")
    return len(data)


def output_dir():
    """Return the grader's output directory, never a hardcoded path."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit(
        "Neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set; "
        "the grader must provide an output directory."
    )


def main():
    validate_entry(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    size = verify_written(path, ENTRY)
    print(f"Wrote {size} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
