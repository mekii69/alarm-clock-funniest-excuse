"""The Alarm Clock's Funniest Excuse: write one excuse line to /output/entry.txt.

The line is spoken by the clock itself, in the first person. The joke
turns on the clock's own hands: after being snoozed nine times, its
hands file for workers' comp. The line is 75 characters, inside the
competition's 100-character cap. Deterministic: the same bytes on every
run. No network, no input.
"""

import os

EXCUSE = "I rang nine times. You snoozed me so hard my hands filed for workers' comp."

MAX_EXCUSE_LEN = 100


def main() -> None:
    stripped = EXCUSE.strip()
    if not 1 <= len(stripped) <= MAX_EXCUSE_LEN:
        raise ValueError("excuse must be 1 to 100 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
