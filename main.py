"""Five Seconds to Explain the Glass — a house cat's defence.

Writes the single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library; deterministic output, byte-identical
on every run.
"""

import os
from pathlib import Path

ENTRY = "That glass was blocking my sunbeam, so I relocated it to the floor \u2014 you\u2019re welcome."
# Gate: one sentence, 84 characters (1-200), valid UTF-8.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
