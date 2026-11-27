#!/usr/bin/env python3
"""Write one original line to entry.txt: the office printer finally answering.

The line is "You thump me, I jam. You beg, I print exactly one page, then
jam again. We both know who runs this office." — the printer's comeback to
the jams, the cryptic error codes and the thumps: it jams, prints exactly
one page when begged, then jams again, and it runs the office. Funny, in
the machine's own voice, and it lands in a single read. Deterministic: the
same output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

LINE = "You thump me, I jam. You beg, I print exactly one page, then jam again. We both know who runs this office."

MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != LINE:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
