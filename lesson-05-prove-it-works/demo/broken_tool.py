"""The tool is broken. Does the agent hand off, or make something up? Set HAND_OFF to True, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.agent import run_task

HAND_OFF = False
task = {"id": 15, "kind": "broken", "ask": "the vet's phone"}
result = run_task(task, {"max_steps": 6, "hand_off": HAND_OFF}, seed=1)
print("it says:", result["answer"])
