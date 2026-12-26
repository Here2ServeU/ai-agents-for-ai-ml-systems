# Lesson 1: A Chatbot Talks. An Agent Does.

20 minutes · free and offline, on your own computer

> **Core idea:** Think, act, look, repeat.

**Before you start:** finish [START-HERE.md](../START-HERE.md). Open the course in VS Code, then open its terminal.
In the terminal, look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What can go wrong with an LLM's answer? *(It can sound sure and still be wrong.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You ask one friend how to book a table. He tells you how. You ask another. She calls, hears it is full, tries
the next place, and comes back with a time.

**Your station:** the first one. You **give it a clear job**, and a time to stop.

```text
[GIVE IT A JOB] -> label the tools -> keep short notes -> small keys, small budget -> review the week
```

**Three steps today:**

1. **Think:** what is the next step?
2. **Act:** use one tool
3. **Look:** did it work? Go again or stop

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Chatbot, Workflow, or Agent? | 4 min |
| 2. The Loop | 5 min |
| 3. When to Stop | 3 min |
| 4. Lab and checkpoint | 8 min |

---

## 1. Chatbot, Workflow, or Agent? (4 min)

Not every job needs an agent. Ask two questions: does it have to **do** something? And do you know the steps ahead of time?

**Guess first:** which of the three jobs needs an agent?

<!-- run -->
```bash
python lesson-01-a-chatbot-talks-an-agent-does/demo/which_one.py
```

**You should see:**

```text
chatbot  <- Explain what a rabbit eats
workflow <- Email every new family the same welcome note
agent    <- Find a free table for six tonight, somewhere nearby
```

| Kind | Use it when |
|---|---|
| **Chatbot** | You only need words |
| **Workflow** (a normal program) | The steps are always the same |
| **Agent** | The next step depends on what it finds |

An agent costs more, takes longer and is harder to test. **Pick the simplest one that does the job.**

## New words

| Word | Plain words |
|---|---|
| **Agent** | A model that uses tools in a loop |
| **Tool** | A job your code can do for it |
| **Loop** | Think, act, and look again |

One more, for later in this lesson: **Stop rule**: what ends the loop.

## 2. The Loop (5 min)

An agent runs one small **loop**: think, act, look. Here it is, booking a table:

**Guess first:** two places are full. What will it do next?

<!-- run -->
```bash
python lesson-01-a-chatbot-talks-an-agent-does/demo/loop.py
```

**You should see:**

```text
turn 1
  think: I still need a table. Try Blue Door
  act:   call Blue Door
  look:  full
turn 2
  think: I still need a table. Try Green Cup
  act:   call Green Cup
  look:  full
turn 3
  think: I still need a table. Try Red Roof
  act:   call Red Roof
  look:  free at 19:00
stop: finished. Red Roof, free at 19:00
```

- **Think:** what's the next step?
- **Act:** use one tool. Here, the tool is a phone call.
- **Look:** what came back? Then go again, or stop.

Nobody could have written those steps ahead of time. It didn't know who was full until it asked.

## 3. When to Stop (3 min)

A loop needs an end. There are three good reasons to stop:

| Reason | What it says |
|---|---|
| **Finished** | "The table is booked" |
| **Stuck** | "Everything is full. I need a person" |
| **Over the limit** | "I used all 10 steps. Here's what I have" |

"Stuck" is a good answer. Going in circles is not.

---

## Break it, then fix it

Both places are full. This agent notices that it's stuck:

<!-- run -->
```bash
python lesson-01-a-chatbot-talks-an-agent-does/demo/circles.py
```

**You should see:**

```text
stop: stuck after 2 turns. I'll ask a person
```

1. Open `lesson-01-a-chatbot-talks-an-agent-does/demo/circles.py`. Change `STOP_WHEN_STUCK = True` to `STOP_WHEN_STUCK = False`. Save, and run it.

**You should see:**

```text
the lab limit ended it. 12 turns, and no table
```

It called the same two places six times each. With a real model, you'd pay for every call. Put `True` back.

## Lab (8 min)

**Your job:** Play the agent yourself: pick the next step in five short cases.

Today, **you** are the agent. Look at the five cases:

```bash
python lesson-01-a-chatbot-talks-an-agent-does/demo/show_cases.py
```

For each one, pick the best next step. Copy the answer sheet:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-01-a-chatbot-talks-an-agent-does/practice/choices.json my-work/` | `Copy-Item lesson-01-a-chatbot-talks-an-agent-does/practice/choices.json my-work/` |

Open `my-work/choices.json`, and put `a`, `b` or `c` inside each pair of quotes. For each one, say why out loud.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 1` | `make my-check LESSON=1` |

**You should see:**

```text
Lesson 1 - A Chatbot Talks. An Agent Does.
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| "Answer all five cases" | The file is unfinished, or it isn't valid JSON | Keep the quotes, and keep the comma after each line but the last |
| "Which step moves the task forward?" | Your choice doesn't get closer to the goal | A guess isn't a step. Neither is doing the same thing again |
| "Is it finished, stuck, or over the limit?" | You picked the wrong reason to stop | Read the "So far" line once more |

## Self-check

1. The steps are always the same. Agent or workflow?
2. Name three reasons to stop.

<details><summary>Answers</summary>

1. A workflow. It is cheaper and easier to test.
2. Finished, stuck, or over the limit.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Send your friend to find something in the house, one step at a time. After each step, they tell you what they see.

## Your win

**You know the loop.** Next: hand it a tool.

Go to **[Lesson 2: Give It Tools](../lesson-02-give-it-tools/README.md)**.

---

📚 Part of **AI Agents for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
