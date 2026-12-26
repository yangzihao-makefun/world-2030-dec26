#!/usr/bin/env python3
"""Funniest one-line world prediction for 2030.

Everyday life, eerily plausible: appliances gain manners
and opinions, while humans quietly lose the last skill
they were proud of. At most 180 characters, one line.
"""

import os

LIMIT = 180
LINE = ("In 2030 your fridge will judge your midnight snacks, "
        "your car will apologize to traffic, and nobody will "
        "remember a password they chose themselves.")


def line():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: fridge, car, password -- three
# small surrenders, still one breath.
# Third pass Dec 26: ran it, output unchanged.
