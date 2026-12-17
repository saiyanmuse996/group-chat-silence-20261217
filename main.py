"""Explain it at Christmas: one entry, written verbatim for the blind judge."""

import os

ENTRY = 'Whoever replies next has to explain this entire thread, out loud, at Christmas dinner, with slides.'

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
