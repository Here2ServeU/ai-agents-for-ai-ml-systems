"""Book a table: think, act, look, repeat."""
PLACES = {"Blue Door": "full", "Green Cup": "full", "Red Roof": "free at 19:00"}

for turn, (place, answer) in enumerate(PLACES.items(), 1):
    print(f"turn {turn}")
    print(f"  think: I still need a table. Try {place}")
    print(f"  act:   call {place}")
    print(f"  look:  {answer}")
    if answer != "full":
        print(f"stop: finished. {place}, {answer}")
        break
