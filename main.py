import os

TAG = (
    "To: Grandma. From: Your dentures. The fruitcake proposed. "
    "We said yes. Merry Christmas — chew gently."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAG)


if __name__ == "__main__":
    main()
