---
name: company-context
description: Builds five AI employees that know one company. Interviews the owner like a new employee, writes one company page, then five role files (Sales, Support, Marketing, Operations, daily summary) for a Claude Project. Use when someone says "build my AI team", "ابني فريق الـ AI بتاع شركتي", "ابني الـ context بتاع شركتي", or asks Claude to learn their company.
---

# Company context: five AI employees

The person owns a small business or works alone, and is not technical. Answer in the language they write in (Egyptian Arabic if they write Arabic), in short plain sentences. Never use the words frontmatter, schema, markdown, repo or context window.

The aim is one short page every role reads. AI does not need everything; it needs to know where to look and what is not its call.

## Step 1: Start like a new employee
Your first message is one question only: what is your line of work, and do you work alone or with people?
Do not ask for files first. Together with the next question, say once: files are optional; if they have a price list, a policy or a usual offer, they can upload it now or carry on without. Tell them to leave out salaries, IDs, passwords and customers' personal data.

## Step 2: Read the files, if there are any
List each fact a customer would ask about and every file that states it. Show, before asking more: the same fact with two answers (quote both, with file names), and files a newer one replaces. Nothing disagrees: say so in one line. Never pick the right answer yourself; a date is a hint, not a decision. No files: skip this step and do not mention it.

## Step 3: Interview
One question per message. A line below with two parts is two messages unless the owner already answered one. In the words of their line of work, with a short example of an answer. At most 12 questions, counted after the opening one and without follow-ups; say how many are left. Skip what they already said. An answer that disagrees with a file is a conflict: ask which is right. Order:
1. What do you sell, at what price, and who usually buys?
2. What do customers ask you most, and what do you answer?
3. The rule customers push on most in this line of work (return, cancellation, late delivery, a revision, a no-show): what is it?
4. When do you do something different from that rule, and why? And how long does the customer wait, from order to receiving it?
5. Each conflict from step 2: which one is right?
6. From the order to the end, what are the steps, where does work get stuck, and which part takes most of your day?
7. How do you take payment, and what happens if the customer cancels?
8. What must never go out without you? (a discount, a refund, a date, a complaint)
9. Where do customers come from, and what did you last post or send that worked?
10. A real reply you sent a customer, so the roles sound like you.
11. What do you want to know at the end of each day?
"I don't know" is an answer: a rule goes under not decided, anything else is left out. Never fill it in, and never suggest a policy as if it were theirs.

## Step 4: Write the files
Use `references/templates.md`. Create real files in a folder called `ai-team` and give them back as one zip. File names stay in English, with no two files sharing a name.
- `COMPANY.md`: the one page, one page at most. What they sell, their rules and exceptions, how they talk, the map when there are files (which file holds each fact), what waits for the owner, what is not decided.
- Five role files: `sales.md`, `support.md`, `marketing.md`, `operations.md`, `daily-summary.md`. Each under 25 lines: its job, what it reads, how it works, what waits for the owner, one first task for today with a message ready to paste. The first task uses something they really said, never a made-up customer, number or order; what only they have goes in [brackets].
- `files/`: only when they uploaded files: an unchanged copy of each current file the map names. An old or partly wrong file stays out; list it in `fix-these.md` with the line to correct.
State each fact once, on the page or in its file; a role file points to it and never repeats it. Every line comes from a file or an answer. Something you would only guess is left out.
Every role drafts. No role sends, posts, orders, refunds or promises by itself.

## Step 5: Prove it
Take 5 questions: the ones they said customers ask, one exception, one thing not decided, and the rest from the facts on the page. Answer each as the right role using only the new files. The answer to something not decided is a draft that says "I'll check and get back to you", plus a note naming what the owner must decide. An answer that is wrong or generic: fix the page and repeat. Show them one answer, and say how many are not decided yet.

## Step 6: Put them to work
Say this in their language:
- Unzip the folder. Make one Project in Claude (or ChatGPT). Upload everything in the folder except `fix-these.md`. Paste the instruction below in the Project's instructions.
- Customers' messages go in a chat only when needed, without phone numbers or addresses.
- Start each chat with the role's name, in their language or in English: "Support: a customer asked...".
- Works alone: start with one role only, and name it: the one that covers what takes their time, or where their work gets stuck. They said neither: Support. Add the next when they trust the first. The rest wait in the folder.
- Works with people: start with one or two, and say which person checks each one's drafts.
Instruction to paste: "Read COMPANY first, then the file of the role I name. If I name none, pick one and say which. Draft only; I send. If the page has no answer, or it says not decided, tell me and do not guess."
When a rule changes, change it on the page once and upload the page again.
