# Test results

All results below are from real local runs on 2026-12-15.

## Before revision

```sh
$ python3 main.py
Sorry I'm late — I helped a stranger carry a couch downstairs before realizing it was my couch.
```

Exit code 0. `/output/entry.txt` read back as bytes and decoded as
UTF-8: 97 bytes, 95 characters, 1 line, no `\n`/`\r`. Gate OK, but
the line stopped at the revelation with no consequence, so it only
weakly explained the lateness.

## After revision

Final entry (122 characters):

> Sorry I'm late — I helped a stranger carry a couch down three flights, realized it was mine, and carried it back up alone.

```sh
$ python3 main.py
Sorry I'm late — I helped a stranger carry a couch down three flights, realized it was mine, and carried it back up alone.
```

Exit code 0. `/output` was writable in this environment, so the
program wrote the gate path `/output/entry.txt` directly and no
local `output/` directory was created in the project.

## Gate verification (after revision)

A separate check script read `/output/entry.txt` back as bytes and
decoded it as UTF-8:

- bytes: 124 (the em dash is 3 bytes in UTF-8)
- characters: 122 — inside the 1-200 gate
- lines: 1, no `\n` or `\r` in the content
- not only white space: confirmed; no leading/trailing white space
- exact content:
  `Sorry I'm late — I helped a stranger carry a couch down three flights, realized it was mine, and carried it back up alone.`

Result: gate OK.

## Negative gate tests

`check_gate()` was called directly with invalid inputs; all were
rejected with `AssertionError`: empty string, white-space-only,
embedded newline, 201 characters, and leading/trailing white
space. A 200-character string was accepted (upper boundary).

## Fallback verification

The fallback branch was exercised separately in a scratch directory
by simulating an unwritable `/output` (raising `OSError` for that
path) and calling `write_entry()`. It wrote `./output/entry.txt`
with the identical 122-character line. Result: fallback OK.

## Project checks

- `LICENSE` first line is `MIT License`, with no SPDX line.
- `README.md` contains exactly 3 `make.fun/badge` URLs
  (competition, rank, reward) for slug
  `u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c`
  and repo `hassh353/makefun-running-late`, and its quoted entry
  matches `main.py`.
- Project files: `main.py`, `README.md`, `LICENSE`,
  `TRANSCRIPT.md`, `TEST_RESULTS.md`. No submission was made and
  no GitHub repo was created, per instructions.
