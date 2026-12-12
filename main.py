"""Write one late excuse to /output/entry.txt."""

import os

LINE = (
    "I held the door for a man carrying a wedding cake, and the "
    "bride's mother promoted me to cake security for ten minutes."
)


def write_entry(output_dir: str) -> str:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-120 characters")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
