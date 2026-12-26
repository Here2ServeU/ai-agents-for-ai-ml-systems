"""A fast way to stop it: before each step, the agent looks at the switch."""
switch = ["on", "on", "off", "off"]
for step, state in enumerate(switch, 1):
    if state == "off":
        print(f"step {step}: the switch is off. Stopping now")
        break
    print(f"step {step}: working")
