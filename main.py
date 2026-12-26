"""Empty coffee cup text at 3 PM; writes entry.txt."""

import os

TEXT = (
    "hi. it's your mug. empty since noon, dramatic since 2:47. "
    "refill me by 3:05 or i tell the office what your 9am 'quick call' really was."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
