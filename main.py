#!/usr/bin/env python3
"""Delete one word from the dictionary forever.

Entry for make.fun's "The Word You'd Delete From the Dictionary" bounty.
The program writes a single word to /output/entry.txt: the one word this
entry would erase from the dictionary for good.

Pure standard library only.
"""

import os

WORD = "defenestration"


def validate(word: str) -> str:
    """The entry must be exactly one real word, nothing added around it."""
    cleaned = word.strip()
    if not cleaned or len(cleaned) > 77:
        raise ValueError("entry must be 1-77 characters")
    if len(cleaned.split()) != 1 or not cleaned.isalpha():
        raise ValueError("entry must be a single word")
    return cleaned


def main() -> None:
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word + "\n")


if __name__ == "__main__":
    main()
