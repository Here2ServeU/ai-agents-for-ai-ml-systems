# Small projects (optional)

Each one takes 20 to 40 minutes. Save your files in `my-work/`.

## 1. A third tool (after Lesson 1.2)

- [ ] Add `pets_of_kind(kind)` to your tools. It lists the pets of one kind.
- [ ] Write its label so the model won't mix it up with `find_pet`.

**Check:** `make my-check LESSON=1.2` still says 3 / 3.

## 2. Notes with a date (after Lesson 2.1)

- [ ] Save today's date with each note.
- [ ] Skip notes older than 30 days.

**Check:** change a date by hand to last year. The agent looks it up again.

## 3. An off switch (after Lesson 3.1)

- [ ] Before each step, let your safe agent look for a file named `my-work/STOP`.
- [ ] If the file is there, it stops and writes that in the log.

**Check:** make the file, and run it. How many steps did it take?
