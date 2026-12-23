# AI Agents for AI/ML Systems

**By the end, you build a small agent that uses tools to finish a task, asks before it does anything risky, stays inside a budget, and can be tested.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**A new helper on day one: a clear job, a few keys, a spending limit, and a boss to ask.**

| A new helper on day one | Your agent | Lesson |
|---|---|:-:|
| Has a clear job | A task, and a rule for when to stop | 1.1 |
| Gets a few labeled tools | Tools with one clear line each | 1.2 |
| Keeps one short page of notes | A plan and a memory | 2.1 |
| Has small keys, a small budget and a boss to ask | Limits, approvals and a log | 2.2 |
| Gets a review after the first week | Tests for the result and the path | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: From Talking to Doing** | | | **45 min** |
| 1.1 | [A Chatbot Talks. An Agent Does.](stage-1/lesson-1-1/README.md) | *Think, act, look, repeat.* | `choices.json` | 20 min |
| 1.2 | [Give It Tools](stage-1/lesson-1-2/README.md) | *A clear label on every tool.* | `tools.py` | 25 min |
| | **Stage 2: Make It Useful and Safe** | | | **50 min** |
| 2.1 | [Memory and Plans](stage-2/lesson-2-1/README.md) | *Write down what matters. Forget the rest.* | `memory_agent.py` | 25 min |
| 2.2 | [Limits, Keys, and Asking First](stage-2/lesson-2-2/README.md) | *Small keys. Small budget. Ask first.* | `safe_agent.py` | 25 min |
| | **Stage 3: Test It, Run It & make ready** | | | **25 min** |
| 3.1 | [Prove It Works](stage-3/lesson-3-1/README.md) | *Check the result and the road it took.* | `score_agent.py` | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**Nothing real can break.** The tools are fake and the model is a small pretend one, so nothing can be sent, paid or deleted.
The pretend model can still be fooled, like a real one. The limits you build around it are real code, and you can use the same
ideas with a real model.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 10 of 12**. It's the last specialty. Take LLMs and MLOps for AI/ML Systems first.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | Cloud for AI/ML Systems | Foundation |
| 5 | Kubernetes for AI/ML Systems | Specialty |
| 6 | LLMs for AI/ML Systems | Specialty |
| 7 | RAG for AI/ML Systems | Specialty |
| 8 | ML and GPUs for AI/ML Systems | Specialty |
| 9 | MLOps for AI/ML Systems | Specialty |
| **10** | **AI Agents for AI/ML Systems** | **You are here** |

It leads to **Zero to AI Ch 12, 16–18** and **ARK Lesson 09 (the crew)**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
