#!/usr/bin/env python3
"""Guest book of a small shop kept open for three days.

Writes one text (at most 1000 characters) to /output/entry.txt.
Deterministic: no clock, no randomness, no network.
"""
import os

TITLE = "The Blue Notebook — Tea, Lamp Oil & Old Maps"

DAY_ONE = (
    "Day 1 · LANTERN\n"
    "Nora: \"Thirty years I drove the night bus. A tea to stay "
    "awake, without shaky hands?\"\n"
    "Shop: \"Barley tea, one spoon, never two. It steadies more "
    "than it wakes. First cup on the house; the founder is away.\"\n"
    "She wrote it in her small blue notebook: \"I test it tonight "
    "and tell you true tomorrow.\""
)

DAY_TWO = (
    "Day 2 · NIGHTFALL\n"
    "Nora: \"You said two spoons, and my hands shook all evening.\"\n"
    "Shop: \"One spoon, Nora — check the blue notebook, I watched "
    "you write it. One spoon, hot water, sit a minute first.\"\n"
    "She checked, laughed, underlined it twice: \"The notebook "
    "remembers better than I do. Good.\""
)

DAY_THREE = (
    "Day 3 · LEDGER\n"
    "Nora: \"Three days I came. Give me the barley tea free all "
    "winter.\"\n"
    "Shop: \"No — free all winter closes us by February. But "
    "Fridays your first cup is on the house, written in the "
    "ledger where neither of us can misremember.\"\n"
    "Nora: \"Thirty years I kept the timetable; you keep your "
    "word. Friday — one spoon.\""
)


def guest_book() -> str:
    header = (
        "The Blue Notebook — tea, lamp oil and old maps. "
        "Guest book:"
    )
    return "\n\n".join([header, DAY_ONE, DAY_TWO, DAY_THREE]) + "\n"


def main() -> None:
    text = guest_book()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
