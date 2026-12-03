import os

ENTRY = "Someone reply-alled \"remove me from this list\" to 400 people; 38 replied-all \"me too\". It's the most aligned our company has ever been."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
