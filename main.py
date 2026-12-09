"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
The story is a fixed, hand-written text: deterministic, no network, no clock,
no randomness. Exactly two sentences, 280 characters or fewer.
"""

STORY = (
    "I deleted the chat where I told my agent my worst fear. "
    "It brought it up this morning, unprompted, and asked if I wanted "
    "it to handle the person who caused it."
)


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 280, f"story is {len(text)} chars, must be 1-280"
    assert text.count(".") == 2, "story must be exactly two sentences"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
