# Prompt Forge

**Version 2.2.4** · a skill for Claude

Tell Claude your rough idea. Get back a prompt that tells an AI agent what you want, what great looks
like for you, and how to show it's done.

**You say:** "A script that renames my photos by date taken, with a preview first."

**You get:**

```text
I want my photos renamed by the date they were taken, with a preview before anything is touched.
Great means I glance at the preview, trust it, and run it on my real folder without a second
thought. Write one Python 3 file, rename_photos.py, using Pillow. It renames every .jpg and .heic in
a folder to YYYY-MM-DD_HHMMSS.ext from the EXIF capture time, or the modified time where there is
none, which the preview marks as a guess. Photos from the same second get -1, -2; none is ever
overwritten. It previews by default and renames when I add --apply. To check it, make a temp folder
with five sample images, two from the same second, run it both ways, and show me both outputs and
all five photos still there.
```

An agent thinks most about what its prompt talks about most. So every prompt starts with your goal, in
your words, and everything after it serves that goal.

You install the skill in Claude. The prompts it writes also work in Cursor, Codex and other agents.
Bigger asks get headed sections, a done-list, and loops and sub-agents where they pay off. The
[examples](examples/README.md) show four complete results with the reasoning behind each.

## Quick start

1. Install the skill. It takes about two minutes: see [docs/INSTALL.md](docs/INSTALL.md).
2. Ask for a prompt. Any of these work, typed or dictated:

   ```text
   Prompt forge: a prompt for Claude Code to build a script that renames my photos by date.
   Write me a hands-off prompt to map every supplier of CNC tooling in my city.
   Turn this idea into a prompt: a home maintenance tracker with reminders.
   This prompt made the agent build far too much. Fix it: [paste the prompt]
   ```

3. You get four things back, in this order, and sometimes a fifth:
   - one line saying what the prompt produces and how big it is;
   - the prompt, in a block you can copy;
   - short run notes: where to paste it, any command worth typing, any cost to expect;
   - the assumptions it made, and the extras it left out and can add on request;
   - where the session can start another one, a one-line offer to run the prompt for you.
4. Paste the prompt into your agent as the first message of a fresh session. Or, in the Claude
   desktop app's Code tab, take the offer: it starts the prompt in a new session and either leaves
   it to run or watches it, reporting when the app says it stopped and whenever you ask. For a big
   job that splits into parts, the offer is to run it as chairman of several sessions.

## What we know so far

- On a small practice project, prompts from 2.2.2 and 2.2.3 passed all 28 hidden checks, and so did plain
  requests without the skill.
- For one large app, blind judges scored the 2.2.3 prompts 7.9 of 10 and the 2.2.2 ones 6.0. Those prompts
  were not run.
- In a small blind check of four asks, 2.2.4's prompts scored 5.8 of 80 points above 2.2.3's on average. They
  won three asks and tied on the large one. Most of the lead is the goal, which is what this version
  is about; without it about 1 point is left, which is no difference. The prompts also got longer: 1,323
  words against 800 for the medium ask. The skill was then changed to write shorter ones, so these numbers
  are for the text before that. Nobody ran the prompts.
- A second round put that shorter text against 2.2.3 on two new asks. The small one was a tie, the medium one
  a slight edge for 2.2.4, and all four judges would send 2.2.4's prompt. Without the goal, 2.2.3 is slightly
  ahead, by 1.4 points: its prompts are still shorter (799 words against 1,117 for the medium ask), the agent
  can start sooner, and a 2.2.4 prompt missed a fact that mattered. Two sentences were added to the skill
  for the last two points, and that change is not tested.
- No real build has been compared yet, and the first large one with 2.2.4 is still ahead.
- A chairman has led one small trial with four real sessions, and no big job yet. The pyramid has not been
  run on a job that fills it.
- The notes on specific agents were checked in November 2026, and those on the Claude desktop app in
  December 2026. Those products change quickly.

[docs/BUILD-HISTORY.md](docs/BUILD-HISTORY.md) has the tests of every version and what they don't show.

## What it does

