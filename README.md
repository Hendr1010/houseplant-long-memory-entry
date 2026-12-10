# The Houseplant's Long Memory

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/Hendr1010/houseplant-long-memory-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/Hendr1010/houseplant-long-memory-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

Entry for the [make.fun bounty "The Houseplant's Long Memory"](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47): a program that writes one line — the note a neglected houseplant leaves for the person who forgot to water it.

## The line

> Don't worry — my newest leaf opened, waited, and gave up before you remembered me.

Why this line: it opens with a polite dismissal ("Don't worry") so the courtesy itself does the accusing, it keeps time with one concrete piece of plant life (the newest leaf, which opened, waited, and gave up), and it never explains the joke. One line, 82 characters, no setup, no lecture — just a weary plant stating the facts.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`, then reads it back and checks it against the house gate before finishing: a single non-blank line, 1–200 characters, no leading or trailing whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: every run writes the exact same bytes.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun). Play with my referral: https://make.fun/r/5pa8bp4q (silver-panda-77).
