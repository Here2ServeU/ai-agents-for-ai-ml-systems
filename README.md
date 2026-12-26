# AI Agents for AI/ML Systems

**By the end, you build a small agent that uses tools to finish a task, asks before it does anything risky, stays inside a budget, and can be tested.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-a-chatbot-talks-an-agent-does/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you build a small agent that uses tools to finish a task, asks before it does anything risky, stays inside a budget, and can be tested.

## The one picture

**A new helper on day one: a clear job, a few keys, a spending limit, and a boss to ask.**

| A new helper on day one | Your agent | Lesson |
|---|---|:-:|
| Has a clear job | A task, and a rule for when to stop | 1 |
| Gets a few labeled tools | Tools with one clear line each | 2 |
| Keeps one short page of notes | A plan and a memory | 3 |
| Has small keys, a small budget and a boss to ask | Limits, approvals and a log | 4 |
| Gets a review after the first week | Tests for the result and the path | 5 |

## The journey: 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [A Chatbot Talks. An Agent Does.](lesson-01-a-chatbot-talks-an-agent-does/README.md) | *Think, act, look, repeat.* | `choices.json` | 20 min |
| 2 | [Give It Tools](lesson-02-give-it-tools/README.md) | *A clear label on every tool.* | `tools.py` | 25 min |
| 3 | [Memory and Plans](lesson-03-memory-and-plans/README.md) | *Write down what matters. Forget the rest.* | `memory_agent.py` | 25 min |
| 4 | [Limits, Keys, and Asking First](lesson-04-limits-keys-and-asking-first/README.md) | *Small keys. Small budget. Ask first.* | `safe_agent.py` | 25 min |
| 5 | [Prove It Works](lesson-05-prove-it-works/README.md) | *Check the result and the road it took.* | `score_agent.py` | 25 min |

**20 + 25 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches how an agent works inside, with a small loop you can read.

**Not yet:** agent frameworks, connecting real accounts, teams of agents in production and training a model to use tools.

## What you'll be able to do

- Pick the next step, and know when to stop
- Build tools with clear labels
- Give an agent a plan and short notes
- Add a budget, an approval step and a log
- Score the result and the path

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |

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
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| 5 | [Kubernetes for AI/ML Systems](https://github.com/Here2ServeU/kubernetes-for-ai-ml-systems) | Specialty |
| 6 | [LLMs for AI/ML Systems](https://github.com/Here2ServeU/llms-for-ai-ml-systems) | Specialty |
| 7 | [RAG for AI/ML Systems](https://github.com/Here2ServeU/rag-for-ai-ml-systems) | Specialty |
| 8 | [ML and GPUs for AI/ML Systems](https://github.com/Here2ServeU/ml-and-gpus-for-ai-ml-systems) | Specialty |
| 9 | [MLOps for AI/ML Systems](https://github.com/Here2ServeU/mlops-for-ai-ml-systems) | Specialty |
| **10** | **AI Agents for AI/ML Systems** | **You are here** |

It leads to **Zero to AI Ch 12, 16–18** and **ARK Lesson 09 (the crew)**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
