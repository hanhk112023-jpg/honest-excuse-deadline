"""The honest excuse for a missed deadline, in one line.

The confession is specific and small: the easy tenth done three times
to feel productive, the hard part avoided until it turned urgent, and
a heroic panic at exactly the speed the work needed all along. Honest
enough to be recognisable, with the twist saved for the end.
"""

import os

EXCUSE = (
    "Sorry it's late: I did the easy 10% three times to feel productive, "
    "avoided the hard part until it became urgent, then heroically "
    "panicked at exactly the speed I should have worked."
)


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
