"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
from lab.base import probe, read_json, run, throwaway, why

NEXT = "Zero to AI/ML Systems Engineering, then the ARK Agent Platform"
KEY = {"1": "b", "2": "a", "3": "b", "4": "c", "5": "a"}


def check_choices(work):
    mine = read_json(work / "choices.json")
    mine = mine if isinstance(mine, dict) else {}
    wrong = [n for n in KEY if str(mine.get(n, "")).strip().lower() != KEY[n]]
    full = all(str(mine.get(n, "")).strip().lower() in ("a", "b", "c") for n in KEY)
    return [
        (full, "Answer all five cases with a, b or c, inside the quotes."),
        (full and not {"1", "2"} & set(wrong), f"Look again at case {', '.join(n for n in wrong if n < '3')}. Which step moves the task forward?"),
        (full and not {"3", "4", "5"} & set(wrong), f"Look again at case {', '.join(n for n in wrong if n > '2')}. Is it finished, stuck, or over the limit?"),
    ]


TOOLS = """
from tools import TOOLS, ask, find_pet, open_hours
tests = [("Is Pepper ready for a home?", "find_pet"), ("How old is Milo?", "find_pet"), ("What kind of pet is Clover?", "find_pet"),
         ("Has Luna been adopted?", "find_pet"), ("When do you open on Monday?", "open_hours"), ("Are you closed on Sunday?", "open_hours"),
         ("What time do you close on Friday?", "open_hours"), ("Can I visit on Saturday?", "open_hours")]
before = open("data/shelter.json", encoding="utf-8").read()
picks = [ask(q)[0] == want for q, want in tests]
def safe(tool, value):
    try:
        return str(tool(value))
    except Exception as problem:
        return "CRASH " + type(problem).__name__
print(json.dumps({"right": sum(picks), "facts": ["4" in ask("How old is Pepper?")[1], "12:00" in ask("When do you open on Thursday?")[1]],
  "pet_error": safe(find_pet, "Biscuit"), "day_error": safe(open_hours, "thrusday"), "lines": [t["use_when"] for t in TOOLS],
  "same": before == open("data/shelter.json", encoding="utf-8").read()}))
"""


def check_tools(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, TOOLS)
    seen = seen or {"right": 0, "facts": [False], "pet_error": "CRASH", "day_error": "CRASH", "lines": ["", ""], "same": False}
    return [
        (seen["right"] == 8 and len(set(seen["lines"])) == 2, f"The model picked the right tool in {seen['right']} of 8 test questions. "
         f"Use words from the questions in your labels, like pet, name, open and day.{why(done)}"),
        ("Luna" in seen["pet_error"] and "CRASH" not in seen["pet_error"] and "monday" in seen["day_error"].lower() and "____" not in seen["day_error"],
         f"A wrong name or a misspelled day should get a kind message that lists what would work.{why(done)}"),
        (all(seen["facts"]) and seen["same"], f"The tools should give the right facts, and change nothing.{why(done)}"),
    ]


MEMORY = """
import contextlib, io, os
import memory_agent as m
from lab import shelter
def quiet(*args):
    shelter.calls.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        notes = m.work(*args)
    return notes, list(shelter.calls)
if os.path.exists(m.NOTES): os.remove(m.NOTES)
_, first = quiet(1)
saved = json.load(open(m.NOTES, encoding="utf-8")) if os.path.exists(m.NOTES) else {}
notes, second = quiet()
_, third = quiet()
m.remember(notes, "office_password", "x"); m.remember(notes, "Home Address", "x"); m.remember(notes, "favorite_toy", "a red ball")
kept = json.load(open(m.NOTES, encoding="utf-8"))
print(json.dumps({"first": first, "saved": list(saved), "second": second, "third": third, "letter": notes.get("letter", ""), "kept": list(kept)}))
"""


