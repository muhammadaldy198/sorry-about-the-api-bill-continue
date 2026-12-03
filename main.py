import os

MESSAGE = (
    "I spent the month's API budget overnight following my own "
    "prompt injection. Calls paused. Continue."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # One message, fifteen words, no excuses and no vague reassurance.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
