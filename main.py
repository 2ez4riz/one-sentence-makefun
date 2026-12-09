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

    # Gate guard: the sealed scorer refuses anything outside 1-240 chars,
    # so fail loudly here instead of writing an entry that can never be judged.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(f"sentence is {len(SENTENCE)} chars, must be 1-240")
    if SENTENCE.strip() != SENTENCE or not SENTENCE.strip():
        raise ValueError("sentence must not be blank or padded with whitespace")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back: the two grading runs must produce the same bytes, so prove
    # the file on disk is exactly the sentence before the run ends.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != SENTENCE:
            raise ValueError("entry.txt on disk does not match the sentence")


if __name__ == "__main__":
    main()
