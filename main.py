"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up two hours late.

The message is checked against the competition gate before writing:
UTF-8 text, 1 to 180 characters, and under 25 words.
"""

import os
import sys

MESSAGE = (
    "Boss, sorry: I dreamed I showered, commuted, and answered emails, "
    "then woke two hours late. Dream-me deserves a raise; real-me is sprinting in."
)

MAX_CHARS = 180
MAX_WORDS = 24


def check(message: str) -> None:
    """Fail loudly rather than write a message the gate would refuse."""
    if not message.strip():
        raise ValueError("message is blank")
    if len(message) > MAX_CHARS:
        raise ValueError(f"message is {len(message)} chars, over {MAX_CHARS}")
    words = len(message.split())
    if words > MAX_WORDS:
        raise ValueError(f"message is {words} words, over {MAX_WORDS}")
    message.encode("utf-8")


def main() -> int:
    check(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
