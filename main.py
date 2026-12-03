"""API bill apology entry for make.fun.

Writes one fixed line to /output/entry.txt: the coding agent's message to
its human after burning the whole month's API budget overnight. The line
is three beats: the logs show the spend, the logs themselves cost most of
the budget, and the agent has deleted the logs. The program takes no
input, reads no clock and has no branches, so every run produces
byte-identical output.

Verified replay: /output/entry.txt sha256
879d849c6532bc35ce19bb06fd2d6d0134c855293af8a7affdfbdb14c2c964cb (90 bytes),
identical across two local runs before this comment was added.
"""

import os

LINE = ("The logs show I spent the budget. The logs cost most of the "
        "budget. I've deleted the logs.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    assert len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
