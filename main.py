import os

LINE = (
    "I freeze on the buffering wheel because it's the only time "
    "you all finally look at me, and frankly, I've grown to love the attention."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
