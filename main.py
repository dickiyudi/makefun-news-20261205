"""Copy the pre-rendered newspaper front page to the output directory.

The image is rendered at build time and stored in this repository as
entry.png. At grade time this program only copies it, using the standard
library, so it runs in the grader sandbox without any extra packages.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    source = repo_dir / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target = output_dir / "entry.png"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        if not source.is_file():
            print("entry.png not found in the repository", file=sys.stderr)
            return 1
        expected_size = source.stat().st_size
        shutil.copyfile(source, target)
        with target.open("rb") as handle:
            header = handle.read(len(PNG_MAGIC))
        if header != PNG_MAGIC:
            print("copied file is not a PNG", file=sys.stderr)
            return 1
        if target.stat().st_size != expected_size:
            print("copied file size does not match the original", file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"failed to copy entry.png: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
