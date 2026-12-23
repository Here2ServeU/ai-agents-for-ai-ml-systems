"""A pretend model that picks a tool by reading its label. It's free and offline, and it can be fooled, like a real one."""
import re

TOPICS = {"pet": {"pet", "pets", "name", "age", "kind", "status", "dog", "cat", "rabbit", "adopted", "animal", "ready"},
          "hours": {"open", "opening", "hours", "day", "days", "close", "closed", "closing", "time", "times", "week", "visit"}}
DAYS = "monday tuesday wednesday thursday friday saturday sunday".split()


def words(text):
    return re.findall(r"[a-z]+", text.lower())


def pick(question, tools):
    """Return (tool name, input). With two labels that look alike, it can't tell them apart, so it takes the first."""
    asked = words(question)
    topic = "hours" if any(day in asked for day in DAYS) or {"open", "close", "hours"} & set(asked) else "pet"
    best = max(tools, key=lambda tool: len(TOPICS[topic] & set(words(tool["use_when"]))))
    if topic == "hours":
        value = next((day for day in DAYS if day in asked), "today")
    else:
        names = [word for word in re.findall(r"\b[A-Z][a-z]+\b", question) if word not in ("Is", "How", "What", "Tell", "Can", "Which", "Has")]
        value = names[-1] if names else ""
    return best["name"], value