| Feature | What it means for you | Guide |
|---|---|---|
| Your goal first | Every prompt, and every helper's brief, opens with what you want in your words and what great looks like. The agent makes small improvements that serve it and suggests bigger ones. | [What you set](docs/USAGE.md#what-you-set-and-what-is-left-to-the-agent) |
| Right-sizing | Four sizes, from a 100-word paragraph to as long as a very big job needs. It picks the smallest that fits. | [Sizes](docs/USAGE.md#4-sizes) |
| Scope ledger | Only what you asked for, plus what is needed to prove it, goes into the prompt. Other ideas are offered in a line each. | [The scope ledger](docs/USAGE.md#5-the-scope-ledger-and-left-out) |
| Done-lists | Every prompt ends in checks the agent has to run and show, so "done" is not a claim. | [The done-list](docs/USAGE.md#7-the-done-list) |
| Loops | Six kinds of loop, each with a check, an exit, a cap and a place for state. Used only when one pass is not enough. | [Loops](docs/USAGE.md#8-loops) |
| Sub-agents | A test for when delegation pays off, and a six-part delegation block. Small jobs stay with one agent. | [Sub-agents](docs/USAGE.md#9-sub-agents) |
| Any kind of task | Software, research and sourcing, design and CAD, documents and skills, data, recurring jobs. | [Task types](docs/USAGE.md#11-task-types-beyond-software) |
| Any agent | Wording that works anywhere, with optional commands for Claude Code such as `/goal`. | [Which agent](docs/USAGE.md#10-which-agent) |
| Prompt repair | Give it a prompt that misbehaved and it returns the smallest fix. | [Fixing a prompt](docs/USAGE.md#13-fixing-a-prompt-that-misbehaved) |
| Prompt or result | If you ask for the thing itself, it asks once whether you want a prompt or the work done here. | [Prompt or result](docs/USAGE.md#3-prompt-or-result) |
| Self-test | It reads its own draft as the receiving agent would, and for big prompts hands that read to a fresh sub-agent. | [How it works](#how-it-works) |
| Several sessions, one chairman | A job with three or more big pieces that can be built side by side gets a session per piece. Your session leads them: it briefs, answers, judges and joins, and has the parts where a mistake is costly checked by someone who didn't build them. A job with more pieces gets team leaders in between. The prompt says why it has its shape. | [Several sessions](docs/USAGE.md#several-sessions-under-a-chairman) |
| Run it for you | In the Claude desktop app's Code tab it can start the prompt in a new session, left to run or watched. When it watches, it checks the session's work against the done-list and tells you what is shown, what is only claimed and what needs you. | [Running the prompt](docs/USAGE.md#14-running-the-prompt) |

## How it works

The skill works in five steps.

```mermaid
flowchart LR
    A(["Your ask"]) --> R["1 Route<br/>prompt or result?<br/>new or existing?<br/>which agent?"]
    R --> S["2 Scope<br/>the goal passage,<br/>Asked, Needed, Extras"]
    S --> Z["3 Size<br/>Micro, Small, Medium, Large"]
    Z --> H["4 Shape<br/>done-list, loops, sub-agents"]
    H --> W["5 Write<br/>write, cut, test, deliver"]
    W --> O(["Prompt, run notes,<br/>assumptions, left out"])
    O -. "if you take the offer" .-> N(["A new session,<br/>left to run or watched"])
    O -. "a big job in parts" .-> C(["This session as chairman,<br/>one session per part"])
```

One idea sits behind all five: **an agent thinks about what the prompt talks about.** Start with what
the user wants and how good it could be, and it makes the many small choices well. Fill the prompt with
duties and warnings, and it works on those. So the goal comes first, and nothing goes in that doesn't
serve it. The reasoning is set out in [docs/DESIGN.md](docs/DESIGN.md).

The same idea shapes the optional run. A session started by Prompt Forge gets the prompt exactly as
you saw it and nothing from the conversation, so the extras it left out stay out. When it watches,
it treats the session's report as a claim and checks it against the done-list.

## The four sizes

| Size | Fits | Usual words | Checks |
|---|---|---|---|
| Micro | one artifact you can check at a glance | around 100 | 1–2 |
| Small | one deliverable with a few parts or rules | 200–350 | 2–4 |
| Medium | a real app, tool or service; a multi-source report; a multi-part design | 400–900 | 4–7 |
| Large | multi-service systems, migrations, long unattended runs, sweeps over many items | 800 and up | 6–10 or more |

The numbers say what such a job usually needs. The job itself decides, and data you supply comes on top.

## Who this repository is for

| You are | Start here |
|---|---|
| Using the skill | [Install it](docs/INSTALL.md), then read the [usage guide](docs/USAGE.md) and the [examples](examples/README.md) |
| Someone who wants to change it | [CONTRIBUTING.md](CONTRIBUTING.md), then [docs/MAINTAINING.md](docs/MAINTAINING.md) |
| A future Claude session working on it | [CLAUDE.md](CLAUDE.md), then [docs/DESIGN.md](docs/DESIGN.md) and [docs/MAINTAINING.md](docs/MAINTAINING.md) |
| Curious why it works this way | [docs/DESIGN.md](docs/DESIGN.md) and [docs/BUILD-HISTORY.md](docs/BUILD-HISTORY.md) |

## Repository map

| Path | What is in it |
|---|---|
| [`skill/prompt-forge/SKILL.md`](skill/prompt-forge/SKILL.md) | The skill |
| [`skill/prompt-forge/references/chairman.md`](skill/prompt-forge/references/chairman.md) | How a chairman leads several sessions. Read only for those jobs. |
| [`docs/INSTALL.md`](docs/INSTALL.md) | Installing and updating in the Claude apps and in Claude Code |
| [`docs/USAGE.md`](docs/USAGE.md) | Every feature and how to use it |
| [`docs/DESIGN.md`](docs/DESIGN.md) | Why each rule exists, the alternatives that were rejected, the known limits |
| [`docs/BUILD-HISTORY.md`](docs/BUILD-HISTORY.md) | How versions 1.1, 2.1, 2.2, 2.2.2, 2.2.3 and 2.2.4 were built, step by step, and what was and was not tested |
| [`docs/MAINTAINING.md`](docs/MAINTAINING.md) | How to change the skill, test it and release a version |
| [`docs/SOURCES.md`](docs/SOURCES.md) | The documentation the design relies on, with the date each page was checked |
| [`examples/`](examples/README.md) | Four asks with the full prompts and the reasoning |
| [`tests/`](tests) | Checks for the skill file, the examples and the links |
| [`tools/`](tools) | The scripts that build the installable zip and the release notes |
| [`.github/`](.github) | Workflows that run the checks and publish releases, and the issue and pull request templates |
| [`archive/v1.0/`](archive/v1.0/README.md) | The original version, kept for comparison |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed in each version |
| [`CLAUDE.md`](CLAUDE.md) | Short working notes for Claude sessions in this repository |

## Versions

| Version | Date | Summary |
|---|---|---|
| 2.2.4 | 28 December 2026 | The goal comes first: every session and helper starts from what you want and what great looks like, checking fits what a mistake would cost, and the work chooses the team. In 2.2.3, sessions had too often gone looking for limits instead |
| 2.2.3 | 28 December 2026 | The same plan each time, limits checked before each step, an owner for shared pieces, and teams as a third level for very large jobs |
| 2.2.2 | 27 December 2026 | Less waiting, limits that hold for every helper, and nothing open lost before the report: rules from six real runs |
| 2.2 | 26 December 2026 | A third way to run a prompt: several sessions, one per part, with your session as chairman, and an independent review of every part |
| 2.1 | 10 December 2026 | Runs the prompt for you in the Claude desktop app's Code tab: a new session, left to run or watched against the done-list |
| 1.1 | 21 November 2026 | Right-sizing, the scope ledger, loops, sub-agents, all task types, prompt repair, one self-contained file |
| 1.0 | 2026 | The original: software build prompts with a fixed, heavy structure. Archived in [`archive/v1.0/`](archive/v1.0/README.md). |

The full list of changes is in [CHANGELOG.md](CHANGELOG.md).

## License

Free to use, change and share, never for sale. The terms are the MIT License with the Commons Clause, in
[LICENSE](LICENSE). GitHub shows this as "Other", because it is not an open source license.
