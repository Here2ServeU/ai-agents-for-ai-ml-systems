"""An old, wrong note. Set CLEAN_UP to True, and run it again."""
from datetime import date

CLEAN_UP = False
TODAY = date(2026, 6, 20)
NOTES = [{"day": date(2026, 6, 19), "text": "Luna is adopted"}, {"day": date(2025, 11, 2), "text": "Luna is ready for a home"}]

if CLEAN_UP:
    NOTES = [note for note in NOTES if (TODAY - note["day"]).days <= 30]
print("the agent reads:", NOTES[-1]["text"])
print("so it", "invites a family to meet her" if "ready" in NOTES[-1]["text"] else "congratulates her family")
