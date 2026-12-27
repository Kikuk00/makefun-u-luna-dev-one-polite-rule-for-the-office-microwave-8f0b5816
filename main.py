import os

RULE = (
    "Dearest colleague, kindly cover your soup: it redecorated "
    "the ceiling again yesterday, and the poor ceiling, bless "
    "it, never asked for a makeover. Thank you!"
)


def main():
    assert 1 <= len(RULE) <= 160, len(RULE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
