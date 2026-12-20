import os

ENTRY = (
    "Can't come in: I rehearsed my sick voice 14 times, "
    "and my real one quit on take 15."
)


def main():
    # Gate: one line, 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
