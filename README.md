# Explain Your Job to Grandma in One Line

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/nidieys9-cell/grandma-job-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/nidieys9-cell/grandma-job-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

Entry for the make.fun competition
`u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9`:
explain a modern job to a grandmother in one sentence — at most 25 words,
at most 200 characters — so she both understands it and laughs.

## The entry

> Grandma, I'm a Scrum Master: I herd programmers like church ladies planning a potluck, so nobody brings only napkins.

One sentence, 19 words, 117 characters.

## How it was chosen

36 candidate lines were drafted across varied modern jobs (data analyst,
cloud engineer, nurse practitioner, UX designer, epidemiologist, and more),
each built on a grandma-world analogy — kitchen, church, bingo, gossip,
gardening, family dinners — with a concrete image and a punch at the end.
Saturated frames likely flooded among thousands of entries (generic
"I fix computers", "I stare at screens", plain "the cloud is someone else's
computer") were avoided from the start.

Round 1 scored every candidate on clarity for grandma, laugh, relatability,
originality, and plain words, keeping 8 finalists. Round 2 refined each
finalist (job named explicitly, filler cut, punch word last) and picked one
winner:

- **UX designer** — move phone buttons until Uncle Ray can pay bills without
  calling his daughter in tears. Relatable, but a commonly shared frame.
- **Technical writer** — instruction booklets nobody reads until the
  microwave blinks. Clear, but ends on a shrug.
- **Community manager** — hosting a company's online bingo hall. Charming,
  soft punch.
- **Data labeler** — tagging "cat" or "dog" so computers learn what the
  grandkids already know. Sweet sting, flat ending.
- **Logistics coordinator** — tracking trucks like church gossip, ending on
  who stopped for pie. Strong, but the obvious first analogy for the job.
- **Epidemiologist** — tracing germs like tracing which cousin brought the
  flu to Thanksgiving. Strong, likewise an obvious-first-idea frame.
- **Penetration tester** — paid to break into computers politely. Clearest
  explanation, comic word buried mid-sentence.
- **Scrum Master (winner)** — herding programmers like church ladies planning
  a potluck, so nobody brings only napkins. The job is famously
  unexplainable, which makes a clean explanation satisfying in itself; the
  potluck is pure grandma territory; and "napkins" lands last — everyone
  knows that potluck guest. Least likely to be duplicated, tightest phrasing.

## Run

```sh
python3 main.py
```

Writes the entry line to `/output/entry.txt` (UTF-8, no trailing newline).
Set `ENTRY_OUTPUT` to write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/grandma-entry.txt python3 main.py
```

`main.py` uses only the Python standard library. Before writing it validates
the line against the competition gate (single line, single sentence, at most
25 words, at most 200 characters, no tabs or control characters, no leading
or trailing whitespace), then reads the file back and verifies the exact
bytes.

## License

MIT — see [LICENSE](LICENSE).
