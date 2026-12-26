import os

LINE = (
    "Shh—if the cat hears you, she'll demand breakfast at 6:04, "
    "and then we're both awake and I'm still the only one with a job."
)


def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(LINE) <= 160
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
