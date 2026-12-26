"""Write one funny excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry, I was just testing if this meeting could survive without me. "
    "It thrived. I still got homework."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("entry line must be 1-160 non-blank characters")
    path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
