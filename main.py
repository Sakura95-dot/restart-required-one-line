"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line (<= 199 chars) to /output/entry.txt.
The line is built from the three things every honest restart popup knows
about you and refuses to say out loud: your tabs, your deadline, and the
one unsaved paragraph you actually liked. The confession is the joke, and
the two buttons are the ones every user recognises: one honest, one
decorative.

Run with --preview to print the line and its character count instead of
writing the entry file.
"""
import os
import sys

OPENING = "Restart required to install updates."
CONFESSION = (
    "We know you have 40 tabs open, a deadline in an hour, "
    "and one unsaved paragraph you actually liked."
)
PUNCHLINE = "That's why it's now."
BUTTONS = "[Restart now] [Remind me in 10 minutes]"

LINE = f"{OPENING} {CONFESSION} {PUNCHLINE} {BUTTONS}"
LIMIT = 199


def check(line: str) -> str:
    """The bounty gate: UTF-8 text of 1..199 characters, not only space."""
    if not line.strip():
        raise ValueError("entry line is only white space")
    if len(line) > LIMIT:
        raise ValueError(f"entry line is {len(line)} chars, limit is {LIMIT}")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = check(LINE)
    if "--preview" in sys.argv[1:]:
        print(f"{line}\n({len(line)}/{LIMIT} characters)")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
