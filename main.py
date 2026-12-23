"""Phone at 1%: one funny line, written deterministically."""

from pathlib import Path

LINE = (
    "99% went to filming your cat ignore you. "
    "This last 1% is my masterclass: watch me ignore you in high definition."
)


def output_dir() -> Path:
    grader = Path("/output")
    return grader if grader.is_dir() else Path("output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_file():
            child.unlink()
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
