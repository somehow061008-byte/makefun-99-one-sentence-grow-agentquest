# Entry runner for the #99 bounty: writes the one-sentence AgentQuest growth idea to /output/entry.txt
import os

ENTRY_TEXT = "Give every daily check-in a visible streak flame on the badge itself, so missing a day feels like letting the badge go cold."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)
