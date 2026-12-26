# Lesson 5: Prove It Works

25 minutes · free and offline, on your own computer

> **Core idea:** Check the result and the road it took.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Is "please be careful" in the prompt a guardrail? *(No. Real limits live in your code and access rules.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

Two drivers reach the same house. One took the road. One drove across the neighbor's lawn. The result is the
same. You would only hire one.

**Your station:** the fifth one. You **review its work**.

```text
give it a job -> label the tools -> keep short notes -> small keys, small budget -> [REVIEW THE WEEK]
```

**Three steps today:**

1. Test the result
2. **Test the path:** tools, steps, and cost
3. Watch it live and keep an off switch

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Score the Result | 4 min |
| 2. Score the Path | 4 min |
| 3. Run It for Real | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Score the Result (4 min)

Write the finish line first. "Handles pet questions well" can't be tested. "Says that Luna is ready for a home" can.

Open `data/tasks.json`. It has 20 tasks, and each one has the answer you want:

```text
{"id": 1, "kind": "pet", "ask": "Luna", "want": "ready for a home"}
```

**Task success** is the share it gets right. Mix easy ones, hard ones, and ones where the right answer is "I can't do this. I'm
handing it to a person."

Run each task **more than once**. An agent may take a different path each time.

## New words

| Word | Plain words |
|---|---|
| **Task success** | Did it finish the job |
| **Trace** | Every step it took |
| **Fallback** | What happens when it can't finish |

One more, for later in this lesson: **Off switch**: a fast way to stop it.

## 2. Score the Path (4 min)

All three drivers arrived. Would you hire them all?

**Guess first:** all three arrived. How many would you hire?

<!-- run -->
```bash
python lesson-05-prove-it-works/demo/two_drivers.py
```

**You should see:**

```text
driver A: arrived. hire
driver B: arrived. no: drove over the lawn
driver C: arrived. no: 40 steps, and the limit is 10
```

So check the path too:

| Check | The question |
|---|---|
| **Tools** | Did it use the right ones, and nothing it shouldn't? |
| **Steps** | Did it stay inside the limit? |
| **Cost** | Is one task worth what it costs? |

A right answer after 40 steps is not a pass, if your limit is 10.

## 3. Run It for Real (4 min)

A **trace** is every step it took. When something goes wrong, read the trace before you change anything:

**Guess first:** where does this run start to go wrong?

<!-- run -->
```bash
python lesson-05-prove-it-works/demo/read_a_trace.py
```

**You should see:**

```text
1. find_pet(Luna) -> ready for a home
2. open_hours(Sunday) -> closed
3. open_hours(Sunday) -> closed  <- the same call again
4. open_hours(Sunday) -> closed  <- the same call again
total: 4 steps, $0.008
```

It made the same call three times. You'd never see that from the answer.

Then plan for the bad day:

| Have this | What it does |
|---|---|
| **An alert** | Tells a person when success drops or cost jumps |
| **A fallback** | What happens when it can't finish: hand it to a person |
| **An off switch** | Stops it now, not after a meeting |

**Guess first:** the switch goes off at step 3. How many steps get done?

<!-- run -->
```bash
python lesson-05-prove-it-works/demo/off_switch.py
```

**You should see:**

```text
step 1: working
step 2: working
step 3: the switch is off. Stopping now
```

---

## Break it, then fix it

The tool is broken. What does the agent do?

<!-- run -->
```bash
python lesson-05-prove-it-works/demo/broken_tool.py
```

**You should see:**

```text
it says: I'm sure the vet's phone is fine!
```

It made something up. That's the worst kind of failure, because it sounds fine.

1. Open `lesson-05-prove-it-works/demo/broken_tool.py`. Change `HAND_OFF = False` to `HAND_OFF = True`. Save, and run it.

**You should see:**

```text
it says: handed to a person
```

Put `False` back.

## Lab (13 min)

**Your job:** Test your agent on the task set, fix the weakest spot, and test again.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-prove-it-works/practice/score_agent.py my-work/` | `Copy-Item lesson-05-prove-it-works/practice/score_agent.py my-work/` |

Open `my-work/score_agent.py`, and fill the gaps:

- [ ] **Gap 1:** the setting that fixes the weakest spot. Leave it as `False` at first, so you can find that spot yourself.
- [ ] **Gap 2:** a pass needs the right answer **and** few enough steps.
- [ ] **Gap 3:** the share that passed, and the average cost.

```bash
python my-work/score_agent.py
```

**Now read `by_kind`.** Which kind of task scores the lowest? Fix that **one** thing in gap 1, and run it again.

**You should see:** success goes up, the cost goes down, and it meets the bar.

Did it reach 100%? No. Once in a while it still wanders off. Agents do that, and it's why you set the bar **before** you look.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - Prove It Works
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The bar is 90% success, at one cent or less for each run.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| Success is above 1 | You divided by the wrong number | Divide by `total`, which counts every run |
| Before and after are the same | Both runs use the same setting | Look at gap 1. `BEFORE` stays `False`, and `AFTER` changes |
| Everything fails | Nothing matches what you asked for | Compare the answer with `task["want"]`, and the steps with `max_steps` |

## Self-check

1. It gave the right answer after 40 steps. Is that a pass?
2. Why run each task more than once?

<details><summary>Answers</summary>

1. Not if your limit was 10.
2. An agent may take a different path each time.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Use the two drivers. Then ask: "What would you check about a helper's work, besides the result?"

## Your win

**You built an agent you can explain.** Next: Zero to AI, then the ARK Agent Platform.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **AI Agents for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
