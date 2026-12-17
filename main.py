"""Write a one-line excuse for being late to work.

The grader runs this file and reads /output/entry.txt, so the program
keeps its behaviour deliberately small: create the output directory if
needed, then write the single excuse line as UTF-8 text.
"""

from pathlib import Path

EXCUSE = (
    "My building's elevator stopped between floors to reconsider "
    "its life choices, and it took me with it."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_excuse(path: Path = OUTPUT_PATH) -> None:
    """Write the excuse as one UTF-8 line, creating parents as needed."""
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise ValueError("excuse must be a single line of 1 to 140 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    write_excuse()


if __name__ == "__main__":
    main()
