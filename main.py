"""Write Grandma's one-line text to the judge's output file."""

import os
from pathlib import Path

LINE = (
    "Dear, I can see your little dot at the bar. It's 2 a.m. "
    "Pancakes at 9, or your mother gets the screenshot. -Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "the text must fit the 120-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
