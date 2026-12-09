"""One Sentence to Grow AgentQuest.

Writes the entry's single sentence to /output/entry.txt.
Deterministic: the same fixed sentence on every run, stdlib only.
"""

SENTENCE = (
    "Add a seven-day streak badge that mints only after seven consecutive "
    "daily check-ins, so the badge gives people a reason to return every day "
    "and every completed streak becomes a new mint."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
