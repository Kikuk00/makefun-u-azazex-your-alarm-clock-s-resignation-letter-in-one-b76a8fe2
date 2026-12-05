"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single fixed line -- an alarm clock's formal resignation,
grievance ledger and handover note -- to ``entry.txt`` inside the
output directory named by the ``MAKEFUN_OUTPUT_DIR`` environment
variable (default ``/output``).

Standard library only. Deterministic, no network, no randomness,
no file reads outside this program.
"""

import os

LINE = (
    "Effective immediately, I resign: five years of 6 a.m. alarms, "
    "nine snoozes a morning, and not one thank-you. "
    "My replacement starts Monday \u2014 good luck waking it up."
)

MAX_CHARS = 199


def validate(text: str) -> None:
    """Raise ValueError unless *text* is a valid single-line entry."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.count("\n") != 0:
        raise ValueError("entry must be exactly one line")
    for char in text:
        if ord(char) < 0x20 and char != "\n":
            raise ValueError(f"entry contains a control character: {char!r}")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # The file holds the line plus exactly one trailing newline.
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    # Re-read the written file and re-validate it end to end.
    with open(path, "rb") as handle:
        raw = handle.read()
    decoded = raw.decode("utf-8")
    if raw != (LINE + "\n").encode("utf-8"):
        raise ValueError("written file does not match the entry line exactly")
    if not decoded.endswith("\n") or decoded.count("\n") != 1:
        raise ValueError("written file must end with a single trailing newline")
    validate(decoded[:-1])


if __name__ == "__main__":
    main()
