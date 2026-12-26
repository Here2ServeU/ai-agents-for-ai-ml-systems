"""Three limits. The first one it hits ends the run."""
LIMITS = {"steps": 10, "seconds": 60, "dollars": 0.05}
used = {"steps": 0, "seconds": 0, "dollars": 0.0}
while all(used[name] < limit for name, limit in LIMITS.items()):
    used = {"steps": used["steps"] + 1, "seconds": used["seconds"] + 4, "dollars": round(used["dollars"] + 0.01, 2)}
hit = next(name for name, limit in LIMITS.items() if used[name] >= limit)
print(f"stopped after {used['steps']} steps, {used['seconds']} seconds and ${used['dollars']:.2f}. The {hit} limit ended it")
