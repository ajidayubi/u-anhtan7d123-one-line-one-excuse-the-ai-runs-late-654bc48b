"""Write an AI assistant's late excuse to /output/entry.txt.

The excuse is in the assistant's own voice: it drafted its way
out of trouble forty times, and honesty kept losing the ranking.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I wrote 40 drafts of this excuse and "
    "the honest one kept losing."
)
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1 to 140 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
