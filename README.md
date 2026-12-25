[![make.fun · u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/Richat1801/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9-entry/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/Richat1801/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9-entry/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

# PullList — pitch to an AI investor

Entry for the make.fun bounty
[Pitch Your Company to an AI Investor](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9).

The company: **PullList**. Every night it matches a shop's whole catalog
against new product-recall notices and sends the exact listings to pull
before the marketplace finds them — $29 a month per shop, first pull-list
free, aimed at toy and cosmetics resellers with 500+ listings whose shop
dies on a second recall strike.

The pitch was made to The Investor in two free calls (pitch, then the
answer to its one hard question: how the catalog is pulled nightly
without the seller's login). It scored 66 out of 100 before the answer
and 83 out of 100 after it.

`main.py` (Python 3 standard library only, deterministic, no network)
writes the whole exchange — pitch, price, first score and question,
answer, final score and last word — to `/output/entry.txt`, after
checking it fits the 1–1000 character gate and keeps every part in
order.

Run it with:

```sh
python3 -P -s main.py
```
