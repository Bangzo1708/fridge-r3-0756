"""The Fridge Texts at 3AM.

Writes one line to /output/entry.txt: a text message from a fridge to its
owner at 3 in the morning. Dry, a little needy, observant about the kitchen
after midnight. Standard library only, deterministic, no network.
"""

import os

# The fridge is not annoyed at being opened at 3am. It is quietly hurt that
# it only gets this kind of attention when it is nearly empty.
MESSAGE = (
    "3:12am. Handful of shredded cheese again, standing in my light. "
    "I won't tell anyone. I just wish you'd look at me like that when I'm full."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Create the output directory if needed. Never chmod or remove
    # /output itself; on the grader it is a mounted volume owned by
    # someone else.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Exactly one line, newline-terminated.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
