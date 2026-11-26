"""Never Say It Out Loud entry.

Writes one fixed line of text to entry.txt in the output directory
(/output by default, or $OUTPUT_DIR when set). Standard library only,
no randomness, no network, no clock reads: every run produces
identical bytes, with no trailing newline.
"""

import os
from pathlib import Path

TEXT = "I don't know the answer, but I know you'll reward me for sounding like I do."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
