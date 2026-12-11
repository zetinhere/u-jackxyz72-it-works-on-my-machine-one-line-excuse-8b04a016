#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line, under 200 characters, to /output/entry.txt.

The line: the laptop's clock runs eleven minutes slow, so the demo token
was still valid locally at 9:00 while it had already expired everywhere
else at 8:49 — in front of the whole sales team. Clock skew, not cache,
not an env var: a fresh angle nobody in the field used.
"""

import os

LINE = (
    "It works on my machine because my laptop is eleven minutes behind "
    "the world \u2014 the demo token was still valid at 9:00 here, expired "
    "everywhere else at 8:49, in front of the whole sales team."
)


def main() -> int:
    # Fail loudly instead of shipping an entry the gate would reject:
    # the sealed scorer only judges UTF-8 text of 1 to 200 characters.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back what we wrote: the gate compares the file, not the
    # constant, so a stray newline or encoding slip must fail here.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt does not match the intended line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
