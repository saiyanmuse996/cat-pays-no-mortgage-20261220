"""A text from the dog, typed with great urgency and no capitals.

Revision: verified locally that the line stays within the 160-character gate.
"""

import os

ENTRY = (
    "i guarded the house all day and nothing got in. "
    "the couch cushion did explode from the inside though. unrelated."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY


def main():
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            break
        except OSError:
            continue
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
