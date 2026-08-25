#!/usr/bin/env python3
"""Matrix-style falling code rain, right in your terminal.

Run it:
    python3 scripts/matrix_rain.py
    python3 scripts/matrix_rain.py --duration 10 --speed 0.04

Ctrl+C to stop early.
"""

import argparse
import os
import random
import shutil
import sys
import time

GLYPHS = "アイウエオカキクケコサシスセソタチツテト0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
GREEN = "\033[32m"
BRIGHT_WHITE = "\033[97m"
RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR = "\033[2J"
HOME = "\033[H"


class Column:
    def __init__(self, height):
        self.height = height
        self.reset()

    def reset(self):
        self.pos = random.randint(-self.height, 0)
        self.length = random.randint(4, self.height)
        self.speed = random.choice([1, 1, 2])

    def advance(self):
        self.pos += self.speed
        if self.pos - self.length > self.height:
            self.reset()


def render(columns, width, height):
    grid = [[" " for _ in range(width)] for _ in range(height)]
    for x, col in enumerate(columns):
        for i in range(col.length):
            y = col.pos - i
            if 0 <= y < height:
                char = random.choice(GLYPHS)
                if i == 0:
                    grid[y][x] = f"{BRIGHT_WHITE}{char}{RESET}"
                else:
                    grid[y][x] = f"{GREEN}{char}{RESET}"

    lines = ("".join(row) for row in grid)
    sys.stdout.write(HOME + "\n".join(lines))
    sys.stdout.flush()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", type=float, default=8.0, help="seconds to run")
    parser.add_argument("--speed", type=float, default=0.05, help="seconds per frame")
    args = parser.parse_args()

    size = shutil.get_terminal_size(fallback=(80, 24))
    width, height = size.columns, size.lines - 1
    columns = [Column(height) for _ in range(width)]

    try:
        sys.stdout.write(HIDE_CURSOR + CLEAR)
        start = time.time()
        while time.time() - start < args.duration:
            render(columns, width, height)
            for col in columns:
                col.advance()
            time.sleep(args.speed)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
