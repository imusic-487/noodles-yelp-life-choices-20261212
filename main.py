"""Write one Yelp-style review from a packet of instant noodles."""

import os
from pathlib import Path


ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:07 a.m. in your "
    "unwashed mug over a 9 a.m. deadline: I'm not dinner, I'm your "
    "emergency contact — and I'm resigning."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
