<!-- example: tier=Small loop=fix delegates=no review=no -->
# Example 4: the same request, then and now (Small)

## The ask

> Write me a prompt for Claude Code to build a CLI tool that watches a folder and auto-organizes files into subfolders by type and date. Python. Should be safe — never lose a file.

## What Prompt Forge returns

Small prompt, about 360 words: builds the organiser. A fix loop; no sub-agents.

````text
# FileTidy: folder organiser CLI

## Goal
I want a CLI tool, in Python, that watches a folder and auto-organizes files into subfolders by type and date. It should be safe: never lose a file.

Great looks like this: I start it on my real files and forget about it. Everything is where I would look for it, and I never have to wonder whether a file is gone.

## Requirements
1. Safety: every file that goes in is still there afterwards, unchanged. A name clash gets " (1)", " (2)". A file that can't be moved stays where it is and is reported.
2. `filetidy FOLDER` moves every file in the folder's top level to FOLDER/Category/YYYY-MM/. Category comes from the extension (images, documents, audio, video, archives, code, other), the month from the file's modified time.
3. `filetidy FOLDER --watch` keeps running and organises new files as they arrive, once a file has stopped growing. Unfinished downloads (.crdownload, .part and the like) wait until they get their final name.
4. It prints one line per file saying where it went and adds the same line to filetidy.log in that folder, which stays in place.

## Done when
- "Never have to wonder whether a file is gone": on a dozen sample files with mixed types, dates and two clashing names, every one is still there with the same checksum, and a second run changes nothing. Show the comparison.
- "Forget about it": `--watch` picks up a file that is written slowly while it runs, whole. Show the lines it prints.
- "Where I would look for it": show the resulting tree. Tests pass for category, month folder, name clashes and a locked file. Show the output.

## How to work
When a check fails, fix the cause and rerun; if the same failure survives two attempts, change approach. Work directly; this needs no sub-agents.

## Your call
Make each of these four things as good as it can be: the folder names, and what it tells me while it works, are yours. If a small improvement to one serves the goal, make it and tell me; suggest new features at the end.
````

The prompt is 362 words.

**Run notes**

- Paste it into Claude Code in an empty folder.

**Assumptions**

- Great means: start it, forget it, find everything, lose nothing.
- The month comes from the file's modified time.
- Only the top level of the folder is organised.

**Left out, offered instead**

- A dry-run preview.
- Undo.
- Lint and type-check gates.

## Why it came out this way

**Why this example exists.** The request above is the brief from the worked example that shipped inside
version 1.0. The same brief with today's rules shows what "overdoing" meant in practice.

| | Version 1.0 | Version 2.2.4 |
|---|---|---|
| Words | 519 | 362 |
| Layout | eight numbered sections | Goal, Requirements, Done when, How to work, Your call |
| Added without being asked | a dry-run mode, an undo command, a JSON-lines move log, lint and type-check gates, a README, test-first rules, a restated checklist, an independent check | a plain log and a wait for unfinished downloads, both needed to keep the promise |
| Opens with | what the tool is | what the user wants, in their words, and what great looks like |
| "Never lose a file" | safety rules plus tests, plus the extra features above | the first requirement and the first proof: every file still there with the same checksum |

The version 1.0 prompt is in [`archive/v1.0/references/example.md`](../archive/v1.0/references/example.md).

**The ledger**

- **Asked:** a CLI; watch a folder; organise by type and date; Python; never lose a file.
- **Needed:** clash handling, and every file still there and unchanged afterwards, because that is what
  "never lose a file" means in practice. A sample tree compared by count and checksum, because that is
  the proof. A plain log line per file, because "start it and forget about it" only works if
  a moved file can still be found weeks later. Waiting until a file has stopped growing and has its
  final name, because watch mode would otherwise move half-written files.
- **Extras:** a dry-run mode, undo, lint gates, a GUI, a config file.

**Done when.** Three promises, three checks, each opening with the promise in its own words.

**Size.** One deliverable with a few rules, so Small.

**Loop.** A fix loop, because there are tests that can fail. It carries the change-approach rule as its
cap.

**Sub-agents.** None, and the prompt says so, because some agents delegate eagerly.

**The point.** The prompt is shorter, and the tool is no less safe. The safety requirement became the
first check the agent must show. The features nobody asked for moved to the "Left out" list, where one
word from the user brings them back, and the agent's effort goes into the four things that were asked.
