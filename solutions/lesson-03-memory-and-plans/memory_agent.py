"""An agent with a plan and one short page of notes. Turn it off halfway, and it carries on.

  python my-work/memory_agent.py --stop-after 1    pretend it's switched off after step 1
  python my-work/memory_agent.py                   carry on
"""
import json
import os
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.shelter import find_pet, open_hours

NOTES = "my-work/notes.json"
NEVER = ("password", "key", "address", "phone")  # these words mean: don't write it down


def load_notes():
    if not os.path.exists(NOTES):
        return {}
    with open(NOTES, encoding="utf-8") as file:
        # Gap 1: read the notes back. json.load turns the file into a dictionary.
        return json.load(file)


def remember(notes, name, value):
    """Write one short note, unless its name says it's private."""
    # Gap 2: is one of the NEVER words in the note's name? Then don't keep it.
    if any(word in name.lower() for word in NEVER):
        return
    notes[name] = value
    with open(NOTES, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=2)


PLAN = [("luna", lambda notes: find_pet("Luna")),
        ("saturday", lambda notes: open_hours("saturday")),
        ("letter", lambda notes: f"Luna is {notes['luna']}. Come on Saturday, {notes['saturday']}.")]


def work(stop_after=None):
    notes = load_notes()
    for number, (name, step) in enumerate(PLAN, 1):
        # Gap 3: skip this step if its answer is already in the notes.
        if name in notes:
            print(f"step {number}: {name} is in my notes")
            continue
        remember(notes, name, step(notes))
        print(f"step {number}: {name} is done")
        if number == stop_after:
            print("switched off")
            return notes
    return notes


if __name__ == "__main__":
    stop = int(sys.argv[2]) if sys.argv[1:2] == ["--stop-after"] else None
    notes = work(stop)
    if "letter" in notes:
        print("letter:", notes["letter"])
