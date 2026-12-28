# Prompt Forge repository: working notes for Claude

This repository holds one Claude skill, Prompt Forge, and its documentation. The skill turns a
rough idea into a right-sized prompt for an autonomous agent.

## What matters most

- The product is `skill/prompt-forge/SKILL.md`. It holds the whole method. One reference file,
  `references/chairman.md`, is read only when a job is split across several sessions.
- Its purpose is that every session given a forged prompt thinks about the user's goal and how good the
  result can be. The goal comes first, in the user's words, everywhere (`docs/DESIGN.md` D31).
- A prompt is no longer than the job needs. A change that makes forged prompts heavier needs evidence
  from a real run.
- Read `docs/DESIGN.md` before changing behaviour. It records why each rule exists and what was
  already rejected.

## Commands

- `python3 tests/run_checks.py` runs every check. Run it before each commit.
- `python3 tools/package_skill.py` builds `dist/prompt-forge-<version>.zip`.
- Releases are published by `.github/workflows/release.yml`. The owner starts it from the Actions
  tab once the pull request is merged. A cloud session may be refused when it pushes a tag; if
  so, leave the release to the owner.

## When you change the skill

1. Start from a concrete case: the ask, the prompt the skill produced, and what the agent did.
2. Make the smallest edit that fixes it, then cut anything the edit made redundant.
3. Update the matching section of `docs/USAGE.md`, add or amend a decision in `docs/DESIGN.md`,
   and add a line to `CHANGELOG.md`.
4. Change the version in `VERSION`, in both places in `SKILL.md` and near the top of
   `references/chairman.md` together, and in `README.md`, `docs/INSTALL.md` and `docs/USAGE.md`.
   `docs/MAINTAINING.md` says which digit to change.
5. Run the checks again, and re-forge any example the change affects.

The full procedure is in `docs/MAINTAINING.md`.

## What keeps the skill working

- At the top of `SKILL.md`, use only `name`, `description`, `license`, `compatibility`, `metadata`
  and `allowed-tools`. The description is at most 1,024 characters and has no angle brackets.
- Keep `SKILL.md` under 500 lines, with the method (everything before "Agent notes") inside roughly
  5,000 tokens, because Claude Code keeps only that much after a compaction. It is nearly full, so cut
  before you add. If a size has to move, say so in the changelog and in your report.
- Reword freely: the checks look at places and meanings, not at sentences. If one fails, ask first
  whether the text lost something.
- Name the desktop app's session tools (`start_session`, `SendMessage` and the rest) only in "Agent
  notes" and in the tools section of `chairman.md`, with the month they were checked. The method
  speaks of capabilities, and a check rejects those names before "Agent notes".
- Do not move content out of `SKILL.md` into other files. The chat review card can replace that
  one file only, so the skill has to work when a reference file is missing or old.
- `archive/` is history. Do not edit it.
- Check product documentation again before changing the agent notes. Do not rely on memory.
- Keep secrets, tokens and personal details out of the repository.

## Style of the skill text

Plain, calm and in the second person. Say what to do rather than what to avoid, because a reader thinks
about whatever the text talks about. A reason is attached to each rule. No shouted mandates.
Tables for anything the reader scans.

## Honesty about testing

Say exactly how a result was obtained: by a script, by your own dry run, or by an independent run.
`docs/BUILD-HISTORY.md` shows the standard.
