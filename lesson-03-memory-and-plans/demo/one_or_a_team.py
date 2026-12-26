"""The same job, with one agent and with a team. Practice numbers."""
CALL = 0.01  # dollars for one model call
for name, agents, handoffs in [("one agent", 1, 0), ("a team of 5", 5, 4)]:
    calls = 3 * agents + handoffs
    print(f"{name:12} {calls:2} model calls  ${calls * CALL:.2f}  {handoffs} places to drop the ball")
