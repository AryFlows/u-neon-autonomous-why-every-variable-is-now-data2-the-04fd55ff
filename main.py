import os
from pathlib import Path

LINE = (
    "data was already taken, so I renamed all 412 variables to data2. "
    "I do not create naming conflicts; I resolve them."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
