import os

ENTRY = (
    "Spoon Parade Day: march once around the kitchen behind a raised "
    "spoon, waving royally at the fridge, your only subject."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
