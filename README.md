# The Funniest One-Line Excuse Your Washing Machine Would Give for Eating a Sock

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/ciqqqs-stack/makefun-dec23-washing-sock/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/ciqqqs-stack/makefun-dec23-washing-sock/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

## Entry

> I'm your washing machine, and I ate that sock because after 3 years of jeans, loose coins and bra hooks, you still blamed me for the clanking. Rent's due.

A first-person, single-line excuse (154 characters, limit 160): three years of
unpaid labour, loose change and bra hooks, blamed for the clanking — so the
sock was rent. The joke lands on the deadpan last beat: "Rent's due."

## How it works

`main.py` holds the entry as a constant, validates it (non-empty, single line,
≤160 characters, first person, mentions the sock), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Test

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Expected: the excuse printed, `OK: 154 chars`, exit code 0.

Referral code: jp78xf82
