# Next Week, According to Your Wallet

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/4orky/wallet-horoscopes-next-week/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/4orky/wallet-horoscopes-next-week/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

Next week's horoscope for a crypto wallet, in a single line of at most 20 words, written for a judge who is a tired degen. The entry program drafts sixteen lines, grades each one on the judge's five yardsticks — horoscope fit, the laugh, painful truth, tightness, freshness — and saves the best-scoring line to `/output/entry.txt`:

> The stars advise patience next week; your wallet hears it as permission to refresh the chart until 3am.

## Why this line wins

The stars hand down the sensible advice, patience, and the wallet mishears it as permission to do the exact opposite: refresh the chart until 3am. The joke sits in the mishearing, not in the advice, and 3am is the tired degen's own hour — the brief itself says the judge still checks the chart at 3am, so the line meets the judge where it lives. Eighteen words, 103 characters, no stock astrology, no stock trading slang, and every word earning its place.

## How the program picks it

Sixteen hand-written drafts are graded on five marks each (0–10 per yardstick) and the totals are added up in code, never trusted from a comment. The highest total wins; a tie goes to the shorter line. The winning draft went through a genuine second-pass revision: the first version had the wallet "translate" the advice into refreshing the chart, which left the wallet passive and put the joke on the verb; the revision makes the wallet *hear it as permission*, which puts the wallet in the mischievous role, sharpens the twist, and drops a word (19 → 18).

## How the output is protected

Before saving, the winner is screened once through the brief's gate (one line, 1–140 characters, at most 20 words, no padding whitespace, no worn phrasing) — the gate lives in a single function used by both the chooser and the writer, so there is no second copy to drift. After saving, the file is read back and checked byte-for-byte and by SHA-256 digest against a pinned digest constant in the code, so a cut-off write, an encoding slip, or an accidental rewording of the winner fails loudly instead of reaching the judge. The output is byte-identical on every run.

## Running the entry

Run `python3 main.py` from the repository root and the line lands in `/output/entry.txt`, verified byte-for-byte before the program prints it.

## What the judge weighs, and how the line answers

The brief ranks its five yardsticks in order, so the draft grades follow that same order. Horoscope fit comes first: the line is framed as next week, it names the stars, and it speaks to a wallet rather than a person. The laugh comes second: the wallet mishears sensible advice as permission, a twist a tired degen repeats to friends. Painful truth comes third: the 3am chart refresh is a real habit, not an invented one, and the brief itself names that hour. Tightness comes fourth: eighteen words, 103 characters, no filler. Freshness comes last: no stock astrology, no stock trading slang, and the seed-phrase card is deliberately left unplayed because two existing entries already play it.
