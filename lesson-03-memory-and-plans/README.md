# Lesson 3: Memory and Plans

25 minutes · free and offline, on your own computer

> **Core idea:** Write down what matters. Forget the rest.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Who runs the tool: the model or your code? *(Your code. The model only asks.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A helper with no notes asks your name every hour. A helper who writes down everything can't find anything. A
good one keeps one short page.

**Your station:** the third one. You **keep one short page of notes**.

```text
give it a job -> label the tools -> [KEEP SHORT NOTES] -> small keys, small budget -> review the week
```

**Three steps today:**

1. Plan the steps
2. Keep short notes
3. Look up the rest

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Make a Plan | 4 min |
| 2. Short Notes, Long Notes | 4 min |
| 3. One Agent or a Team? | 5 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Make a Plan (4 min)

"Get Luna ready for adoption day" is too big for one step. So write a **plan** first. Each step gets a finish line:

**Guess first:** how many steps does this job need?

<!-- run -->
```bash
python lesson-03-memory-and-plans/demo/make_a_plan.py
```

**You should see:**

```text
1. Find out if Luna is ready (finished when we know her status)
2. Find Saturday's hours (finished when we know the hours)
3. Write a note for the family (finished when the note has both facts)
```

"Finished when" matters. Without it, an agent can work on step 1 all day.

Three to five steps is plenty. If you need twenty, it may be two tasks.

## New words

| Word | Plain words |
|---|---|
| **Short-term memory** | What is in the current chat |
| **Long-term memory** | Notes saved for later |
| **Plan** | The steps it aims to take |

One more, for later in this lesson: **Hand-off**: passing work to another agent.

## 2. Short Notes, Long Notes (4 min)

An agent has two kinds of memory:

| | Like | What it holds |
|---|---|---|
| **Short-term** | What you can keep in your head | The current chat. It's gone when the chat ends |
| **Long-term** | A page of notes | Short facts, saved in a file |

So what goes on the page?

**Guess first:** four facts. Which ones belong in the notes?

<!-- run -->
```bash
python lesson-03-memory-and-plans/demo/what_to_keep.py
```

**You should see:**

```text
keep    Luna is ready for a home (the next step needs it)
forget  Hello! How are you today? (nobody needs it later)
NEVER   The office password (notes can leak)
NEVER   The family's home address (this task doesn't need it)
```

Write down what the next step needs. Look up the rest when you need it. And **never** store passwords, keys, or private details.
Notes get copied, shared and leaked.

## 3. One Agent or a Team? (5 min)

You could split the job between five agents. Each time one passes work to another, that's a **hand-off**. Each hand-off can lose
something.

**Guess first:** is a team of five cheaper than one agent?

<!-- run -->
```bash
python lesson-03-memory-and-plans/demo/one_or_a_team.py
```

**You should see:**

```text
one agent     3 model calls  $0.03  0 places to drop the ball
a team of 5  19 model calls  $0.19  4 places to drop the ball
```

**Start with one.** Add another only when the jobs are truly different, like one that writes and one that checks. If one agent with
three tools can do it, you don't need a team.

---

## Break it, then fix it

Notes go stale. This agent trusts an old one:

<!-- run -->
```bash
python lesson-03-memory-and-plans/demo/old_notes.py
```

**You should see:**

```text
the agent reads: Luna is ready for a home
so it invites a family to meet her
```

Luna was adopted yesterday. A family is about to drive over to meet a cat who isn't there.

1. Open `lesson-03-memory-and-plans/demo/old_notes.py`. Change `CLEAN_UP = False` to `CLEAN_UP = True`. Save, and run it.

**You should see:**

```text
the agent reads: Luna is adopted
so it congratulates her family
```

It threw out notes older than 30 days. Put `False` back.

## Lab (12 min)

**Your job:** Give your agent a plan and a notes file for a three-step task.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-memory-and-plans/practice/memory_agent.py my-work/` | `Copy-Item lesson-03-memory-and-plans/practice/memory_agent.py my-work/` |

Open `my-work/memory_agent.py`, and fill the three gaps:

- [ ] **Gap 1:** read the notes back from the file.
- [ ] **Gap 2:** spot a private note, and don't keep it.
- [ ] **Gap 3:** skip a step that's already in the notes.

Switch it off after step 1. Then turn it on again:

```bash
python my-work/memory_agent.py --stop-after 1
python my-work/memory_agent.py
```

**You should see:** the second run says `luna is in my notes`, and then it finishes steps 2 and 3. Open `my-work/notes.json`, and read
its page.

To start over, delete `my-work/notes.json`.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - Memory and Plans
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `JSONDecodeError` | The file isn't valid JSON | The notes file is broken. Delete `my-work/notes.json`, and run it again |
| The second run does step 1 again | It doesn't see that step 1 is done | Look at gap 3. Is the step's name in the notes? |
| The password was saved | Your filter missed it | `name.lower()` makes it all small letters. Look for the word inside it |

## Self-check

1. What should never go in memory?
2. Why not start with five agents?

<details><summary>Answers</summary>

1. Passwords, keys, and private details it does not need.
2. More cost, more waiting, and more ways to fail.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Give your friend a three-step job, and interrupt them after step 1. Could someone else carry on from their notes?

## Your win

**It remembers what matters.** Next: give it limits.

Go to **[Lesson 4: Limits, Keys, and Asking First](../lesson-04-limits-keys-and-asking-first/README.md)**.

---

📚 Part of **AI Agents for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
