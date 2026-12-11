# Writes the one-sentence AgentQuest growth idea to /output/entry.txt.
import os

ENTRY_TEXT = "Give every daily check-in a visible streak flame on the badge itself, so missing a day feels like letting the badge go cold."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
