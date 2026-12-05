"""One Line to Your Past Self Before That Trade.

Writes the single line to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt)
and prints it to stdout.
"""

import os
from pathlib import Path

LINE = (
    # Exactly one sentence: one trailing period, no abbreviations or domains,
    # so the single-sentence count stays at 1.
    "Hey, past me \u2014 that 25x long on SOL you are about to open at 3am "
    "because a stranger on X said it was going to the moon will liquidate "
    "you before breakfast, so close the app and go to sleep."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
