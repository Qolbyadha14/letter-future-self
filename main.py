#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — make.fun entry.

Writes one short letter to /output/entry.txt: the $87-gas-for-a-$12-airdrop
lesson. Deterministic, stdlib only: no network, no randomness, no clock,
no model call.
"""

import os

ENTRY = """Dear future me,

You paid $87 in gas to claim a $12 airdrop of forty tokens for a coin whose name you had already forgotten, then sat refreshing the wallet like the numbers might apologise. The lesson was never about the fee. It was that a free thing can still cost you a night's sleep, and wanting it is what the button was selling. Now I ask one question before I click anything: would I still want this if it cost me tomorrow? If the answer is no, I close the tab and go to bed.

Love, me"""

MIN_CHARS = 1
MAX_CHARS = 500


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    if not text.startswith("Dear future me"):
        raise ValueError("entry must open as a letter to the future self")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print("wrote /output/entry.txt (%d characters)" % len(entry))


if __name__ == "__main__":
    main()
