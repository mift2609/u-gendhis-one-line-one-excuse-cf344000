#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence (<=200 chars) excusing why a game studio
delayed its biggest game again, to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os
import stat

LINE = (
    "We delayed the launch because the game's own NPCs unionized and are "
    "demanding weekends off, and frankly, after reading their list, we agree "
    "with them."
)


def main() -> None:
    # One sentence, one line, no trailing whitespace: the gate rejects
    # anything over 200 chars or anything that is not a single line.
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 200, f"entry too long: {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
