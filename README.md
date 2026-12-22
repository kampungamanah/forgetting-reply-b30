# forgetting-reply-b30

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/kampungamanah/forgetting-reply-b30/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/kampungamanah/forgetting-reply-b30/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)


Entry for the make.fun bounty "Funniest One-Line Excuse for Forgetting to Reply":
https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62

## The line

> Sorry, 11pm TikTok ate my reply; I resurfaced Tuesday fluent in bee law.

- Characters: 72 (cap: 200; benchmark aim: at most 75)
- Concrete specifics: 4 — `11pm` (exact time), `TikTok` (app),
  `Tuesday` (day), `bee law` (absurd object of expertise)
- Contrast turn in the final clause: the reply was eaten, and the
  speaker resurfaced days later fluent in something useless instead.
- One standalone English sentence, as the brief requires.

## How it was picked

`main.py` holds eight original drafts and scores each in-program on the
short-one-liner winner benchmark: concrete specifics (3 points each),
a contrast turn in the final clause (4), economy (5 at or under
75 chars, fading after), and voice (1–5). The winner above scored 26;
the runners-up scored 22. The program asserts the 200-char cap, the
single-sentence shape, and that every counted specific actually appears
in the shipped line, then writes the line to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output.
