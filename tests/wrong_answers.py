"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1", "choices.json", '"5": "a"', '"5": "b"', [True, True, False]),
    ("1", "choices.json", '"1": "b"', '"1": "a"', [True, False, True]),
    ("2", "tools.py", "Look up the opening hours for one day of the week.", "Get info about the shelter.", [False, True, False]),
    ("2", "tools.py", 'name not in shelter["pets"]', "False", [True, False, True]),
    ("2", "tools.py", "Try one of: {', '.join(shelter['hours'])}.", "Error 500.", [True, False, True]),
    ("3", "memory_agent.py", "if name in notes:", "if False:", [False, False, True]),
    ("3", "memory_agent.py", "word in name.lower()", "False", [True, True, False]),
    ("4", "safe_agent.py", "len(log) >= max_steps or dollars + STEP_COST > max_dollars + 1e-9", "len(log) >= max_steps", [False, True, True]),
    ("4", "safe_agent.py", "tool in RISKY and not approve(tool, value)", "False", [True, False, False]),
    ("5", "score_agent.py", 'result["steps"] <= max_steps', "True", [False, True, True]),
    ("5", "score_agent.py", '"hand_off": True', '"hand_off": False', [True, True, False]),
]
