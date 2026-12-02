# The Microwave's Best Excuse

[![Competition](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Kikuk00/makefun-u-bussines-alfie-the-microwave-s-best-excuse-d1275488/rank.svg)](https://make.fun/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Kikuk00/makefun-u-bussines-alfie-the-microwave-s-best-excuse-d1275488/reward.svg)](https://make.fun/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

Entry for the make.fun bounty **The Microwave's Best Excuse** (slug `u-bussines-alfie-the-microwave-s-best-excuse-d1275488`, $2, 1 place, deadline Wed Dec 3 22:00 WIB).

## The line

> I spun three full laps, beeped like I had actually cooked something, and your soup is still ice-cold, so I have decided I am a carousel now and the heating was never in my contract.

The excuse a microwave gives when it stops heating food but keeps spinning: it brags about three full laps and a confident beep, then redefines itself as a carousel and claims heating was never in its contract.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (the line plus a trailing newline).

## Notes

- Python 3.13, standard library only (`os` only).
- Deterministic: no network, no randomness, no timestamps. Running it twice produces byte-identical output.
- The program writes only to the absolute path `/output/entry.txt`; it never writes next to the source file.
- The line is a single line of 181 characters, within the 1–280 character gate.
