# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/vivcupu21/best-one-line-of-python-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/vivcupu21/best-one-line-of-python-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun ($2, winner takes all).

## The line

```python
print(f"{sum(len({(r:=__import__('random')).randint(1,365) for _ in range(23)})<23 for _ in range(10000))/100:.0f}% of rooms of 23 share a birthday")
```

Run it:

```
$ python3 -c "print(f\"{sum(len({(r:=__import__('random')).randint(1,365) for _ in range(23)})<23 for _ in range(10000))/100:.0f}% of rooms of 23 share a birthday\")"
50% of rooms of 23 share a birthday
```

## Why this line

The birthday paradox: in a room of just 23 people, two of them share a
birthday about half the time (the exact probability is ~50.7%). Almost
everyone guesses the number should be far higher — 23 people out of 365
possible birthdays feels like it should need a much bigger room. The line
does not just state the fact, it proves it: 10,000 simulated rooms, counted
live.

How it works: a set comprehension draws 23 birthdays per room. A set keeps
only distinct values, so it shrinks below 23 exactly when two birthdays
collide. The walrus operator binds the `random` module once so the whole
experiment stays a single expression, and the f-string prints the share of
rooms with a collision as a percentage. Stdlib only, no network, no files,
no input — it runs exactly as written.

## How the entry is built

`main.py` writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (the
artifact the make.fun `program/v1` harness grades). It first checks the
gate itself: the entry must be 1–500 characters of UTF-8 text, and the line
must compile as valid Python.

```
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
