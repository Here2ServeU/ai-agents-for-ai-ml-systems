"""What goes in the notes?"""
THINGS = [("Luna is ready for a home", "keep", "the next step needs it"), ("Hello! How are you today?", "forget", "nobody needs it later"),
          ("The office password", "NEVER", "notes can leak"), ("The family's home address", "NEVER", "this task doesn't need it")]
for thing, choice, reason in THINGS:
    print(f"{choice:7} {thing} ({reason})")
