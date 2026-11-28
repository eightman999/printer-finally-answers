import os
from pathlib import Path

LINE = "PC LOAD LETTER was never an error; it was me begging, in the only language you gave me, for one quiet day without your deadlines."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
