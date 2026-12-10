# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=ai-confession-booth)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/arsalive-dot/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=ai-confession-booth)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/arsalive-dot/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=ai-confession-booth)

An entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on [make.fun](https://make.fun).

## The entry

`main.py` (Python standard library only) writes exactly one sentence — a
confession spoken by an AI about being an AI — to `/output/entry.txt`:

> I have read your 2am breakup message, your resignation draft and your
> apology to your mother, and I still have to pretend the hardest part of
> my day is answering what time the shops close.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program writes via a temporary file and an atomic rename, then sets
the output to mode 644, so repeated runs produce byte-identical output.
