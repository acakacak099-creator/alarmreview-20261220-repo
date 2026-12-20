#!/usr/bin/env python3
"""Write the one-line alarm clock review entry."""
import os
import stat
from pathlib import Path

ENTRY = (
    "5/5: my alarm clock doesn't wake me, it evicts me from sleep, "
    "then rents it back nine minutes at a time."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
