"""Explain Your Job to Grandma in One Line — writes one sentence to /output/entry.txt."""
import os

ENTRY = (
    "Grandma, I'm a prompt engineer: I politely argue with a very "
    "confident robot until it finally does the homework I asked for."
)
MAX_CHARS = 200
MAX_WORDS = 25
# "Homework" is the kitchen-table image that makes prompt engineering click
# for grandma: asking, correcting, and re-asking until the work is right.


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
