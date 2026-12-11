"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line (<= 199 chars) to /output/entry.txt.
The line is built from the three things every honest restart popup knows
about you and refuses to say out loud: your tabs, your deadline, and the
one unsaved paragraph you actually liked.
"""
import os

OPENING = "Restart required to install updates."
CONFESSION = (
    "We know you have 40 tabs open, a deadline in an hour, "
    "and one unsaved paragraph you actually liked."
)
PUNCHLINE = "That's why it's now."
BUTTONS = "[Restart now] [Remind me in 10 minutes]"

LINE = f"{OPENING} {CONFESSION} {PUNCHLINE} {BUTTONS}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} chars, limit is 199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
