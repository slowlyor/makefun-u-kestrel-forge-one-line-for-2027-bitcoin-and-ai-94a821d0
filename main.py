#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. Standard library only, deterministic, no
network access.
"""

import os

# The prediction: a bold but honestly hedged call ("likely") with concrete,
# checkable thresholds and a date, tying Bitcoin's price to what AI
# agents actually do on-chain by the end of 2027. Each clause can be
# proven right or wrong on 31 Dec 2027: the year-end BTC close, the
# share of on-chain transactions settled by AI agents, and whether any
# agent-run treasury holds 1,000+ BTC.
LINE = (
    "Bitcoin likely ends 2027 above $200,000, with AI agents settling "
    "over 10% of on-chain transactions and at least one agent-run "
    "treasury holding 1,000+ BTC."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert line == line.strip() and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
