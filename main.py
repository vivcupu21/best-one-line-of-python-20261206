"""Write the Best One Line of Python entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is one line of Python: a Monte Carlo demonstration of the
birthday paradox. In a room of 23 people, two share a birthday about half
the time (the exact probability is about 50.7%), which surprises almost
everyone who hears it for the first time.

How the line works: 10,000 simulated rooms of 23 birthdays each. A set
comprehension draws 23 birthdays; the set shrinks below 23 exactly when
two birthdays collide. The walrus binds the random module once so the
whole experiment stays a single expression, and the f-string prints the
share of rooms with a collision as a percentage. Run it and it prints
something like "50% of rooms of 23 share a birthday".

The line runs as written: stdlib only, no network, no files, no input.
"""

import os

ONELINE = '''print(f"{sum(len({(r:=__import__('random')).randint(1,365) for _ in range(23)})<23 for _ in range(10000))/100:.0f}% of rooms of 23 share a birthday")'''

ENTRY_TEXT = ONELINE + "\n"


def main():
    # The gate: entry.txt must be UTF-8 text of 1 to 500 characters, and the
    # line must be valid Python that runs as written. Check both before
    # writing so a broken entry can never be submitted.
    assert 1 <= len(ENTRY_TEXT) <= 500, "entry outside the 1-500 char gate"
    compile(ONELINE, "<oneline>", "exec")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
