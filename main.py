import os

LINE = "Out of office: my human is on vacation, so all urgent matters will be handled by knocking them off the counter until they stop being urgent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
