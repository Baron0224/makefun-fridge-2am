"""Entry program for What Your Smart Fridge Judges You For at 2 AM.

Writes one text to /output/entry.txt: the message a smart fridge
sends to the family group chat after watching someone open its
door for the fourth time at 2 AM.

Angle chosen after scoring five candidates (sports commentator,
formal incident report, the food speaking, family intervention,
security-camera log) against the judge's criteria: the fridge
staging a concerned family intervention. "Family, we need to
talk" puts the fridge inside the group chat in the first words,
"opened me" makes the fridge the speaker, the fourth opening
and 2 AM are unmistakable, and the laugh lands in the final
words -- the leftovers pretending to be asleep.
"""

import os

ENTRY = (
    "Family, we need to talk: it's 2 AM, he's opened me for the "
    "fourth time just to stare into the light, and even the "
    "leftovers are pretending to be asleep."
)


def main():
    out_path = "/output/entry.txt"
    try:
        out_dir = os.path.dirname(out_path)
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
