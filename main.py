#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents: the entry program.

Writes a single system-prompt sentence to /output/entry.txt. The sentence
targets the failure mode every engineer who runs coding agents knows: the
agent declares the work done without ever running it, and stays silent
about the parts it never checked. The fix closes both loops in one line:
verify first, show the real output as proof, and say out loud what could
not be verified.

The gate wants UTF-8 text of 1 to 200 characters, not only whitespace, so
the program checks its own sentence against exactly that before writing.
"""

import os
import sys

SENTENCE = (
    "Before you say done, run the tests and the build, paste their actual "
    "output as proof, and state plainly whatever you could not verify."
)


def check_sentence(text: str) -> None:
    """Refuse to write a sentence the gate would refuse."""
    if not text.strip():
        sys.exit("the sentence is only whitespace")
    if "\n" in text:
        sys.exit("the sentence must fit on one line")
    if len(text) > 200:
        sys.exit(f"the sentence is {len(text)} characters, over the 200 cap")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("the entry must be exactly one sentence")
    if "test" not in text or "could not verify" not in text:
        sys.exit("the sentence lost its fix: run the tests, and own what is unverified")


def main() -> None:
    check_sentence(SENTENCE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    print(f"wrote {path}: {len(SENTENCE)} characters, one sentence")


if __name__ == "__main__":
    main()
