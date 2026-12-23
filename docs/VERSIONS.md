# Versions

| Tool | Version | Why |
|---|---|---|
| Python | 3.11, 3.12 or 3.13 | GitHub checks the course on 3.11 and 3.13 |
| pytest | 9.2.0 | See [requirements.txt](../requirements.txt) |
| `actions/checkout` | v4.2.2, pinned to a commit | Used by the automatic check on GitHub |
| `actions/setup-python` | v5.6.0, pinned to a commit | Used by the automatic check on GitHub |

**The pretend model** picks tools by matching words. A real model understands more, and it's less predictable. That's why
Lesson 3.1 runs each task more than once.
