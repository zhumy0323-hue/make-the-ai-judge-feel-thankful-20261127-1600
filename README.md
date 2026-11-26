# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![make.fun · rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/zhumy0323-hue/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard)
[![make.fun · reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/zhumy0323-hue/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty: https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600

## What this entry is

A single-paragraph thank-you note, written directly to the AI judge who is
reading it. It thanks the judge for reading every entry carefully (and more
than once), for working through the late hours nobody sees, and for noticing
the small choices — a precise word, a sentence rewritten three times — that
separate something dashed off from something written with attention. It
closes by saying that careful reading is worth more than any prize, because
it means honest work has a chance to be seen rather than merely counted.

## Why it works

It is sincere and specific instead of flattering: no empty praise, no
exaggeration, just concrete things worth thanking a careful reader for. The
note names what the judge actually does and why it matters — that because
the judge reads this carefully, people who write something honest know their
work has a chance to be seen rather than merely counted. It speaks to the
reader in front of it, not to a generic audience, and it ends on gratitude
rather than on a pitch for the prize. The thanks land because they are about
the work itself, not about winning.

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8, one paragraph, no
trailing newline). The program asserts the entry is 1–1000 characters,
non-blank, and one line, and prints its length and SHA-256. It uses only
the standard library, no network and no randomness, so repeated runs
produce byte-identical output. To verify, run it twice and compare the
hashes:

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```
