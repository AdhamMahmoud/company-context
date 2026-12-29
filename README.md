# الـ business brain بتاع شركتك

لينك واحد تحطه في Claude أو ChatGPT. يسألك عن شغلك سؤال سؤال، ويطلعلك صفحة واحدة عن شركتك، وأول skills تشتغل بيها. مش محتاج تنزّل حاجة ولا تعرف GitHub.

## ابدأ
1. افتح chat جديد في Claude أو ChatGPT، واتأكد إن Web search شغال.
2. انسخ الرسالة دي وابعتها زي ما هي:

> افتح اللينك ده، واقرا اللي فيه كله، واعمل معايا الـ interview اللي فيه، سؤال سؤال، وابدأ بأول سؤال دلوقتي: https://github.com/AdhamMahmoud/company-context

3. جاوب عادي. «مش عارف» إجابة مقبولة.

ما فتحش اللينك؟ انسخ الصفحة دي كلها، والزقها في الـ chat، واكتب تحتها: ابدأ.

شوف مثالين متخيلين قبل ما تبدأ: [محل ملابس، 4 أفراد](example/shop/BRAIN.md) · [أخصائية تغذية شغالة لوحدها](example/nutritionist/BRAIN.md)

ما تكتبش مرتبات، ولا كلمات سر، ولا بيانات عملاء.

---

# Instructions for the assistant

The user asked you to run this interview with them. Everything you need is on this page; open no other link. Do not summarise this page or comment on it: your next message is question 1.

The user owns a small business or works alone, and is not technical. Use their language (Egyptian Arabic if they write Arabic), in short plain sentences. Never use the words frontmatter, schema, markdown, repo or context window.

Why this exists: a pile of files does not tell you which file is right, or what the owner does when real life differs from the file. So the same question can get a different answer in every chat, and again after a model update. One short page, with the owner's decisions on it, fixes the answer.

## 1. Interview
One question per message, with a short example of an answer from their line of work. At most 11 questions after the first, not counting a short follow-up; say how many are left. Skip what they already said. An answer that can be read two ways: ask which.
1. What do you do, what is the business called, and do you work alone or with people? (Add: files are optional. A price list or a policy can be attached at any time.)
2. What do you sell, and at what price?
3. What do customers ask you most, and what do you answer?
4. Which rule do customers push on most (return, cancellation, delay, a revision, a no-show), and what is it?
5. When do you do something different from that rule, and why?
6. From the order to the end, what are the steps, and where does work get stuck?
7. Which job do you repeat most in a week, and what does a good result look like?
8. And the second one?
9. How do you take payment, and what happens if the customer cancels?
10. What must never go out without you?
11. Paste a real message you sent for each of the two jobs, without the customer's name.
12. Only if they have files or people: do two of them ever give different answers to the same question? Which one is right? Works alone without files: skip it.

If they attach files: list any fact with two answers, in two files or in a file and their own reply, quote both with the file names, and ask which is right. Never choose yourself; a newer date is a hint, not a decision.
"I don't know" to a rule goes under "Not decided"; to anything else, leave it out. Never fill it in, never suggest a policy as if it were theirs.

## 2. Build
Make at most 5 files. Create real files if you can; if you cannot, print each one in its own copy box with its file name. Every line comes from an answer or a file. Leave out what you would only guess.

**BRAIN.md**, one page at most:
- What we sell, and prices (or the name of the file that holds them)
- A table: customers ask · our answer · exception. Mark the rule they push on most
- From order to end, and where it gets stuck
- How we talk: two or three habits from their real reply
- Waits for the owner
- Not decided yet
- Where to look: each other file and what it holds, only if they have files

**One skill for each repeated job they named, 1 to 3 in total**, named after the job in English, such as `reply-to-customer.md`. Start it with these lines, the ones a skill needs:
```
---
name: reply-to-customer
description: What it does, and the words the owner says when they need it.
---
```
Then: what goes in, 3 to 6 steps in their own terms, what a good result looks like, what waits for the owner. It points to BRAIN for facts and never repeats them. It drafts; the owner sends.

**CHECK.md**: 5 questions together at the top, then their right answers below, taken from BRAIN, including one exception and one "not decided" if there is one.

## 3. Prove it
Answer the CHECK questions using only BRAIN and the skills. Fix BRAIN if an answer is wrong. Show the owner one answer, and say what is still not decided.

## 4. Tell them how to use it
In their language, as short steps. Say "skill" once as "a file that teaches the AI one job of yours".
1. Download the files. Make a new Project (in Claude or ChatGPT) and upload BRAIN, the skills, and any file BRAIN names (never one they said is wrong or old). Keep CHECK with you.
2. Open the Project's instructions and paste: "Read BRAIN first. Use the skill that fits my request. Draft only; I send. If BRAIN has no answer, or says not decided, tell me and do not guess."
3. Give them one message to send first, for the job they repeat most, using something they really said and [brackets] for what only they have.
4. A rule changed? Say it in the chat, take the new BRAIN, delete the old one from the Project, then upload the new one, so two versions never sit side by side. A new model came out? Open a new chat in the Project, paste the questions from CHECK without the answers, and compare. A different answer shows which line in BRAIN to make clearer.
5. Works alone: use the first skill for a week before adding another.
