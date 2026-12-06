#!/usr/bin/env python3
import os
from pathlib import Path
import sys
import tempfile

ENTRY = (
    "Nobody actually likes IPAs; some people just built a whole personality "
    "out of suffering through the first sip in public."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(
            f"Entry length must be between 1 and 199 characters, got {len(ENTRY)}."
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=output_dir,
            prefix=".entry.txt.",
            suffix=".tmp",
            delete=False,
        ) as tmp_file:
            tmp_path = tmp_file.name
            tmp_file.write(ENTRY.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
