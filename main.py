"""Write the houseplant excuse entry to /output/entry.txt.

The competition gate requires a UTF-8 text file holding a single
sentence of 1-200 characters. The entry is assembled here from its
clause parts so the wording stays explicit and easy to audit, then
validated before anything is written.
"""

import os
import stat
import sys

OUTPUT_PATH = "/output/entry.txt"

# Clause parts of the entry, in order. Joining them verbatim yields
# the exact submitted sentence.
CLAUSES = (
    "I didn't die of thirst",
    "; I heard you tell the neighbor to ",
    "'just wing it'",
    " and chose to exit with my dignity intact.",
)


def assemble(clauses):
    """Join clause parts into the full entry sentence."""
    return "".join(clauses)


def validate(text):
    """Raise ValueError unless text satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Single-sentence gate: exactly one sentence terminator, at the
    # very end. A semicolon may separate clauses, but a stray period,
    # question mark, or exclamation mark would split the entry into
    # more than one sentence.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    # Reject control characters and doubled spaces, which would make
    # the rendered entry look broken even if the length gate passed.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    # Raises UnicodeEncodeError if the text cannot be stored as UTF-8.
    text.encode("utf-8")


def write_entry(path, text):
    """Write text as UTF-8 with no trailing newline and mode 0644."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    data = text.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    # os.open's mode is masked by umask and ignored for existing files,
    # so set the permissions explicitly.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    entry = assemble(CLAUSES)
    validate(entry)
    write_entry(OUTPUT_PATH, entry)
    # Read the file back and confirm the bytes on disk are exactly the
    # validated entry, with no trailing newline added along the way.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != entry.encode("utf-8"):
        raise IOError("written entry does not match validated entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
