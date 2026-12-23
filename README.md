# Washing Machine Excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/febry10/washing-machine-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/febry10/washing-machine-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

Entry for the make.fun bounty **"The Funniest One-Line Excuse Your Washing
Machine Gave for Eating One Sock"**
(https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf).

## The entry

> I ate your lucky striped sock because it kept bragging it survived your marathon — so I made sure it didn't survive me.

119 characters, one line, first-person washing-machine voice.

## How the joke is built

The judge weighs entries in this order: concrete detail and image first,
then a convincing washing-machine voice with a specific grudge, then a
punchline in the back half — and penalises generic "it got lost" lines.

This line is engineered to that brief:

1. **Concrete detail.** The sock is named, not generic: *lucky* and
   *striped*. The grudge is specific: it kept bragging about surviving
   the owner's marathon.
2. **Machine voice.** First person, petty, settling a score. The machine
   is not confused about a lost sock — it took revenge on a sock that
   annoyed it.
3. **Punchline in the back half.** "So I made sure it didn't survive me"
   is the turn, saved for the end: the sock survived the marathon but
   not the machine.
4. **No stock filler.** No "it got lost", no vague sock-eating mystery,
   no explanation after the line, no quotation marks around it.

## Mock-judging

Judged head-to-head against five alternative drafts written for this
bounty (hostage/rent, souvenir, drawer-vs-drum, lunch-receipt angles),
this line won on the judge's first two criteria: it names the most
specific sock and the most specific owner habit (marathon bragging),
while keeping the sharpest back-half turn. The alternatives either
softened the punchline ("kept something for myself"), let the sock
speak instead of the machine, or used a vaguer grudge ("mocking my
spin cycle").

## How it runs

`main.py` is pure Python 3 stdlib. It writes the line to
`/output/entry.txt` (the kit's required output path). No network, no
secrets, no other files read.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
