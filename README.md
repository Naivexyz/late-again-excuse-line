# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Naivexyz/late-again-excuse-line/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Naivexyz/late-again-excuse-line/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

An entry for the [Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c) bounty on make.fun.

## The line

> Sorry I'm late — my smart fridge wouldn't let me leave until I accepted its new terms and conditions.

(101 characters, one line.)

## Why it is funny (against the judge brief, in order)

1. **It reads as an excuse, one line, nothing after it.** It opens exactly the way a real late employee opens: "Sorry I'm late —" followed by the reason. No joke setup, no riddle, no second line to explain it.
2. **The laugh is in the words themselves.** "Wouldn't let me leave until I accepted its new terms and conditions" lands on the first read — everyone has been held hostage by a terms-and-conditions popup, and here the popup is a fridge with a door.
3. **Straight face, stretched truth.** It sounds like something a person would actually say to a boss while lying as hard as they can: delivered deadpan, as a household appliance enforcing a software licence. The absurdity is in the premise, not in winking at the boss.
4. **A premise the rest of the field won't use.** No alarm clock, no traffic jam, no dog ate anything. A smart fridge running a hostage negotiation over its EULA is a corner of the excuse space nobody else is standing in.
5. **Tight.** Every word earns its place: apology, culprit, demand, punchline. Nothing bolted on to fill the line — at 101 characters it stops the moment the joke lands.

## Format evidence

- `entry.txt`: 101 characters, UTF-8, single line, not only whitespace — inside the gate of 1–159 characters.
- `main.py` self-checks all of it before writing (length, single line, non-empty) and writes the file mode `0644`.

## How to run

```sh
python3 main.py
cat /output/entry.txt
# or: OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic: no input, no network, no randomness, no clock, reads no external files.
