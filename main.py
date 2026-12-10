"""Entry for make.fun's "The One-Sentence Dev Horror Story".

Writes one sentence (at most 200 characters): a horror story for
developers that names a real nightmare and lands the scare quietly.
"""

import os

STORY = (
    "The backup script had run flawlessly for three years, writing "
    "'success' every single night to a log nobody read, in a folder "
    "that did not exist."
)


def main() -> None:
    assert len(STORY) <= 200, len(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
