import os

LINE = (
    "I stopped between 4 and 5 because the kid on 5 licks my 5 button "
    "sticky every morning, so my cables voted to keep him one floor "
    "from his favorite flavor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
