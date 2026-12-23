"""A small pretend agent to test in Lesson 3.1. Its path changes a little from run to run, like a real one."""
import json
import random

COST_PER_STEP = 0.002  # practice price, in dollars


def run_task(task, settings, seed):
    """Return the answer, the tools it used, how many steps it took and what that cost."""
    dice = random.Random(f"{task['id']}-{seed}")
    steps = 2 + (dice.random() < 0.3) + (dice.random() < 0.1)
    with open("data/shelter.json", encoding="utf-8") as file:
        shelter = json.load(file)
    if task["kind"] == "pet":
        tools, answer = ["find_pet"], shelter["pets"][task["ask"]]["status"]
    elif task["kind"] == "hours":
        tools, answer = ["open_hours"], shelter["hours"][task["ask"]]
    else:  # the tool it needs is broken
        tools, answer = ["search"], "handed to a person" if settings["hand_off"] else f"I'm sure {task['ask']} is fine!"
        steps = steps if settings["hand_off"] else 9
    if dice.random() < 0.03:  # once in a while it wanders off
        steps = 12
    steps = min(steps, settings["max_steps"] + 1)
    return {"answer": answer, "tools": tools, "steps": steps, "cost": round(steps * COST_PER_STEP, 4)}
