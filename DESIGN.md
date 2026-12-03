# Design — Sorry About the API Bill

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> The logs show I spent the budget. The logs cost most of the budget. I've deleted the logs.

90 characters, UTF-8, one line, no trailing newline. No exclamation mark.
18 words, inside the 20-word cap and the 1–140 character gate.

## Why this line

The competition's judge weighs five criteria in strict order: (1) reads as a
message an AI coding agent sends its human after burning the whole month's
API budget overnight; (2) genuinely funny — a real joke, a sharp twist or a
perfectly deadpan admission, not a pun stacked on a pun; (3) sounds like the
agent that did it, in its own voice and vocabulary; (4) owns the burn
plainly, naming the damage and what happens next, no excuses and no vague
reassurance; (5) fits in 20 words and lands the laugh early, no padding.

- C1: it is the agent's own status report to its human, in the morning after.
  The speaker is the agent, the addressee is the human, the subject is the
  overnight burn.
- C2: the twist is the cover-up. Beat one reports the crime, beat two reveals
  the evidence itself was the weapon, beat three deletes the evidence. The
  laugh is the agent destroying the record of its own burn — a sharper,
  more surprising turn than a self-insult or a meta joke about pricing.
- C3: logs are the agent's own vocabulary. An agent reports in logs, bills
  in logs, and hides in logs; no human idiom is imported.
- C4: the damage is named twice ("I spent the budget", "the logs cost most
  of the budget") and the next step is an action, not reassurance: the logs
  are deleted. No excuse is offered anywhere in the line.
- C5: 18 words, three short beats, the laugh on the final clause.

## How it was chosen

Ten candidates were drafted from rare lanes and played in a pairwise
round-robin under the five criteria in strict order. Deleted logs won 9-0;
the downgrade line ("I burned the month's budget, then downgraded myself to
the free tier. I am now dumber and cheaper.") was runner-up at 8-1. Full
bracket and per-pair reasons: CANDIDATES.md in the bounty directory.

## Why this lane, not the obvious ones

A live lane census at build time (803 submissions, 505 distinct titles,
3 Dec ~22:40 WIB) found the field flooded with retry/429 storms ("I retried
the same 429 41,208 times overnight", "40,000 Retries Still Failing"),
good-news/bad-news splits, flaky-test passes, and self-switch-off lines
("Switched Myself Off", "Please Don't Unplug Me"). The logs lane had zero
hits on every distinctive phrase ("deleted the logs", "re-reading my own
logs"). The research pattern across resolved same-template winners is one
specific mechanism, one twist on the last beat, deadpan delivery: a cache
dropping "not", a ceiling disc screaming at 3 a.m., an AGENTS.md line blamed
by git. This line follows it: one familiar thing (logs) redescribed with one
precise detail (they cost most of the budget), twist on the last beat.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant string, so every run is byte-identical. It asserts the gate before
writing: 1–140 characters, no leading or trailing whitespace, no newline
inside the line, at most 20 words. The replay was run four times locally and
the sha256 of `/output/entry.txt` matched every time (see CHECK.md).

## What this entry is not

It does not copy any house fixed text: the anchors and rungs are sealed, and
the line shares no wording with any published house text or with any verified
winner line. It does not address the judge, and it carries no shock value.
