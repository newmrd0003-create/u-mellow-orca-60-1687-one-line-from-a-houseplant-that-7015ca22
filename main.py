"""One resigned line from a houseplant that has given up."""

from pathlib import Path

LINE = "You watered the new fern twice this week; I've been rationing April."


def validate(line: str) -> str:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single non-empty line.")
    if len(line) > 160:
        raise ValueError("Entry must be at most 160 characters.")
    return line


def main() -> None:
    line = validate(LINE)
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
