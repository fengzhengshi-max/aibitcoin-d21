import os

ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: AI is priced for "
    "perfection, Bitcoin only needs fiat to keep failing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
