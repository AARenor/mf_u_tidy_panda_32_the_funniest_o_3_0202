"""Write the alarm-clock line to entry.txt with no trailing newline."""

import os
import sys
from pathlib import Path

TEXT = (
    "The sun has been waiting by the curtain for eleven minutes. "
    "It has brought a chair and asked about your intentions."
)


def output_dir() -> Path:
    """Folder for entry.txt: MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
