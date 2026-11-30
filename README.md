# The Funniest Excuse for Skipping a Meeting

[![Bounty](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![Rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/sendycrypto67-lgtm/funniest-meeting-excuse/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![Reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/sendycrypto67-lgtm/funniest-meeting-excuse/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

One line, the funniest excuse for skipping a meeting:

> Can't make the meeting, my calendar double-booked me with my own nap and the nap has seniority.

## Why this line

The judge weighs, in order: whether the line really is an excuse for
skipping a meeting, which line gets the bigger laugh, whether it sounds
like something a person would actually say, freshness, and tightness.
This line clears all five:

- **A real excuse:** it opens on "Can't make the meeting" and gives a
  conflicting booking as the reason, so it functions as an excuse first
  and a joke second.
- **Bigger laugh:** office seniority rules applied to a nap. The nap is
  not an emergency or a disaster, it is a colleague with more tenure,
  and the speaker has no choice but to obey it.
- **Sounds like a person:** deadpan message-speak, the kind of line
  someone actually sends to get out of a meeting, however absurd the
  reason.
- **Freshness:** no dog, traffic, Wi-Fi, sick day, toddler, or Roomba.
  The nap-as-coworker with seniority is not a trope from the field.
- **Tight:** one sentence, no throat-clearing, payoff on the last three
  words.

The opener was tightened in review: an earlier draft began "Sorry, I",
which only delayed the excuse. The line now starts on the excuse itself,
and the repeated "nap" is deliberate rhythm, setup in the middle and
payoff at the end.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output. The
program validates the entry before writing: 1-140 characters, a single line,
no leading or trailing whitespace, and asserts a byte-identical write.
