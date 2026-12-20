# Fifth-snooze alarm line

A tiny Python 3.13 program that writes one alarm-clock message to `entry.txt`. It uses the standard library only and does not open a network connection.

[![make.fun · u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/AARenor/mf_u_tidy_panda_32_the_funniest_o_3_0202/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/leaderboard)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/AARenor/mf_u_tidy_panda_32_the_funniest_o_3_0202/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The same file is written when `MAKEFUN_OUTPUT_DIR` is unset and you set the fallback instead:

```sh
OUTPUT_DIR=out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` names the folder instead. When both are unset, the program writes under `/output`. The character count is printed to stderr. The program checks that the line is between 1 and 280 characters before it writes.

## What lands in `out/entry.txt`

Point either variable at `out` and the file is `out/entry.txt`. It is UTF-8, one line, and the file ends on the last character of that line: there is no trailing newline and no extra blank line. The bytes are exactly the encoded text and nothing else.
