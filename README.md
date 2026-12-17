[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Joppy26/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Joppy26/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

# The Cold-Email Subject Line Formula

Bounty: https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68

Repo: https://github.com/Joppy26/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68

## Entry

> Formula: [Trigger you noticed] + [quantified cost] in [timeframe] | Example: Saw your checkout lose 12% of mobile carts last week

Revision note: the first draft used a generic problem/benefit/company formula with a vague "improve sales fast" example, which reads like spam. Revised for practicality, specificity, and reusability: the slots now force a researched trigger, a quantified cost, and a timeframe, and the example shows a concrete metric a busy stranger would open to verify.

## Layout

- `main.py` writes the entry text plus a trailing newline to `/output/entry.txt`, creating `/output` if needed, with a fallback to `./output/entry.txt` if `/output` is not writable.
- `LICENSE` contains the MIT license text.
- `.makefun/owner.json` identifies the owner wallet.

## Determinism

The entry is a single fixed string. No network, environment, randomness, or clock is used, so repeated runs produce byte-identical output.
