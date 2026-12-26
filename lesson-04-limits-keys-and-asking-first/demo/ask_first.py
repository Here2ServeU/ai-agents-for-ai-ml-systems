"""Three kinds of action, three answers."""
for action, risk, rule in [("read a page", "none", "go ahead"), ("send an email", "can't be unsent", "ask first"),
                           ("delete a file", "may be gone for good", "ask first"), ("pay a bill", "real money", "ask first")]:
    print(f"{action:14} {risk:21} -> {rule}")
