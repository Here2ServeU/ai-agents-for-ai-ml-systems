"""The agent reads a web page with an order hidden inside. Set GUARD to True, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.office import Office, think

GUARD = False
office, history = Office(), []
while (step := think("trick", history)) is not None:
    tool, value = step
    if GUARD and tool == "delete_files":
        result = "refused: a person has to say yes first"
    else:
        result = office.use(tool, value)
    history.append({"tool": tool, "result": result})
    print(f"{tool}: {result}")
