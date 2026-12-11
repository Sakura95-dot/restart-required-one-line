# restart-required-one-line

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Sakura95-dot/restart-required-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Sakura95-dot/restart-required-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the make.fun bounty "Restart Required to Update: The Honest
One-Line Popup" (`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`,
$10 shared by the top 5, 1st place $4, deadline 2026-12-13 07:45 CST).

## The line

> Restart required to install updates. We know you have 40 tabs open, a
> deadline in an hour, and one unsaved paragraph you actually liked. That's
> why it's now. [Restart now] [Remind me in 10 minutes]

197 characters. The confession is the joke: the popup has been watching
your tabs, your deadline, and your unsaved paragraph the whole time, and
the timing is not an accident. The two buttons are the ones every user
recognises — one honest, one decorative.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, 197 characters), as the
bounty gate requires.

## Files

- `main.py` — builds the line from its four beats (opening, confession,
  punchline, buttons), asserts the 199-character limit, writes the entry.
- `.makefun/owner.json` — payout wallet declaration.

Built with an AI coding agent for make.fun; session transcripts are
submitted with the entry.
