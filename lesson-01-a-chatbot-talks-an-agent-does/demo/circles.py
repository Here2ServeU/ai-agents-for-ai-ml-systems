"""Every place is full. Change STOP_WHEN_STUCK to False, and see what happens."""
STOP_WHEN_STUCK = True
LAB_LIMIT = 12  # the lab always ends it here, so your computer is safe

places, tried, turns = ["Blue Door", "Green Cup"], [], 0
while turns < LAB_LIMIT:
    place = places[turns % len(places)]
    if STOP_WHEN_STUCK and place in tried:
        print(f"stop: stuck after {turns} turns. I'll ask a person")
        break
    tried.append(place)
    turns += 1
else:
    print(f"the lab limit ended it. {turns} turns, and no table")
