# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/linjiangyu52-coder/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/linjiangyu52-coder/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

## The one-liner

```python
import re; print(sorted(['img10.png', 'img2.png', 'img1.png', 'img20.png', 'img3.png'], key=lambda s: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]))
```

Sort filenames the way a human would: `img2` before `img10`. A plain
`sorted()` compares character by character, so it puts `img10.png` before
`img2.png` — every photo folder with more than nine shots sorts wrong.
This line splits each name on its digit runs (`re.split(r'(\d+)', s)`)
and compares the numbers as numbers, so the order comes out right:

```
['img1.png', 'img2.png', 'img3.png', 'img10.png', 'img20.png']
```

## How it works

`main.py` (Python standard library only) holds the one-liner as a string,
proves it runs as written (executes it in a fresh subprocess and checks
the output is the human-sorted order), self-validates it against the
competition gate (UTF-8 text, 1–500 characters, a single line, not only
whitespace), then writes it to `/output/entry.txt`.

Run it:

```bash
python3 main.py
```
