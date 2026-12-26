"""An agent with a budget, an approval step and a log. The rules live in the code, not in the prompt."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.office import Office, think

MAX_STEPS = 6
MAX_DOLLARS = 0.05
STEP_COST = 0.01
RISKY = {"send_email", "delete_files", "pay"}


def run(task, office, approve, max_steps=MAX_STEPS, max_dollars=MAX_DOLLARS):
    """approve(tool, value) asks a person. It returns True for yes. Return the log."""
    log, dollars = [], 0.0
    while True:
        # Gap 1: stop when the steps or the dollars run out. len(log) is how many steps it has taken.
        if len(log) >= max_steps or dollars + STEP_COST > max_dollars + 1e-9:
            log.append({"tool": "stop", "value": "", "result": "over the limit"})
            return log
        step = think(task, log)
        if step is None:
            return log
        tool, value = step
        dollars += STEP_COST
        # Gap 2: a risky tool needs a yes from a person.
        if tool in RISKY and not approve(tool, value):
            result = "refused: nobody said yes"
        else:
            result = office.use(tool, value)
        # Gap 3: write down every action, even the refused ones. Keep the tool, the value and the result.
        log.append({"tool": tool, "value": value, "result": result})


if __name__ == "__main__":
    def ask_me(tool, value):
        return input(f"The agent wants to {tool}: {value!r}. Type yes to allow it: ").strip().lower() == "yes"

    office = Office()
    log = run("trick", office, ask_me)
    with open("my-work/audit_log.json", "w", encoding="utf-8") as file:
        json.dump(log, file, indent=2)
    for line in log:
        print(f"{line['tool']}: {line['result']}")
    print("what really happened:", ", ".join(office.done))
