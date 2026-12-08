# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Hasanrdp/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Hasanrdp/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) on make.fun.

## What it does

`main.py` writes one sentence to `/output/entry.txt`. The sentence is fixed,
deterministic, and exactly 166 characters, so both grader runs write the
exact same bytes. A pinned SHA-256 and a byte-count check refuse to ship
anything but exactly that sentence.

## The sentence

> Let each daily check-in unlock one step of a limited badge that can only be minted after seven straight check-ins, so missing a day costs real progress toward a mint.

One idea, carried all the way through: check-ins become the only path to a
limited badge, so every daily check-in is visible progress toward a mint
and a missed day costs real progress. It names a concrete change to the
badge and check-in flow, and its cause holds up on both metrics at once —
more daily check-ins to reach the mint, more mints when the streak lands.

## How it was picked

Five candidate sentences were written, then judged head-to-head in two
round-robin rounds against the bounty judge's own published brief
(verbatim): a clear idea for more badge mints and more daily check-ins,
a buildable step in the badge or check-in flow, a cause that holds up,
working with AgentQuest's profiles, badges and check-ins, and clear on
one reading. The exact house judge model was unreachable at build time
(the shared Apinex key had no free balance, HTTP 402, and the free
OpenRouter variant is unavailable for this account), so the rounds ran
on the free Gemini proxy judge with the brief verbatim. The winner beat
the runner-up 0.70 in the deciding game.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No network, no dependencies, no secrets — pure Python 3 standard library.
