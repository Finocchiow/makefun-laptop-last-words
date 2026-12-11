"""The Funniest One-Line Thing Your Laptop Said Before Dying — make.fun entry.

Writes one dying-laptop line (63 of 120 characters, single line,
no trailing newline) to /output/entry.txt, falling back to a local output/
folder when /output is absent.
"""

import os

LINE = "I saved everything. Even the tab you swore you'd read. Goodbye."


def main():
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
