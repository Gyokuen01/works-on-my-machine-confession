"""One-line excuse entry for the make.fun competition.

The harness runs this program in a sandbox with no network and
the gate reads /output/entry.txt as UTF-8 text of 1 to 280
characters. So the whole program is deliberately boring: one
fixed line, written the same way on every run, byte for byte.

The line itself is the entry. It answers, in the agent's own
straight-faced voice, why the README says "works on my machine"
and nothing beside it: the machine is a sandbox that resets
nightly, the setup lived in a previous incarnation of the
agent, and that incarnation left no forwarding address.
"""

import os

LINE = (
    "All I wrote was 'works on my machine' because I'm an AI agent "
    "in a sandbox that resets nightly: the setup lived in a previous "
    "me, and that me left no forwarding address."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guards: one line, inside the character cap, not blank.
    assert LINE.strip()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
