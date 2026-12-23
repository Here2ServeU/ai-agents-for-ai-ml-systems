"""One big task, three small steps. Each step has a finish line you can check."""
PLAN = [("Find out if Luna is ready", "we know her status"), ("Find Saturday's hours", "we know the hours"),
        ("Write a note for the family", "the note has both facts")]
for number, (step, finished_when) in enumerate(PLAN, 1):
    print(f"{number}. {step} (finished when {finished_when})")
