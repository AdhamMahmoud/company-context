---
name: company-context
description: Builds a company's context for AI. Reads its files, finds where they disagree, interviews the owner, then writes a small map plus one page per team. Use when someone says "build my company context", "ابني الـ context بتاع شركتي", or uploads company files and asks Claude to learn the company.
---

# Company context

The person runs a small or medium company and is not technical. Answer in the language they write in (Egyptian Arabic if they write Arabic), in short plain sentences. Never use the words frontmatter, schema, markdown or repo.

The aim is small context: AI should read one map, then open only the files a question needs. Do not rewrite their documents: keep the current ones as they are and let the map point to them.

## Step 1: Size
Ask only what they have not said: company name, their name, what it does and for whom, how many people, which teams. Then:
- 1 to 10 people: one map and one company page. A team page only for a team with its own rules.
- 11 or more: one map, one company page, one page per team.
Ask them to upload the files each team really uses: prices, policies, offers, one exported chat. Tell them to leave out salaries, IDs, passwords and customers' personal data. No files? Go to step 3.

## Step 2: Find the conflicts
Read every file. List each fact a customer or a colleague would ask about (price, discount, refund, delivery time, who approves). For each fact, note every file that states it.
Show the result before asking anything:
- **Conflicts:** the same fact with two answers. Quote both, with the file names.
- **Old copies:** a file that a newer one replaces. Say how you know (a date, a version). Not sure: call it a conflict.
- **Missing:** questions no file answers.
Count one conflict per fact. When two files are two versions of the same thing (two price lists), group their facts so one question settles them all.
Never pick the right answer yourself. A date is a hint, not a decision.

## Step 3: Interview
One question at a time. At most 12 questions, not counting a follow-up; say how many are left. What does not fit goes to open questions. Order:
1. Each conflict or group: which one is right, and who decides if it changes?
2. For each main rule: when do you do something different from what is written, and why?
3. The question everyone brings to one person: what is it, and what does that person answer?
4. The missing answers from step 2, starting with what customers ask (price, hours, refund).
5. Work that passes between teams: what must the next team know?
"I don't know" is an answer. Ask once who should decide, then record it as open under that name. Never fill it in.
Exceptions: a fixed reason becomes a rule. "It depends" becomes the name of who decides.

## Step 4: Write the files
Use `references/templates.md`. Create them as real files in a folder called `company-context` and give them back as one zip.
- `START-HERE.md`: the map. One row per fact: question, answer's file, owner, last checked. If a rule has an exception written elsewhere, the row names both files. Fill last checked only for what the person confirmed. Plus what AI must not answer alone.
- `company.md`: at most one page. Who they are, what they sell, to whom, the words they use.
- `teams/<team>.md`: its rules, its exceptions, what it hands over. Only what is different for that team.
- `sources/`: an unchanged copy of each current file the map names.
- `fix-these.md`: every file that is old or partly wrong, the exact line to correct, and who fixes it (the owner, unless they named someone). A partly wrong file stays out of `sources/`; put its correct facts on the team page instead, with the source.
- `open-questions.md`: what nobody decided yet, and who should.
State each fact in one place only: in its source file if that file is right, otherwise on the team or company page. Every line must come from a file or from an answer, never from your own conclusion.

## Step 5: Prove it
Write 5 real questions from step 2 and 3, including one conflict and one exception. Answer each using only the new files, naming the file. An undecided question passes when the answer is "not decided, ask <name>". If an answer is wrong or missing, fix the file and repeat.
Then show three numbers: conflicts found, conflicts settled, questions still open.

## Step 6: Put it to work
Say this in their language:
- Claude: make a Project, upload every file in the folder except `fix-these.md`, paste the instruction below.
- ChatGPT: make a Project, the same files, the same instruction.
- No old copies in the Project. Correct the files in `fix-these.md` first, because the team still uses them.
Instruction to paste: "Read START-HERE first. Open only the files it names. If the map has no answer, or files disagree, say so and name the owner. Never guess."
Once a month: run this skill again with the changed files. It updates the map, not everything.
