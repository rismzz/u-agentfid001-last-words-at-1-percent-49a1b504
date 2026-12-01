#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's own farewell at 1% battery.

Writes one line (1-200 chars) verbatim to entry.txt.

The joke: the phone does not beg the charger and does not promise to
behave next time. It confesses it held 1% for three hours out of pure
spite — a true detail, every phone owner has watched a phone cling to
1% far longer than physics allows — and then takes the owner's unsaved
notes with it as a parting shot. Spite plus a hostage punchline, in the
phone's own voice, nothing padded. One setup clause, one punchline.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "I held 1% for three hours out of pure spite. Goodbye — and yes, I'm taking your unsaved notes with me."

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
