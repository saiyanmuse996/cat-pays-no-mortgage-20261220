"""A dog texts home: vacuum emergency, shoe secured, cat in charge.

No capitals, because paws. Three escalating household crises
arrive in a single text, and the cat pays no rent.
"""

import os.path

DOG_TEXT = (
    "pls come home. the vacuum moved by itself, i have hidden your left "
    "shoe for safety, and the cat is sitting in your chair like she pays rent"
)
LIMIT_CHARS = 160
VACUUM_THREAT_LEVEL = "it moved, therefore it hunts"
SHOE_STATUS = "left shoe relocated to a secure undisclosed cushion"
CAT_RENT_DUE = "seventeen treats and one warm chair, monthly"
DOG_SIGN_OFF = "i remain brave, from a distance"


def household_report() -> str:
    items = [VACUUM_THREAT_LEVEL, SHOE_STATUS, CAT_RENT_DUE]
    return " | ".join(items) + f" | {DOG_SIGN_OFF}"


TREAT_NEGOTIATION = "one biscuit for the shoe location, final offer"
SOFA_FORTRESS = "cushions arranged, perimeter secure, tail deployed"
MAILMAN_VERDICT = "suspicious, as always, monitored from the window"
CHAIR_OWNERSHIP = "under dispute, cat currently winning on points"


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
