# Lesson 2: Give It Tools

25 minutes · free and offline, on your own computer

> **Core idea:** A clear label on every tool.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Name three reasons to stop. *(Finished, stuck, or over the limit.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You hand a helper a box of tools with no labels. They pick up the wrong one. With a name and one line on each,
they get it right.

**Your station:** the second one. You **label its tools**.

```text
give it a job -> [LABEL THE TOOLS] -> keep short notes -> small keys, small budget -> review the week
```

**Three steps today:**

1. Name it and say when to use it
2. Check what goes in
3. Return a clear answer, even when it fails

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. What a Tool Looks Like | 4 min |
| 2. The Model Asks. Your Code Acts. | 5 min |
| 3. Good Errors | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. What a Tool Looks Like (4 min)

A **tool** is a job your code can do. The model never sees the code. It only sees three things:

```text
name:     find_pet
use when: Look up one pet by name: its kind, age and status.
inputs:   name (text, like Luna)
```

That middle line does most of the work. The list of inputs is the **schema**: the exact things the tool accepts.

**MCP** is an open standard for connecting tools to AI apps. You write the tool once, and many apps can use it. The three parts stay
the same.

## New words

| Word | Plain words |
|---|---|
| **Tool call** | The model's request to use a tool |
| **Schema** | The exact inputs a tool accepts |
| **MCP** | An open standard for connecting tools to AI apps |

One more, for later in this lesson: **Read-only**: it can look but not change.

## 2. The Model Asks. Your Code Acts. (5 min)

The model can't run anything. It writes a request, and that's only text. **Your code** reads it, checks it and runs it.

**Guess first:** who opens the pet list, the model or your code?

<!-- run -->
```bash
python lesson-02-give-it-tools/demo/one_call.py
```

**You should see:**

```text
1. you ask:       Is Luna ready for a home?
2. model asks:    {"tool": "find_pet", "input": {"name": "Luna"}}
3. your code ran: find_pet -> ready for a home
4. model answers: Yes, Luna is ready for a home.
```

Look at step 2. That's all the model did. Step 3 is yours, and it's where you can say no. You'll use that in Lesson 4.

Start with **read-only** tools. They can look, but not change anything. So a mistake costs nothing.

## 3. Good Errors (4 min)

Tools fail. A name is wrong, or a day is misspelled. What you send back decides what happens next.

**Guess first:** which error helps the model try again?

<!-- run -->
```bash
python lesson-02-give-it-tools/demo/good_errors.py
```

**You should see:**

```text
bad : Error 500.
good: I don't know the day 'Thrusday'. Try one of: monday, tuesday, wednesday, thursday ...
```

With the first one, the model can only guess. With the second, it can fix its own mistake. A good error says **what went wrong**, and
**what to try**.

And never let a tool crash the whole agent. Return the message, and let the loop go on.

---

## Break it, then fix it

Two tools, and two labels that say almost the same thing:

<!-- run -->
```bash
python lesson-02-give-it-tools/demo/labels.py
```

**You should see:**

```text
When do you open on Friday? -> find_pet
```

You asked about opening hours, and it picked the pet tool.

1. Open `lesson-02-give-it-tools/demo/labels.py`. Rewrite both labels:
   - `find_pet`: `"Look up one pet by name."`
   - `open_hours`: `"Look up when we open and close on one day."`
2. Save, and run it. Now it picks `open_hours`.

You didn't touch the tools or the model. You fixed the **words**.

## Lab (12 min)

**Your job:** Build two read-only tools and let the agent choose.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-give-it-tools/practice/tools.py my-work/` | `Copy-Item lesson-02-give-it-tools/practice/tools.py my-work/` |

Open `my-work/tools.py`, and fill the four gaps:

- [ ] **Gap 1:** check the name before you use it.
- [ ] **Gap 2:** finish the error, so it says what to try.
- [ ] **Gaps 3 and 4:** one clear line on each tool.

```bash
python my-work/tools.py
```

**You should see:** the right tool for each question. There's no pet named Biscuit, so you get a kind error with the names that do
work.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - Give It Tools
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker asks eight questions you haven't seen, and tries a wrong name and a misspelled day.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Fill gap 1 |
| `KeyError: 'Biscuit'` | The code looked up a pet that isn't on the list | The check in gap 1 must run before the lookup. Use `not in` |
| It picks the wrong tool | The labels sound alike | Read your two lines out loud. Could you mix them up? |
| "a kind message that lists what would work" | The error doesn't say what to try | Gap 2 sits inside an f-string. `{', '.join(shelter['hours'])}` lists the days |

## Self-check

1. Who runs the tool: the model or your code?
2. Why start with read-only tools?

<details><summary>Answers</summary>

1. Your code. The model only asks.
2. A mistake can't change anything.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Put sticky notes on three things in a drawer. Can your friend pick the right one with their eyes on the notes only?

## Your win

**Your agent can act.** Next: teach it what to remember.

Go to **[Lesson 3: Memory and Plans](../lesson-03-memory-and-plans/README.md)**.

---

📚 Part of **AI Agents for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
