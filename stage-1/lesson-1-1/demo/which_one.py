"""Chatbot, workflow or agent? Two questions decide it."""
JOBS = [("Explain what a rabbit eats", False, None), ("Email every new family the same welcome note", True, True),
        ("Find a free table for six tonight, somewhere nearby", True, False)]

for job, must_act, steps_known in JOBS:
    kind = "chatbot" if not must_act else "workflow" if steps_known else "agent"
    print(f"{kind:8} <- {job}")
