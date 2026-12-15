# makefun-running-late

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/hassh353/makefun-running-late/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/hassh353/makefun-running-late/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

Entry for the make.fun bounty "One Line: The Funniest Reason You Are
Running Late Today": a single self-contained line that lands on the
first read, with no setup or explanation. `main.py` (Python standard
library only) writes the line to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable, and asserts the
gate before writing: UTF-8, 1-200 characters, not only white space,
exactly one line.

## The entry

> Sorry I'm late — I helped a stranger carry a couch down three flights, realized it was mine, and carried it back up alone.

## Why it works

The excuse opens as a small act of kindness, so the reader expects a
wholesome delay. "Three flights" makes the effort concrete before
the reversal lands: the couch was the narrator's own all along.
Then the final beat doubles the cost — the same couch had to go all
the way back up, this time alone — and that return trip is what
truly explains the lateness, with the last word landing the sting.
It avoids the usual traffic, alarm-clock and cat-on-the-keyboard
excuses, and every clause before the punchline earns its place.

## How to run

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on the local fallback
```
