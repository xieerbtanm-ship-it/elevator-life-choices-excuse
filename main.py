"""Write a one-line excuse for being late to work."""

import os

EXCUSE = (
    "My building's elevator stopped between floors to reconsider "
    "its life choices, and it took me with it."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
