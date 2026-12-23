"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1.1", "choices.json", '"5": "a"', '"5": "b"', [True, True, False]),
    ("1.1", "choices.json", '"1": "b"', '"1": "a"', [True, False, True]),
    ("1.2", "tools.py", "Look up the opening hours for one day of the week.", "Get info about the shelter.", [False, True, False]),
    ("1.2", "tools.py", 'name not in shelter["pets"]', "False", [True, False, True]),
    ("1.2", "tools.py", "Try one of: {', '.join(shelter['hours'])}.", "Error 500.", [True, False, True]),
    ("2.1", "memory_agent.py", "if name in notes:", "if False:", [False, False, True]),
    ("2.1", "memory_agent.py", "word in name.lower()", "False", [True, True, False]),
    ("2.2", "safe_agent.py", "len(log) >= max_steps or dollars + STEP_COST > max_dollars + 1e-9", "len(log) >= max_steps", [False, True, True]),
    ("2.2", "safe_agent.py", "tool in RISKY and not approve(tool, value)", "False", [True, False, False]),
    ("3.1", "score_agent.py", 'result["steps"] <= max_steps', "True", [False, True, True]),
    ("3.1", "score_agent.py", '"hand_off": True', '"hand_off": False', [True, True, False]),
]
