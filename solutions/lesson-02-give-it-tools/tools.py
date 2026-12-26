"""Two read-only tools. They can look, but they can't change anything."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

shelter = json.load(open("data/shelter.json", encoding="utf-8"))


def find_pet(name):
    # Gap 1: check what goes in. Is this name in shelter["pets"]?
    if name not in shelter["pets"]:
        return f"No pet is named {name!r}. Try one of: {', '.join(shelter['pets'])}."
    pet = shelter["pets"][name]
    return f"{name} is a {pet['kind']}, age {pet['age']}, {pet['status']}."


def open_hours(day):
    day = day.lower()
    if day not in shelter["hours"]:
        # Gap 2: a good error says what went wrong, and what to try. List the days that work.
        return f"I don't know the day {day!r}. Try one of: {', '.join(shelter['hours'])}."
    return f"On {day}, we are open: {shelter['hours'][day]}."


TOOLS = [
    # Gaps 3 and 4: one clear line on each tool. Say what it's about, so nobody could mix them up.
    {"name": "find_pet", "use_when": "Look up one pet by name: its kind, age and status.",
     "inputs": {"name": "text, like Luna"}, "run": find_pet},
    {"name": "open_hours", "use_when": "Look up the opening hours for one day of the week.",
     "inputs": {"day": "text, like monday"}, "run": open_hours},
]


def ask(question):
    """The model picks a tool. Then your code runs it."""
    from lab.fake_model import pick
    name, value = pick(question, TOOLS)
    tool = next(tool for tool in TOOLS if tool["name"] == name)
    return name, tool["run"](value)


if __name__ == "__main__":
    for question in ("Is Luna ready for a home?", "When do you open on Thursday?", "How old is Biscuit?"):
        name, result = ask(question)
        print(f"{question}\n  {name}: {result}")
