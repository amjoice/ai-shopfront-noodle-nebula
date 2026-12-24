"""Noodle Nebula shopfront entry.

Copies the pre-rendered portrait picture to the grading output path.
Standard library only: the sandbox has no Pillow.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    picture = here / "entry.png"
    if not picture.is_file():
        raise FileNotFoundError(f"missing pre-rendered picture: {picture}")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(picture, out_dir / "entry.png")


if __name__ == "__main__":
    main()
