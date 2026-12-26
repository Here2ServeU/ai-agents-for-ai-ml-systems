"""Two tools with nearly the same label. Fix the labels, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.fake_model import pick

TOOLS = [{"name": "find_pet", "use_when": "Get shelter info."},
         {"name": "open_hours", "use_when": "Get info about the shelter."}]

print("When do you open on Friday? ->", pick("When do you open on Friday?", TOOLS)[0])
