# Course map

**Course 10 of 12** · 120 minutes · 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

A new helper on day one: a clear job, a few keys, a spending limit, and a boss to ask.

```text
give it a job -> label the tools -> keep short notes -> small keys, small budget -> review the week
```

**20 + 25 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge, in [START-HERE.md](START-HERE.md), are outside the clock.

## The lessons

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1 A Chatbot Talks. An Agent Does.](lesson-01-a-chatbot-talks-an-agent-does/README.md)** | Chatbot, Workflow, or Agent? | 4 min | Use an agent only when the steps can't be known ahead. |
|  | The Loop | 5 min | Walk through one task on paper. |
|  | When to Stop | 3 min | Done, stuck, or out of budget. |
|  | Lab and checkpoint | 8 min | Play the agent yourself: pick the next step in five short cases. |
| **[2 Give It Tools](lesson-02-give-it-tools/README.md)** | What a Tool Looks Like | 4 min | A name, one line, and its inputs. |
|  | The Model Asks. Your Code Acts. | 5 min | Follow one call from start to finish. |
|  | Good Errors | 4 min | "City not found. Try the full name." beats "Error 500." |
|  | Lab and checkpoint | 12 min | Build two read-only tools and let the agent choose. |
| **[3 Memory and Plans](lesson-03-memory-and-plans/README.md)** | Make a Plan | 4 min | Break one task into three steps. |
|  | Short Notes, Long Notes | 4 min | What to keep, and what never to store. |
|  | One Agent or a Team? | 5 min | Start with one. Add another only when the jobs are truly different. |
|  | Lab and checkpoint | 12 min | Give your agent a plan and a notes file for a three-step task. |
| **[4 Limits, Keys, and Asking First](lesson-04-limits-keys-and-asking-first/README.md)** | Small Keys | 4 min | Its own account, with only the access it needs. |
|  | Budgets | 4 min | Most steps, most time, and most money. |
|  | Ask First | 4 min | Sending, paying, and deleting need a yes. |
|  | Orders Hidden in a Page | 4 min | Text it reads is information, not orders. |
|  | Lab and checkpoint | 9 min | Add a budget, an approval step, and a log to your agent. |
| **[5 Prove It Works](lesson-05-prove-it-works/README.md)** | Score the Result | 4 min | 20 tasks with a clear finish line. |
|  | Score the Path | 4 min | Right tools, few steps, and low cost. |
|  | Run It for Real | 4 min | Traces, alerts, and the off switch. |
|  | Lab and checkpoint | 13 min | Test your agent on the task set, fix the weakest spot, and test again. |

## The promise, and what proves it

> By the end, you build a small agent that uses tools to finish a task, asks before it does anything risky, stays inside a budget, and can be tested.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1 | Pick the next step, and know when to stop | Your choices match the answer key, and make check passes. |
| 2 | Build tools with clear labels | It picks the right tool in the test cases, and make my-check passes. |
| 3 | Give an agent a plan and short notes | It finishes after a restart, using its notes, and make check passes. |
| 4 | Add a budget, an approval step and a log | The risky action waits for a yes, the trick page fails, and make check passes. |
| 5 | Score the result and the path | It meets the bar you set for success and cost, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 12, 16–18 · ARK Lesson 09 (the crew)
