<div align="center">

# Prompt Forge

**Tell Claude your rough idea. Get back a clear prompt that an AI agent can carry out, and prove it did.**

![Version 2.2.4](https://img.shields.io/badge/version-2.2.4-7a3b1d)
![A skill for Claude](https://img.shields.io/badge/a_skill_for-Claude-7a3b1d)
[![License: free to use, not for sale](https://img.shields.io/badge/license-free_to_use%2C_not_for_sale-2a2320)](LICENSE)

### [Download the skill (ZIP)](https://github.com/qSbinA/prompt-forge/releases/download/v2.2.4/prompt-forge-2.2.4.zip)

</div>

An **AI agent** is an assistant that does the work itself, such as Claude Code or Codex. A **prompt** is the first message you give it. A **skill** is a set of instructions that makes Claude better at one job. This one writes prompts.

## What it looks like

**You say:** "Write me a prompt for a script that renames my photos by date taken, with a preview first."

**You get** something like this:

```text
I want my photos renamed by the date they were taken, with a preview before anything is touched.
Great means I glance at the preview, trust it, and run it on my real folder without a second
thought. Write one Python 3 file, rename_photos.py, using Pillow. It renames every .jpg and .heic in
a folder to YYYY-MM-DD_HHMMSS.ext from the EXIF capture time, or the modified time where there is
none, which the preview marks as a guess. Photos from the same second get -1, -2; none is ever
overwritten. It previews by default and renames when I add --apply. To check it, make a temp folder
with five sample images, two from the same second, run it both ways and show me all five each time.
```

It starts with **what you want and what great looks like for you**, because an agent thinks most about what its prompt talks about most. Then it says how to check the result, so that "done" means shown and not claimed.

Bigger jobs get longer prompts, with a list of checks. [Four worked examples](examples/README.md), edited by hand to match this version, go from a small script to a home-maintenance app.

## Get it

**In Claude on the web or in the desktop app,** on any plan, Free included:

1. [Download the ZIP](https://github.com/qSbinA/prompt-forge/releases/download/v2.2.4/prompt-forge-2.2.4.zip). Don't unpack it.
2. In Claude, open **Settings**, then **Capabilities**, and check that **Code execution and file creation** is on. Newer versions call it **Create and edit files**.
3. Skills are added on Claude's **Plugins** page. Click **Plugins** in the sidebar, then **Add**, then **Upload plugin**, and choose the ZIP. If your sidebar still says **Customize**, go to **Customize**, **Skills**, **+**, **Create skill**, **Upload a skill**.
4. Prompt Forge now stands under **Your plugins**. Start a new chat and ask for a prompt.

The plans and the names to click are from Claude's own [help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude), read on 29 December 2026. For Claude Code and whole teams, see [Installing](docs/INSTALL.md).

## How to use it

Ask in your own words, typed or dictated:

- "A prompt for Claude Code to build a script that renames my photos by date."
- "Write me a hands-off prompt to map every supplier of CNC tooling in my city."
- "Turn this idea into a prompt: a home maintenance tracker with reminders."
- "This prompt made the agent build far too much. Fix it:" and paste the prompt.

You get the prompt in a box you can copy, where to paste it, what Claude assumed, and the extras it left out. Paste it as the first message of a **new** session.

In the Claude desktop app's **Code** tab it can also start the prompt for you, and watch it or leave it to run. It asks first.

## Good to know

- **No real project has been compared yet.** On one small practice project, prompts from the two versions before this one passed all 28 checks, which the agent wasn't shown, and so did plain requests without the skill. For small jobs you may not notice a difference.
- **This version is new, and its prompts are longer.** In blind tests, other AI judges liked its prompts a little better than the last version's, mostly because they start from your goal. Nobody ran those prompts, and a few sentences were changed afterwards.
- **It was made and tested with Claude.** The prompts are written to work in Cursor, Codex and other agents too, but no try there is recorded.
- **Very big jobs are the least proven.** One chat, or session, can lead several others that each do a part. The only planned trial with real sessions was a small job: one lead and four others. Some bigger real runs were studied too, all before this version.
- **A prompt can make an agent do a lot,** and use a lot of your plan. Read it before you start it.

Every test, with its numbers and what it doesn't show, is in [BUILD-HISTORY.md](docs/BUILD-HISTORY.md).

## What it can do

It writes prompts for software, research, design and CAD, documents, data and recurring jobs, and it repairs prompts that went wrong.

<details>
<summary><b>All features</b></summary>

| Feature | What it means for you |
|---|---|
| [Your goal first](docs/USAGE.md#what-you-set-and-what-is-left-to-the-agent) | Every prompt opens with what you want, in your words. The agent may make small improvements that serve it, and suggests bigger ones |
| [The right size](docs/USAGE.md#4-sizes) | From one paragraph to as long as a very big job needs |
| [Only what you asked](docs/USAGE.md#5-the-scope-ledger-and-left-out) | Other ideas are offered in a line each, not slipped in |
| [Checks](docs/USAGE.md#7-the-done-list) | Every prompt includes checks that the agent has to run and show |
| [Repeating until it's right](docs/USAGE.md#8-loops) | For jobs that one try can't finish, with a clear way to stop |
| [Helpers](docs/USAGE.md#9-sub-agents) | Tells the agent when to share out the work, and when not to |
| [Any agent](docs/USAGE.md#10-which-agent) | Plain wording, with extra commands for Claude Code |
| [Any kind of task](docs/USAGE.md#11-task-types-beyond-software) | Not only software |
| [Repair](docs/USAGE.md#13-fixing-a-prompt-that-misbehaved) | Give it a prompt that went wrong and get the smallest fix |
| [Prompt or result?](docs/USAGE.md#3-prompt-or-result) | If you ask for the thing itself, it asks which one you want |
| [A second look](#how-it-works) | It reads medium and large prompts again as the agent would, before you get them |
| [Several sessions](docs/USAGE.md#several-sessions-under-a-chairman) | A job with three or more big parts that can be built at the same time gets a session for each part and one that leads |
| [Run it for you](docs/USAGE.md#14-running-the-prompt) | Starts the prompt in a new session. If you choose **Watch it**, it also checks the work against the list |

</details>

<details>
<summary><b>How long the prompts are</b></summary>

| Size | For | Usual length | Checks |
|---|---|---|---|
| Micro | one thing you can check at a glance | around 100 words | 1 to 2 |
| Small | one thing with a few parts or rules | 200 to 350 | 2 to 4 |
| Medium | a real app or tool, a report from several sources | 400 to 900 | 4 to 7 |
| Large | big systems, long runs without you, very many items | 800 and up | 6 to 10 or more |

These are the skill's own guide figures, not limits. In the tests of this version the prompts came out longer: 431 and 490 words for small jobs, 1,117 and 1,323 for medium ones.

</details>

## How it works

Five steps: decide whether you want a prompt or the result, sort what you asked for from what is only nice to have, pick a size, choose the checks, then write and cut. The reasons are in [DESIGN.md](docs/DESIGN.md).

**Is your idea still fuzzy?** Start with [Idea Forge](https://github.com/qSbinA/idea-forge). It interviews you first, then hands over to Prompt Forge.

## Remove it

Open [your skills](https://claude.ai/customize/skills/yours) in Claude, click Prompt Forge, then **...** and **Delete**. In Claude Code, delete the `prompt-forge` folder from `.claude/skills` in your home folder.

## More to read

[Usage guide](docs/USAGE.md) · [Installing](docs/INSTALL.md) · [Examples](examples/README.md) · [What changed](CHANGELOG.md) · [Why it works this way](docs/DESIGN.md) · [How it was built and tested](docs/BUILD-HISTORY.md) · [Sources](docs/SOURCES.md) · [Changing it yourself](CONTRIBUTING.md) · [Version 1.0](archive/v1.0/README.md)

## License

Free to use, change, customise and share, never for sale. Keep the license text with it when you share it. The exact terms are the MIT license with the Commons Clause, in [LICENSE](LICENSE). GitHub shows it as "Other", because it isn't an open source license.
