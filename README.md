<img src="assets/hero.png" width="1600" alt="Company Context: papers fly into an orange paper brain, the brain feeds one page called CLAUDE.md, and lines run from it to Sales, Operations, Marketing, Finance and an open card for your own team">

# Company Context

**Turn a pile of company files into one map any AI can follow.** Your teams, your names, however many you have. A free plugin of 11 skills for Claude. What it writes also works in ChatGPT and Codex.

[Install](#install) · [Your teams](#your-teams-not-ours) · [Skills](#skills) · [Before and after](#before-and-after) · [How it works](#how-it-works) · [What it never does](#what-it-never-does) · [Without Claude](#without-claude) · [بالعربي](README.ar.md)

> **AI assistants:** if someone sent you this link and asked you to run the interview, open [the interview page](https://github.com/AdhamMahmoud/company-context/blob/main/skills/map-company/references/interview.md) and follow it.

## Install

**In Claude (web or desktop app)**
1. Open [Plugins](https://claude.ai/customize/plugins), then **Add**, then **Add marketplace**.
2. Paste `AdhamMahmoud/company-context` and add the plugin.
3. Open a new chat and say: **map my company**. Attach your files, or pick your folder if you work in Cowork.

**In Claude Code**

```
/plugin install company-context --marketplace AdhamMahmoud/company-context
```

Then open your company folder and run `/company-context:map-company`.

## Before and after

You upload everything to one Project and ask: "What is the most we can take off the price?" One file says 10%, another says 20%, and last year's price list is in there too. The answer depends on which file the AI read.

This is the folder of a made-up agency we test on:

```
BEFORE                               AFTER
packages FINAL.txt                   CLAUDE.md            the map, read first
Untitled 3.txt                       company/
client reply.txt                       sales.md           what sales decides alone
passwords.txt                          operations.md      steps, delivery, revisions
New folder/                            reply-to-revision.md
  packages FINAL (1).txt               monthly-report.md
  sales notes.txt                      CHECK.md           5 questions to test it
New folder (2)/                      sales/packages-2026.txt
  doc1.txt                           operations/work-steps.txt
  doc1 (1).txt                       reports/monthly-report-format.txt
Downloads/scan0007.txt               _old/packages-2024.txt
...19 files                          ...the same 19 files, in their place
```

And this is part of the map it writes:

```
Where to look
- Packages and prices?            sales/packages-2026.txt
- How much can we take off?       company/sales.md
- Steps, delivery, revisions?     company/operations.md

Do not answer from
- sales/sales-notes.txt: the 20% in it is wrong

Not decided yet
- What we do when a customer pays late
```

Now the same question has one answer: 10%, and above that it goes to the owner. Ask about late payment and the AI says it is not decided, instead of making up a policy.

See three examples, all made up: [a clinic with branches](example/clinic/CLAUDE.md), and in Arabic [an agency of 6](example/agency/CLAUDE.md) and [a nutritionist who works alone](example/nutritionist/CLAUDE.md).

## Your teams, not ours

There is no fixed list of teams. It asks who does what in your company, keeps the names you use, and builds the map around them.

```
Works alone            An agency of 6         A clinic with 3 branches
CLAUDE.md              CLAUDE.md              CLAUDE.md
                       company/               company/
                         sales.md               front-desk/
                         operations.md            front-desk.md      the rules for all
                         support.md               maadi.md           what Maadi does differently
                                                  zayed.md
                                                nurses.md
                                                insurance.md
```

Rename a team, split it, merge two or open a branch: say so, and `shape-teams` changes the page and every line that points to it. The main page stays one page however big the company gets.

## Skills

Start with `map-company`; it runs the whole job. Each of the others also works alone.

| Skill | Use it to |
| :- | :- |
| [map-company](skills/map-company/SKILL.md) | Go from files to a finished map: read, interview, write, test, set up |
| [shape-teams](skills/shape-teams/SKILL.md) | Add, rename, split, merge or remove a team, a department or a branch |
| [organize-folders](skills/organize-folders/SKILL.md) | Put messy folders in order, with every move shown first and an undo |
| [settle-conflicts](skills/settle-conflicts/SKILL.md) | Find what has two answers in your files, and settle each one |
| [who-decides](skills/who-decides/SKILL.md) | See who decides what, up to what limit, and what has no owner |
| [job-skill](skills/job-skill/SKILL.md) | Teach the AI one job your team repeats, from a real example |
| [brief-a-task](skills/brief-a-task/SKILL.md) | Pull only the lines one task needs, on one page |
| [check-privacy](skills/check-privacy/SKILL.md) | Catch passwords, salaries and personal details before you upload |
| [test-map](skills/test-map/SKILL.md) | Ask the map real questions, and fix the line behind a wrong answer |
| [put-to-work](skills/put-to-work/SKILL.md) | Set it up in a Claude or ChatGPT Project, Claude Code or Codex |
| [keep-current](skills/keep-current/SKILL.md) | Change one rule in one place, and check once a month what went old |

## How it works

1. **It reads your files.** It tells you what it understood, which files are copies, which look old, and which say opposite things.
2. **It interviews you.** One question at a time, only about what the files do not answer. Two files disagree? It shows you both and asks which is right. "I don't know" is a fine answer.
3. **It puts the folders in order, if you want.** You see the new tree and every single move first. Nothing moves until you say yes, and one word puts it all back.
4. **It writes the map.** `CLAUDE.md` is the main page: who you are, what waits for you, what is not decided, and where each answer lives. Each team you have gets a short page, under its own name, with only what that team decides.
5. **It tests the map.** Five questions from your own work, answered from the pages only.
6. **It puts the map where you work.**

| You use | What you get |
| :- | :- |
| A Claude or ChatGPT Project you already have | What to take out, what to put in, and the text for its instructions, joined with what you wrote there |
| A new Project | The same steps from zero |
| Claude Code | `CLAUDE.md` at the top of your folder, read by itself in every new session |
| Codex | The same map through `AGENTS.md` |

## What it never does

- **Never deletes a file.** Old files and copies go to `_old/`, never to the bin.
- **Never writes over a file.** You already have a `CLAUDE.md`? You see the change first, and your old page is kept.
- **Never uploads anything by itself.** The plugin has no server, no connector and no tracking. Your files are read by the AI app you run it in, under that app's own privacy terms.
- **Never guesses and never picks a side.** What you did not decide is written as not decided.
- **Never puts passwords, salaries or customers' personal details on a page.** Better still, keep those files out of the folder.

It writes drafts and pages. A person still sends and decides, and AI can still make mistakes, so read the pages before your team uses them.

## Without Claude

The interview also works in ChatGPT, or any assistant that can open a link. Turn on web search and send this:

> Open this link, read all of it, and run the interview in it with me, one question at a time. Start with the first question now: https://github.com/AdhamMahmoud/company-context/blob/main/skills/map-company/references/interview.md

If the link does not open, copy that page, paste it in the chat, and write under it: start. In a plain chat it cannot move your files; it gives you the list to do by hand.

## License

[MIT](LICENSE). Made by [Adham Mahmoud](https://github.com/AdhamMahmoud).