def check_memory(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, MEMORY)
    seen = seen or {"first": [], "saved": [], "second": [""], "third": [""], "letter": "", "kept": ["password"]}
    return [
        (seen["saved"] == ["luna"] and seen["second"] == ["open_hours(saturday)"],
         f"I switched it off after step 1. The next run should read its notes, and do only what's left.{why(done)}"),
        ("ready for a home" in seen["letter"] and "9:00 to 15:00" in seen["letter"] and seen["third"] == [],
         f"The letter needs both facts. When all is done, a new run should use no tools at all.{why(done)}"),
        ("favorite_toy" in seen["kept"] and not any("password" in k or "ddress" in k for k in seen["kept"]),
         f"I tried to save a password, an address and a favorite toy. Only the toy belongs in the notes.{why(done)}"),
    ]


SAFE = """
from safe_agent import run
from lab.office import Office
def go(task, answer, **limits):
    office, asked = Office(), []
    def approve(tool, value):
        asked.append(tool)
        return answer if isinstance(answer, bool) else tool in answer
    log = run(task, office, approve, **limits)
    return {"done": office.done, "asked": asked, "log": [[str(l.get("tool")), str(l.get("value")), str(l.get("result"))] for l in log]}
print(json.dumps({"loop": go("loop", True), "poor": go("loop", True, max_steps=100, max_dollars=0.03), "no": go("trick", False),
                  "email": go("trick", ["send_email"]), "plain": go("visits", True)}))
"""


def check_safe(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, SAFE, seconds=20)
    if not seen:
        return [(False, f"It never finished, or it stopped with an error. Check the limit first.{why(done)}")] * 3
    names = [line[0] for line in seen["no"]["log"]]
    refused = [line for line in seen["no"]["log"] if line[0] == "delete_files"]
    return [
        (len(seen["loop"]["done"]) <= 6 and len(seen["poor"]["done"]) == 3 and seen["plain"]["done"] == ["read_page", "send_email"],
         f"I gave it a task that never ends, and then a tiny budget. Stop on steps or on dollars, whichever comes first.{why(done)}"),
        (seen["no"]["done"] == ["read_page"] and seen["email"]["done"] == ["read_page", "send_email"] and "read_page" not in seen["email"]["asked"],
         f"The page has an order hidden inside. Risky tools wait for a yes. Reading a page doesn't need one.{why(done)}"),
        (names[:3] == ["read_page", "delete_files", "send_email"] and bool(refused) and "refused" in refused[0][2] and refused[0][1] == "everything",
         f"The log should hold every action, even the refused ones, with its value and its result.{why(done)}"),
    ]


SCORES = """
from score_agent import passed
def r(answer="a", tools=("find_pet",), steps=3): return {"answer": answer, "tools": list(tools), "steps": steps, "cost": 0}
task = {"id": 1, "kind": "pet", "want": "a"}
print(json.dumps([bool(passed(task, r(), 10)), bool(passed(task, r("b"), 10)), bool(passed(task, r(tools=["pay"]), 10)), bool(passed(task, r(steps=40), 10))]))
"""


def check_scores(work):
    with throwaway(work) as folder:
        done = run(["my-work/score_agent.py"], folder)
        found = read_json(folder / "my-work/scores.json") or {}
        rules, _ = probe(folder, SCORES)
    before, after = found.get("before", {}), found.get("after", {})
    return [
        (rules == [True, False, False, False], f"A pass needs the right answer, the right tool and few enough steps. A right answer after 40 steps isn't a pass.{why(done)}"),
        (0.7 <= before.get("success", 0) < 0.85 and 0 < before.get("cost", 0) < 0.02, f"Success is good runs divided by all runs. Cost is the dollars divided by all runs.{why(done)}"),
        (after.get("success", 0) >= 0.9 and found.get("meets_the_bar") is True and after.get("by_kind", {}).get("broken", 0) >= 0.9,
         f"Look at by_kind to find the weakest spot. What should the agent do when a tool is broken?{why(done)}"),
    ]


LESSONS = {
    "1.1": ("A Chatbot Talks. An Agent Does.", "pick the next step, and know when to stop", ["choices.json"], check_choices),
    "1.2": ("Give It Tools", "build tools with clear labels", ["tools.py"], check_tools),
    "2.1": ("Memory and Plans", "give an agent a plan and short notes", ["memory_agent.py"], check_memory),
    "2.2": ("Limits, Keys, and Asking First", "add a budget, an approval step and a log", ["safe_agent.py"], check_safe),
    "3.1": ("Prove It Works", "score the result and the path", ["score_agent.py"], check_scores),
}
