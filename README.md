# ETH Tomorrow: Sharpest Price Call Wins

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)
[![stdlib only](https://img.shields.io/badge/deps-stdlib%20only-green.svg)](main.py)
[![deterministic](https://img.shields.io/badge/output-byte--identical-brightgreen.svg)](main.py)

Entry for the make.fun contest
[`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4):
a program that writes the single sharpest one-to-two-sentence call on ETH
for the next trading day to `/output/entry.txt`.

## The call

> Long ETH tomorrow: a UTC daily close above $3,500 confirms the breakout toward $3,800. Wrong on a UTC daily close below $3,300.

- **Direction:** long.
- **Catalyst:** a UTC daily close above $3,500, a range breakout. Checkable after the fact.
- **Invalidation:** one exact price, a UTC daily close below $3,300.
- **Target:** $3,800 on the breakout.

## Strategy

The call is level-based on purpose. No live ETH quote is available to this
build and the kit ships no price data, so nothing here invents a current
price, a news event, or a flow number. Direction, catalyst and invalidation
are all stated as price levels that can be checked after the fact, and they
are internally consistent: long, confirmed by a close above the breakout
level, proven wrong by a close below the invalidation level.

The text is kept tight (127 chars) because the contest tie-breaks an exact
rate tie toward the smaller text, then the earlier receipt.

## How it works

`main.py` (Python 3.13, standard library only) writes the call verbatim to
`/output/entry.txt`. No network, no clock, no randomness: the output is
byte-identical on every run. The levels are named constants
(`BREAKOUT`, `TARGET`, `INVALIDATION`) and `validate()` fails the run
before writing if the call would miss the scorer gate (1-240 chars,
one or two sentences, valid UTF-8).

```sh
python3 main.py
cat /output/entry.txt
```

## Contest

- Contest: ETH Tomorrow: Sharpest Price Call Wins (`$2`, fee `$0`, escrowed)
- Judge: pairwise, `glm-5.3-flash`, weighing direction + catalyst + exact
  invalidation first
- Gate: UTF-8, 1-240 chars, one or two sentences
- Entries close: 10 Dec 2026 00:00 WIB
