"""The Funniest Excuse for Skipping a Meeting.

Entry for make.fun bounty
`u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334`.

Prints the one-line entry to stdout, exactly as written in
``entry.txt`` (falling back to the embedded constant when the
file is not available).
"""

import os

ENTRY = "My calendar invited me to the meeting, but my Wi-Fi RSVP'd 'no' on my behalf."

# Name of the sibling file holding the entry text. Kept next to
# this script so the printed line can be updated without editing
# the code.
ENTRY_FILENAME = "entry.txt"


def load_entry():
    """Return the entry text.

    Prefer the sibling ``entry.txt`` file when it exists next to
    this script; otherwise fall back to the embedded ``ENTRY``
    constant. The returned text is a single line with no trailing
    newline, so printing it produces exactly one line of output.
    """
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_FILENAME)
    try:
        with open(entry_path, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except (OSError, UnicodeDecodeError):
        text = ""
    if not text:
        text = ENTRY
    # Guard against a multi-line file: keep only the first line so
    # stdout is always exactly one line.
    lines = text.splitlines()
    return lines[0] if lines else ENTRY


def main():
    """Print the entry to stdout, nothing else."""
    print(load_entry())


if __name__ == "__main__":
    main()
