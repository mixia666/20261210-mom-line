"""Write one line -- the sentence my mom has repeated ten thousand
times -- to /output/entry.txt.

The line is in Chinese, the language my mom actually says it in, word
for word the way she says it at the dinner table every single night.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness. Pure Python 3.13 standard library.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 200

# The line, exactly as Mom says it every evening, built from the three
# orders she fires off in a single breath: dinner is getting cold,
# homework first with no dawdling, TV only after the homework is done.
# Three clauses in one sentence -- that is the whole mom in one line.
LINE_CLAUSES = (
    "快吃饭！菜都凉了！",
    "吃完赶紧写作业，别磨磨蹭蹭的，",
    "写完再看电视！",
)


def build_line():
    """Return the entry line, validated against the 1-200 char gate."""
    line = "".join(LINE_CLAUSES).strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    return line


def main():
    line = build_line()
    if os.path.isdir(OUTPUT_DIR):
        with open(os.path.join(OUTPUT_DIR, OUTPUT_FILE), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
