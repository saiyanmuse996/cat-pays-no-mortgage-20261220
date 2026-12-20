"""A dog texts home: brave report, suspicious rug update.

No capitals, because paws. The heroism happened from behind
the sofa; the rug, meanwhile, is now several smaller rugs.
Revised after a local run: kept the proud you're-welcome
sign-off, since the dog clearly expects gratitude.
"""

import os.path

DOG_TEXT = (
    "update: the mailman survived again because i was brave from behind "
    "the sofa. also the rug is now in several smaller rugs. you're welcome"
)
LIMIT_CHARS = 160


def guard_gate(message):
    length = len(message)
    assert 1 <= length <= LIMIT_CHARS, f"dog text length {length}"
    assert chr(10) not in message, "one text, one line"
    return message


def write_entry(message):
    last_error = None
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            filename = os.path.join(directory, "entry.txt")
            with open(filename, "w", encoding="utf-8") as out:
                out.write(message)
                out.write("\n")
            return filename
        except OSError as error:
            last_error = error
    raise RuntimeError(f"could not write entry: {last_error}")


def run():
    path_written = write_entry(guard_gate(DOG_TEXT))
    print("dog text saved:", path_written, len(DOG_TEXT))


if __name__ == "__main__":
    run()
