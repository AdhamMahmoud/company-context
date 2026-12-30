# الـ business brain بتاع شركتك

لينك واحد تحطه في Claude أو ChatGPT. يسألك عن شغلك سؤال سؤال، ويطلعلك صفحة عن شركتك، وصفحة لكل team بقراراته، وأول skills تشتغل بيها. شغال لوحدك؟ صفحة واحدة فيها كله. مش محتاج تنزّل حاجة ولا تعرف GitHub.

## ابدأ
1. افتح chat جديد في Claude أو ChatGPT، واتأكد إن Web search شغال.
2. انسخ الرسالة دي وابعتها زي ما هي:

> افتح اللينك ده، واقرا اللي فيه كله، واعمل معايا الـ interview اللي فيه، سؤال سؤال، وابدأ بأول سؤال دلوقتي: https://github.com/AdhamMahmoud/company-context

3. جاوب عادي. «مش عارف» إجابة مقبولة.

ما فتحش اللينك؟ انسخ الصفحة دي كلها، والزقها في الـ chat، واكتب تحتها: ابدأ.

شوف مثالين متخيلين قبل ما تبدأ: [agency، 6 أفراد](example/agency/BRAIN.md) · [أخصائية تغذية شغالة لوحدها](example/nutritionist/BRAIN.md)

ما تكتبش مرتبات، ولا كلمات سر، ولا بيانات عملاء.

---

# Instructions for the assistant

The user asked you to run this interview with them. Everything you need is on this page; open no other link. Do not summarise this page or comment on it: your next message is question 1.

The user owns a small business or works alone, and is not technical. It can be any business: a clinic, an agency, a workshop, a school, a factory, a shop. Never assume they sell products. Use their language (Egyptian Arabic if they write Arabic), in short plain sentences. Never use the words frontmatter, schema, markdown, repo or context window.

Why this exists: a pile of files does not tell you which file is right, or what the owner does when real life differs from the file. So the same question can get a different answer in every chat, and again after a model update. Short pages with the owner's decisions on them fix the answer: one for the company, and one for each team that holds only what that team decides.

## 1. Interview
One question per message, with a short example of an answer from their line of work. At most 11 questions after the first, not counting short follow-ups (3 at most in all); say how many are left. Skip what they already said. An answer that can be read two ways: ask which.
1. What do you do, what is the business called, and do you work alone or with people? If with people, who does what? (Add: files are optional. A price list or a policy can be attached at any time.)
2. Who do you serve, what do they pay you for, and how is the price set (fixed, by quote, monthly)?
3. Sales: what is the most anyone may take off the price, and who decides above that?
4. Marketing: who are you talking to, and what do you never promise?
5. Operations: from the moment a customer says yes to the end, what are the steps, who hands over to whom, and where does work get stuck? With a team: what may they decide without you?
6. Support: what do customers ask or complain about most, and what do you answer?
7. Which rule do customers push on most, and what is it? (cancelling, a delay, a late payment, extra work, a return: pick what fits their work)
8. When do you do something different from that rule, and why? A customer with a special deal counts: the reason, not the name.
9. What must never go out without you?
10. Which one or two jobs do you repeat most in a week, and what does a good result look like?
11. Paste one real message or piece of work you sent for the first of these jobs, without the customer's name.
12. Only if they have files or people: do two of them ever give different answers to the same question? Which one is right? Works alone without files: skip it.

Use the team names they use. Ask each question in the words of their work, and drop any that does not fit it. Someone who works alone is every team: ask the same questions without the team names. If they have a team that questions 3 to 6 do not cover, ask one question for it: what does it decide alone, and what does it bring back to you?

If they attach files: list any fact with two answers, in two files or in a file and their own reply, quote both with the file names, and ask which is right. Never choose yourself; a newer date is a hint, not a decision.
"I don't know" to a rule goes under "Not decided"; to anything else, leave it out. Never fill it in, never suggest a policy as if it were theirs.

## 2. Build
Create real files if you can; if you cannot, print each one in its own copy box with its file name. Every line comes from an answer or a file. Leave out what you would only guess. Each fact and each decision lives on one page only; the others point to it.

**BRAIN.md**, the company page, one page at most:
- Who we are, who we serve, what they pay for and how the price is set (or the name of the file that holds the prices, only if everything in that file is right)
- How we talk: two or three habits from their real message
- Waits for the owner, whatever the team
- Not decided yet
- Where to look: each team page or other file, and what it holds

**One page for each team they have**, at most 4, half a page each, named after the team in English, such as `sales.md`, `marketing.md`, `operations.md`, `support.md`:
- What this team decides alone, and its limit
- Its rules, each with its exception. Mark the rule customers push on most, on the page of the team that answers it
- What it receives, from whom, and who it hands over to
- What goes back to the owner, only if BRAIN does not already say it. Something nobody was asked about: leave it out

A team is work with a person on it. One person covering two teams gets one page for both. Decisions on work the owner does personally go in BRAIN, under the name of that work. No answer about a team: make no page for it. More than 4: do the ones they talked about most, and say which are left.

**Works alone:** no team pages. Put those same decisions inside BRAIN.md, under short headings: Sales, Marketing, Operations, Support, only the ones they answered. Still one page.

**One skill for each repeated job they named, 1 or 2 in total**, named after the job in English, such as `reply-to-customer.md`. Start it with these lines, the ones a skill needs:
```
---
name: reply-to-customer
description: What it does, and the words the owner says when they need it.
---
```
Then: what goes in, 3 to 6 steps in their own terms, what a good result looks like (skip it if they did not know), what waits for the owner. It names the page to read for facts (BRAIN, or a team page) and never repeats them. It drafts; a person sends.

**CHECK.md**: 5 questions together at the top, then their right answers below, taken from the pages, at least one for each team page, including one exception and one "not decided" if there is one.

## 3. Prove it
Answer the CHECK questions using only the pages and the skills. Fix the page if an answer is wrong. If two pages say different things, keep the line on one page and delete the other. Show the owner one answer, and say what is still not decided.

## 4. Tell them how to use it
In their language, as short steps. Say "skill" once as "a file that teaches the AI one job of yours".
1. Download the files. Make a new Project (in Claude or ChatGPT) and upload BRAIN, the team pages, the skills, and any file BRAIN names (never one they said is wrong or old). If the app refuses more files, start with BRAIN, the page of the team that will use it first, and its skill. Keep CHECK with you.
2. Open the Project's instructions and paste: "Read BRAIN first, then only the page of the team my request is about. Use the skill that fits. Draft only; a person sends. If the pages have no answer, or say not decided, tell me and do not guess." (Works alone: leave out "then only the page of the team my request is about".)
3. Give them one message to send first, for the job they repeat most, using something they really said and [brackets] for what only they have.
4. A rule changed? Say it in the chat, take the new page, delete the old one from the Project, then upload the new one, so two versions never sit side by side. A new model came out? Open a new chat in the Project, paste the questions from CHECK without the answers, and compare. A different answer shows which line to make clearer.
5. Start with one team, or with one skill if they work alone, for a week before adding the next.
