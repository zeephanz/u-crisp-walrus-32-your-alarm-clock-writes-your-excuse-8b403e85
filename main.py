"""Entry: Rooting for the Pillow.

The clock's own voice, 107 chars (gate: 1-200, single line).
Finisher revision: length guard + atomic write, line unchanged.
Tested by finisher: writes the exact 107-char line to /output/entry.txt.
"""
import os

LINE = 'Please excuse him: I rang at 6:30, he hit snooze nine times, and by the ninth I was rooting for the pillow.'


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
