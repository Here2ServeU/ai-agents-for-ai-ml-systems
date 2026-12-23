"""Same house, two roads. Which driver would you hire?"""
LIMIT = 10
for name, arrived, steps, lawn in [("driver A", True, 6, False), ("driver B", True, 4, True), ("driver C", True, 40, False)]:
    problems = [text for text, bad in [("drove over the lawn", lawn), (f"{steps} steps, and the limit is {LIMIT}", steps > LIMIT)] if bad]
    print(f"{name}: arrived. {'hire' if not problems else 'no: ' + ', '.join(problems)}")
