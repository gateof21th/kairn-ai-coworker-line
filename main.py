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


def main() -> None:
    """Write the one-liner to the gate's output path."""
    # The grader provides /output, but create it defensively so the
    # script also runs cleanly in a bare local sandbox.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
