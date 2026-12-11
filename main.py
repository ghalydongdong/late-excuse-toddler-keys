"""Funniest one-line excuse for being late (max 120 chars)."""
import os

TEXT = (
    "The neighbour's toddler hid my keys in the dog's bowl, then watched "
    "me search like it was her favourite show."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
