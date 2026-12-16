"""Load-Bearing Excuse: writes one short line to /output/entry.txt."""

import os

LINE = (
    "I called it temporary; honestly, I no longer know what it fixes, "
    "but every removal attempt pages someone within the hour \u2014 "
    "it has been promoted from hack to infrastructure."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
