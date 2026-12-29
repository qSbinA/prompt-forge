# Installing Prompt Forge

Prompt Forge is a single folder, `prompt-forge/`, holding `SKILL.md` and `references/chairman.md`.
Installing it means putting that folder where Claude looks for skills.

The menu names below were checked against Anthropic's help pages on 29 December 2026. If a label has
moved since then, the linked pages are the authority:
[Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude),
[How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
and, for Claude Code, [Extend Claude with skills](https://code.claude.com/docs/en/skills.md).

## 1. Get the zip

Use either route.

- **Download it.** Take `prompt-forge-2.2.4.zip` from the
  v2.2.4 release on the repository's
  [Releases page](https://github.com/qSbinA/prompt-forge/releases).
- **Build it.** From a copy of this repository:

  ```text
  python3 tools/package_skill.py
  ```

  The file appears at `dist/prompt-forge-2.2.4.zip`. On Windows, type `python` for `python3`. The
  script refuses to build a zip that the Claude apps would reject.

The zip holds the `prompt-forge` folder at its top level. That layout matters: the upload expects
the skill folder itself, not a folder that contains it. The downloaded zip is already right.

## 2. Install in the Claude apps

This covers Claude on the web and in the desktop app, on every plan, Free included. The skill is added
to your account, so one upload is enough.

1. Open **Settings**, then **Capabilities**, and check that **Code execution and file creation** is on.
   Newer versions call it **Create and edit files**. On Team and Enterprise plans an owner controls
   that setting.
2. Click **Plugins** in the sidebar, then **Add**, then **Upload plugin**. If your sidebar still says
   **Customize**, go to **Customize**, **Skills**, **+**, **Create skill**, **Upload a skill**.
3. Choose the zip.
4. Check that Prompt Forge appears under **Your plugins**, or in your skills list, and is switched on.

### For a whole organisation

An owner can upload the zip once in the organisation's skill settings, and it then appears for
everyone. The steps are in
[Provision and manage skills for your organization](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization).

## 3. Install in Claude Code

If you sign in to Claude Code with the same Claude account, skills from your account are synced to
it, so the upload in step 2 may be all you need. To install it directly instead, copy the folder.

**For yourself, in every project**

macOS and Linux:

```bash
git clone https://github.com/qSbinA/prompt-forge
mkdir -p ~/.claude/skills
cp -r prompt-forge/skill/prompt-forge ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/qSbinA/prompt-forge
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force prompt-forge\skill\prompt-forge "$HOME\.claude\skills\"
```

**For one project, shared with everyone who clones it**

Copy `skill/prompt-forge` to `.claude/skills/prompt-forge` inside that project and commit it.

In Claude Code you can describe what you want and let the skill load by itself, or call it by
name:

```text
/prompt-forge a prompt to build a CLI that organises my downloads folder
```

## 4. Check that it works

Ask this:

```text
Prompt forge: a prompt for a script that renames my photos by the date taken.
```

A working install answers with one line of summary, a single paragraph of 100 to 150 words in a
copyable block that opens with what you want and what great looks like, and a few short notes. In the Claude desktop app's Code tab it may add one line
offering to run the prompt in a new session. If you get a long multi-section specification for that
ask, version 1.0 is still installed.

To see which version answered, ask "Which version of Prompt Forge is this?" The skill states its
version near the top.

## Updating

- **With a zip:** upload the new version's zip, or replace the folder in `~/.claude/skills/`.
- **In a chat:** ask Claude to update Prompt Forge. It shows a review card and you save the change
  from there. The card can replace `SKILL.md` only, so `references/chairman.md` does not arrive that
  way. Everything else then works, and for a job that needs several sessions the skill says the file
  is missing and writes the prompt for one session. Use the zip to get both files.

### Coming from version 2.2, 2.2.2 or 2.2.3

Version 2.2.4 changes both files, `SKILL.md` and `references/chairman.md`. Upload the zip or replace
the folder, so that they match.

### Coming from version 1.1 or 2.1

Since version 2.2 there is a second file, `references/chairman.md`, beside `SKILL.md`. Upload the
zip or replace the folder. Nothing has to be removed.

### Coming from version 1.0

Version 1.0 shipped two extra files in a `references/` folder. Later versions do not use them, and
the skill says they are left from version 1.0. If you update through the review card they stay where they are,
unused. For a clean copy, remove the 1.0 skill from your skills list and upload the current zip.

## Troubleshooting

| Problem | Likely cause | What to do |
|---|---|---|
| The skill never triggers | It is switched off, or the ask did not mention a prompt | Switch it on in your skills list, or say "prompt forge" by name |
| The upload is rejected | The zip has the wrong layout, or `SKILL.md` has an extra key at the top | Build the zip with `tools/package_skill.py`; only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are accepted |
| Claude Code does not see it | The skills folder was created after the session started | Run `/reload-skills`, or start a new session |
| The answers are long and heavy | Version 1.0 is still installed | Install the current version, then repeat the check in step 4 |
| No offer to run the prompt | The session cannot start sessions, or the run notes name another agent | Expected outside the Claude desktop app's Code tab; see [Running the prompt](USAGE.md#14-running-the-prompt) |
