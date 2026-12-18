#!/usr/bin/env python3
"""What your smart fridge judges you for at 2 AM — v3.

Deliverable and gate
--------------------
Running this program writes one sentence to
``output/entry.txt`` (or ``/output/entry.txt`` when the
harness provides that mount): the message a smart fridge
sends to the family group chat after watching someone open
its door for the fourth time at 2 AM. The sealed gate
allows UTF-8 text of 1 to 180 characters.

Judging criteria (sealed RULES, in order)
-----------------------------------------
1. Stays on the premise: one sentence a smart fridge
   might send after the fourth opening at 2 AM; a line
   missing the 2 AM and fourth-opening detail loses.
2. Punchline timing: the laugh lands in the final few
   words, built to hit at once as a chat message. A line
   that spends its opening words on setup is weaker.
3. Relatable specificity: exact 2 AM details, like the
   cold glow of the open door or the shelf stared into.
4. Originality: a fresh angle rather than a familiar
   fridge or late-night-snack joke retold straight.
5. Clean, natural English that passes in any group chat.

Round-1 debrief (why v3 exists)
-------------------------------
The entered line -- "Family, we need to talk: it's 2 AM,
he's opened me for the fourth time just to stare into the
light, and even the leftovers are pretending to be
asleep." -- scored 479972, rank 2568 of 4416. The board
around that rank is a dense cluster within a few hundred
points: a hummus "just looking" line just above, a pasta
"first move" line just below. Against the criteria:
criterion 1 was met (2 AM, fourth opening, group chat),
criterion 3 was adequate ("stare into the light"), and
the leaks were criteria 2 and 4. "Family, we need to
talk" spends the opening on setup, which the brief
explicitly calls the weaker shape, and "leftovers
pretending to be asleep" is food personification -- the
same mechanism as the hummus and pasta neighbours, so
the line was on-premise but not distinct. v3 therefore
opens on the premise itself and replaces the
personified leftovers with an image no neighbour runs.

Candidates adjudicated for v3
-----------------------------
A. Slot machine: "2 AM, fourth visit: I'm a fridge, not
   a slot machine -- the cheese isn't going to change."
   Criterion 2 is clean, but the board already carries a
   "Not a slot machine" entry two ranks above the old
   line, so criterion 4 fails outright.

B. Password rule: "Fourth opening at 2 AM -- new rule: I
   need a password now, and it's 'go to sleep.'" The
   fridge setting a rule is a fresh voice (criterion 4)
   and "go to sleep" lands last (criterion 2), but the
   line has no physical 2 AM detail for criterion 3 to
   grip: nothing in it could not be said at noon.

C. Campfire (SHIPPED): "Fourth opening at 2 AM: he's
   not even hungry, he's just standing in my light like
   it's a campfire." Criterion 1: the first four words
   are the premise, no setup spent. Criterion 3:
   "standing in my light" is the exact cold-glow detail
   the brief names, and "not even hungry" is the
   recognizable truth of every 2 AM opening. Criterion
   4: the campfire re-reads the glow as the one light
   people gather around and stare into for no reason,
   which no neighbour's mechanism does. Criterion 2:
   "campfire" is the final word, so the re-read and the
   laugh arrive together. Criterion 5: 98 characters of
   plain chat English. The fridge never raises its
   voice; it just reports that its door light has become
   the household campfire, and the understatement is the
   judgment.

Revision pass: the first v3 draft ended "...like it's a
campfire, somebody come get him," which spent the final
beat on a plea after the image had already landed.
Cutting it put "campfire" last, where criterion 2 wants
the laugh. The code below freezes that reasoning.
``validate`` locks the premise opening, the not-hungry
beat, the standing-in-light detail and the campfire
final word, in that order, and bans the v2 mechanisms
(family-talk setup, personified leftovers) so they
cannot creep back in.
"""

import os

# --- Gate contract and editorial locks, named explicitly ---
MIN_CHARS = 1
MAX_CHARS = 180
EXPECTED_WORDS = 19
REQUIRED_OPENING = "Fourth opening at 2 AM:"
NOT_HUNGRY_BEAT = "not even hungry"
LIGHT_BEAT = "standing in my light"
REQUIRED_ENDING = "like it's a campfire."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = (
    "Fourth opening at 2 AM: he's not even hungry, "
    "he's just standing in my light like it's a campfire."
)


def validate(text):
    """Check the entry against the gate and the editorial locks.

    Returns the exact UTF-8 payload to write. Every
    assertion names the criterion it protects.
    """
    assert isinstance(text, str), type(text)
    payload = text.encode("utf-8")
    # Gate: 1 to 180 characters of UTF-8, not only whitespace.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), repr(text)
    assert "  " not in text, repr(text)
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    # Criterion 5 (second pass): chat-natural means no
    # semicolon hinge and exactly one sentence break, so
    # the line reads as one message, not two.
    assert ";" not in text, text
    assert text.count(".") == 1, text
    # Criterion 1: the premise is the opening, not setup.
    assert text.startswith(REQUIRED_OPENING), text
    # Criterion 3: the recognizable truth, then the named
    # cold-glow detail, in that order.
    assert NOT_HUNGRY_BEAT in text, text
    assert LIGHT_BEAT in text, text
    # Criterion 1 (second pass): the fridge speaks in
    # first person -- "my light" is what makes the
    # narrator the fridge rather than a bystander, and
    # losing it would lose the premise's speaker.
    assert "my light" in text, text
    assert text.count("he's") == 2, text
    # Criterion 2: the campfire re-read is the final word.
    assert text.endswith(REQUIRED_ENDING), text
    assert words[-1] == "campfire.", words[-1]
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(NOT_HUNGRY_BEAT),
        text.index(LIGHT_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # Criterion 4 regression locks: the v2 setup opening
    # and the crowded food-personification mechanism must
    # not creep back in.
    for banned in ("Family, we need to talk", "leftovers",
                   "pretending", "slot machine"):
        assert banned not in text, banned
    return payload


def _chmod_quietly(path, mode):
    """Apply *mode* if permitted; never mask a content error.

    Directories are tightened to 0755 and the entry file
    to 0644 as the submission contract requires, but a
    sandbox that refuses chmod should still get a correct
    entry, so OS errors are absorbed here and nowhere
    else.
    """
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def write_entry(payload):
    """Persist *payload* atomically and re-validate from disk.

    The payload is written to a temporary sibling, given
    its final permissions, and renamed over ``entry.txt``
    so the destination is never seen half-written. Reading
    the result back and running ``validate`` on the
    decoded text proves the scorer will receive exactly
    the line that passed validation in memory.
    """
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    _chmod_quietly(out_dir, DIR_MODE)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = final_path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(payload)
    _chmod_quietly(tmp_path, FILE_MODE)
    os.replace(tmp_path, final_path)
    _chmod_quietly(final_path, FILE_MODE)
    with open(final_path, "rb") as handle:
        landed = handle.read()
    assert landed == payload, landed
    validate(landed.decode("utf-8"))
    return final_path


def main():
    payload = validate(ENTRY)
    written_to = write_entry(payload)
    print(f"wrote {written_to} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
