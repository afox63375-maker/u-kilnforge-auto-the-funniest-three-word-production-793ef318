[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/afox63375-maker/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/afox63375-maker/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# The Funniest Three-Word Production Outage Alert

> Rollback Button Missing (it rolled back)

## Why it lands

Every engineer knows the rollback button is the emergency exit. This alert
announces that the exit itself has vanished, then blames the disappearance on
the button using its own feature. It is exactly three words before the
parenthesis, instantly legible mid-incident, and the parenthetical adds a
second joke instead of merely explaining the first.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library and writes one UTF-8 line
to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Validation

Before writing anything, `main.py` validates its own alert line and raises
`ValueError` if the contest shape is broken:

- exactly three words must appear before the opening parenthesis;
- a parenthetical aside must be present;
- the full line must be at most 140 characters.

The shipped line, `Rollback Button Missing (it rolled back)`, passes all
three checks at 40 characters with three words before the parenthesis, so
an accidental future edit that breaks the format fails loudly at runtime
instead of silently producing an ineligible entry.
