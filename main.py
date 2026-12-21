#!/usr/bin/env python3
"""Not My Department — entry for make.fun's Funniest Excuse bounty."""

import os
from pathlib import Path

ENTRY = "I heard all 3 alarms. In my dream I was the judge, and I dismissed every one as 'not my department' - then missed the bus."
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert written.strip(), "entry.txt must not be empty"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry length {len(written)} outside {MIN_CHARS}-{MAX_CHARS}"
    )
    print(f"Wrote {len(written)} characters to {entry_path}")


if __name__ == "__main__":
    main()
