"""Load-Bearing Excuse: writes one short line to /output/entry.txt."""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "I called it temporary; honestly, I no longer know what it fixes, "
    "but every removal attempt pages someone within the hour \u2014 "
    "it has been promoted from hack to infrastructure."
)


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the single entry line to *path*, creating its directory.

    The write is atomic: content lands in a sibling temp file first and is
    then renamed over the target, so a reader never sees a partial line.
    Encoding and newline are pinned so output is byte-identical anywhere.
    """
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
