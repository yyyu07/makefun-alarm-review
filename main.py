import os

TEXT = (
    "Five stars: at 6:30 a.m. it wakes me so violently my ancestors "
    "sit up in their graves asking if the war is over."
)

assert 0 < len(TEXT) <= 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
