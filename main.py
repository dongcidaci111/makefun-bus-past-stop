"""Entry program: one sentence, spoken by the bus itself.

The excuse is built from the small humiliations of a route bus:
a passenger who has already pulled the cord for the next stop,
a timetable the bus is six minutes behind, and the pride that
will not stop twice in one block. The sentence is arranged so
the final word, "fiction", carries the punchline: the schedule
was never real. The program validates the line (single line,
one sentence, at most 200 characters), prints it, and writes
it to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

SENTENCE = (
    "I saw you waving, but seat 4 had just pulled the cord for "
    "the next stop, I was already six minutes behind, and "
    "stopping twice in one block would have admitted my "
    "timetable is fiction."
)


def check(sentence):
    """Fail loudly here rather than write a malformed entry."""
    if "\n" in sentence or not sentence.strip():
        raise ValueError("entry must be one non-blank line")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    enders = sum(sentence.count(mark) for mark in ".!?")
    if enders != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    check(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
