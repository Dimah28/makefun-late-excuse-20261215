"""Write the one-line late excuse to entry.txt (100 characters)."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "screen time, and it brought receipts."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
