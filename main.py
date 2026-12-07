#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single original one-line roast of overhyped AI agents to
/output/entry.txt. Stdlib only.
"""

import os

LINE = (
    "AI agents are just middle managers with GPUs: they schedule meetings "
    "about work they never did and ask you to sign off on it."
)


def _write(path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            _write(target)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any target")


if __name__ == "__main__":
    main()
