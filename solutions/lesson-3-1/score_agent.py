"""Score the result and the path. Fix the weakest spot. Then score it again."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.agent import run_task

RUNS = 3          # an agent may take a different path each time, so run each task more than once
BAR = {"success": 0.9, "cost": 0.01}  # set the bar before you look at the scores
RIGHT_TOOL = {"pet": "find_pet", "hours": "open_hours", "broken": "search"}

BEFORE = {"max_steps": 6, "hand_off": False}
# Gap 1: the weakest spot is the tasks with a broken tool. Which setting fixes that?
AFTER = {"max_steps": 6, "hand_off": True}

tasks = json.load(open("data/tasks.json", encoding="utf-8"))


def passed(task, result, max_steps):
    """The right answer, with the right tool, inside the step limit."""
    # Gap 2: all three must be true. The answer is in result["answer"], and the wanted one is in task["want"].
    return result["answer"] == task["want"] and RIGHT_TOOL[task["kind"]] in result["tools"] and result["steps"] <= max_steps


def score(settings):
    good, dollars, by_kind = 0, 0.0, {}
    for task in tasks:
        for seed in range(RUNS):
            result = run_task(task, settings, seed)
            ok = passed(task, result, settings["max_steps"])
            good += ok
            dollars += result["cost"]
            by_kind.setdefault(task["kind"], []).append(ok)
    total = len(tasks) * RUNS
    # Gap 3: the share of runs that passed, and the average cost of one run.
    return {"success": round(good / total, 2), "cost": round(dollars / total, 4),
            "by_kind": {kind: round(sum(oks) / len(oks), 2) for kind, oks in by_kind.items()}}


if __name__ == "__main__":
    before, after = score(BEFORE), score(AFTER)
    meets = after["success"] >= BAR["success"] and after["cost"] <= BAR["cost"]
    with open("my-work/scores.json", "w", encoding="utf-8") as file:
        json.dump({"before": before, "after": after, "meets_the_bar": meets}, file, indent=2)
    print("before:", before)
    print("after: ", after)
    print("meets the bar:", "yes" if meets else "no")
