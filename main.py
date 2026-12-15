"""Write the one-line excuse for the missed 9 AM call to entry.txt."""

import os
from pathlib import Path

EXCUSE = "Sorry, my toddler hid my phone in her toy oven — I found it at 9:07, buzzing and done."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
