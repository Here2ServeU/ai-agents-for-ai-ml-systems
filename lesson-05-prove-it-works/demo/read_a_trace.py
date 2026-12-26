"""A trace is every step it took. Find the step where it went wrong."""
TRACE = [("find_pet", "Luna", "ready for a home", 0.002), ("open_hours", "Sunday", "closed", 0.002),
         ("open_hours", "Sunday", "closed", 0.002), ("open_hours", "Sunday", "closed", 0.002)]
for number, (tool, value, result, cost) in enumerate(TRACE, 1):
    again = "  <- the same call again" if number > 1 and TRACE[number - 2][:2] == (tool, value) else ""
    print(f"{number}. {tool}({value}) -> {result}{again}")
print(f"total: {len(TRACE)} steps, ${sum(step[3] for step in TRACE):.3f}")
