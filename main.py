#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

The competition gate reads /output/entry.txt and requires UTF-8 text
of 1 to 120 characters. This program writes exactly one line: the
classic office crime (microwaving fish where everyone has to breathe
it) relocated to the one shared space an AI coworker actually
pollutes, with HR waving it off in AI-speak.
"""

import os

# The entry line. Kept well under the 120-character gate so the
# punchline stays tight; no trailing newline is added to the file,
# so the judged text is exactly this string.
LINE = (
    "My AI coworker microwaves fish in the shared context window, "
    "and HR calls it 'emergent behavior'."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate bounds, named so the self-check below reads as the rule it
# enforces rather than as two unexplained numbers.
MIN_CHARS = 1
MAX_CHARS = 120


def check_line(line: str) -> str:
    """Return ``line`` if it satisfies the gate, else raise.

    The gate wants a single line of 1-120 characters. Checking here
    means an ill-judged future edit to LINE fails loudly at run time
    instead of quietly producing an entry the grader rejects.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"the gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line, no newlines")
    if line != line.strip():
        # Padding would burn gate characters on invisible text and
        # make the judged line differ from the one a reader sees.
        raise ValueError("entry line must not have surrounding whitespace")
    return line


def main() -> None:
    """Write the one-liner to the gate's output path."""
    # The grader provides /output, but create it defensively so the
    # script also runs cleanly in a bare local sandbox.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(check_line(LINE))


if __name__ == "__main__":
    main()
