# Build history

This is the account of the work on each version, in the order it happened: what was asked, what
was examined, what was read, how the draft changed, how it was checked, and what was not done. The
reasons behind the design are in [DESIGN.md](DESIGN.md). This file is the record of the process, so
that the next person or the next Claude session can repeat it, improve on it, or see where it was
weak. Version 1.1 comes first, then [version 2.1](#version-21-the-run-step),
[version 2.2](#version-22-the-chairman), [version 2.2.2](#version-222-learning-from-real-runs),
[version 2.2.3](#version-223-prompts-run-for-the-first-time) and
[version 2.2.4](#version-224-the-goal-comes-first).

## How version 1.1 was made

| | |
|---|---|
| Date | 21 November 2026 |
| Built by | Claude (Fable 5.2), working with the owner of the skill in a Claude chat |
| Starting point | Version 1.0, as installed in the owner's account |
| Result | Version 1.1: one `SKILL.md` of 438 lines, plus this repository |

**Contents**

- [The request](#the-request)
- [Step 1: Audit](#step-1-audit)
- [Step 2: Research](#step-2-research)
- [Step 3: First draft](#step-3-first-draft)
- [Step 4: Revisions](#step-4-revisions)
- [Step 5: Dry runs](#step-5-dry-runs)
- [Step 6: Mechanical checks](#step-6-mechanical-checks)
- [Step 7: Delivery](#step-7-delivery)
- [Step 8: The repository](#step-8-the-repository)
- [What was not done](#what-was-not-done)
- [What to do differently next time](#what-to-do-differently-next-time)
- [Version 2.1: the run step](#version-21-the-run-step)
- [Version 2.2: the chairman](#version-22-the-chairman)
- [Version 2.2.2: learning from real runs](#version-222-learning-from-real-runs)

---

### The request

The owner asked for the skill to be upgraded and named three things: look at its limitations; it
sometimes overdoes things; and it does not use sub-agents or loops when they are needed.

A second request followed: put the result on GitHub with full documentation for the owner, for
colleagues and for future Claude sessions, explain in detail how it was built and why, and number
the release 1.1.

### Step 1: Audit

**The files.** All three files of version 1.0 were read in full: `SKILL.md` (1,911 words),
`references/anatomy.md` (1,822 words) and `references/example.md` (1,200 words). Because the skill
told Claude to read both reference files before every forge, all 4,933 words were in play each
time.

A search for the wording that drives behaviour found the maximal framing described in
[DESIGN.md](DESIGN.md#31-evidence-in-the-files): "single best possible", "most advanced",
"non-negotiable", "make skipping impossible" and "read it now".

**The skill's own example.** The worked example in `references/example.md` was measured against
the brief it claimed to answer. The prompt was 519 words and contained eight items the brief never
mentioned.

**Real use.** Five earlier conversations in which the owner used the skill were reviewed. In one
the skill declared itself out of scope, in one it contributed nothing, in one it was heavy but
sound, in one the output was rejected and rebuilt, and in one a request for a single drawing
produced a 2,000-word specification. The cases are tabulated in
[DESIGN.md](DESIGN.md#32-evidence-from-real-use).

**What the audit changed.** Before it, "overdoing" could have meant long answers. After it, the
cause was specific: nothing in version 1.0 tied a deliverable to the ask, and the compulsory
reading primed heavy output. That pointed at a mechanism, the scope ledger, and not at a stronger
request to be brief.

### Step 2: Research

The owner's second and third points concern features of agent products that change every few
weeks, so nothing about them was taken from memory. Eighteen sources were read on the day; they are
listed with links in [SOURCES.md](SOURCES.md). The main lines of enquiry:

| Question | Where the answer came from |
|---|---|
| How do current models react to forceful prompts, long verification instructions and open scope? | Anthropic's prompting guides, including the pages for the newest models |
| When do sub-agents help, what do they receive, and what do they cost? | The sub-agent documentation for Claude Code, Cursor and Codex, and Anthropic's article on when not to use them |
| What kinds of loop exist, and what makes one stop correctly? | Anthropic's article on loops, and the Claude Code pages on `/goal`, `/loop`, scheduled tasks and workflows |
| What does a prompt need most? | Claude Code's best-practice guide: a check the agent can run |
| What limits apply to a skill file? | Claude Code's skills documentation and Anthropic's skill-creator skill |

Two findings reshaped the plan.

1. **The heavy style of version 1.0 is now counter-productive.** It was written for models that
   had to be pushed. The current guidance says to remove stacked verification and soften forceful
   wording, because recent models over-apply both. So the overbuilding was not only a matter of
   length. The style itself had to change.
2. **Loop commands cannot live inside a prompt.** `/goal` and `/loop` are typed by the user, in one
   product. So loops had to be written into the prompt in plain words that work anywhere, with the
   commands offered separately in the run notes.

### Step 3: First draft

The first draft was written as one file in five steps: Route, Scope, Size, Shape, Write. Three
structural choices were made before any text:

- **One file.** The chat review card can replace `SKILL.md` only
  ([D01](DESIGN.md#d01-one-self-contained-file)).
- **Tables for anything the reader scans.** The sizes, the task types, the loops and the repair
  symptoms are tables.
- **A reason attached to every rule.** Anthropic's skill-writing guidance says a model follows an
  explained rule better than a bare one. Each loop part, for example, is listed with the failure
  it prevents.

The first draft was 425 lines.

### Step 4: Revisions

The draft was read again as a fresh reader would read it, and against the old file, and it changed
in these ways.

| Change | What prompted it |
|---|---|
| The parallel-tracks test went from "three or more chunks" to "two or more sizeable chunks" | One of the skill's own examples delegated two tracks, which contradicted the rule. Size and independence matter more than the count. |
| The self-read was extended from Large prompts to Medium ones | A dry run showed the self-read catching real problems in a Medium prompt (see Step 5) |
| The two complete examples gained a line showing the ask | The Micro example included a dry-run flag with no ask in sight, which made an extra look standard |
| A sentence was added on things the agent cannot see: sketches, files, earlier chat | In one reviewed use, the forging session solved the layout itself because the receiving agent would not have seen the sketch |
| "Real secrets stay out of the prompt" was added | Named inputs often are secrets |
| The trigger description gained "prompt fort" | Dictation writes the skill's name that way |
| Tappable choices for questions, and units, currency and locale under Context | Both were in version 1.0 and worth keeping. They were found when the old file was compared once more before delivery. |
| Wordier passages in the Route step and the agent notes were tightened | The skill's own Cut pass, applied to the skill |

### Step 5: Dry runs

Four asks were run through the draft by following the skill by hand: a tiny script, a research
sweep, an unattended app build, and the brief from the version 1.0 example. The four results are
in [`examples/`](../examples/README.md).

| Ask | Size | Words | Loop | Sub-agents |
|---|---|---|---|---|
| A script that converts HEIC photos to JPG | Micro | 97 | none | none |
| A directory of every tool and workshop supplier in a city | Medium | 554 | coverage | four parallel tracks |
| A home maintenance tracker, left to run unattended | Medium | 768 | fix and long-run | none for the build; one review at the end |
| A folder organiser that never loses a file (the version 1.0 brief) | Small | 293 | fix | none |

**The before and after.** On the same brief, version 1.0's prompt was 519 words with eight
unrequested items, and version 1.1's was 293 words with none. The safety requirement was not
weakened. It became a comparison of file counts and checksums that the agent has to show.

**What the self-read caught.** The app-build prompt was read as the receiving agent would read it,
using the five questions from the skill's Test step. It found two faults:

- The done-list asked for backup and restore instructions in the readme. Nobody had asked for
  them. It was an extra that had slipped past the ledger, and it was cut.
- The requirements said car maintenance is due by kilometres or months, and gave the agent no way
  to learn the odometer reading. The agent would have had to invent one. The requirement was
  completed.

This is the evidence behind extending the self-read to Medium prompts.

**The limit of these runs.** The same session wrote the skill and ran it, with the reasoning behind
every rule fresh in its context. An independent run would not have that advantage. These runs show
that the rules can be followed and that the sizes are achievable. They do not show how a fresh
session behaves.

### Step 6: Mechanical checks

Scripts were written to check what can be checked without judgment. They are in
[`tests/`](../tests), and a workflow runs them on every pull request and on every push to the main
branch.

| Check | What it guards |
|---|---|
| The top of the file parses, and holds only keys an upload accepts | An install that fails |
| The description is at most 1,024 characters and has no angle brackets | An install that fails |
| The version matches in `VERSION`, in the metadata and in the body, and the changelog has an entry | Version drift |
| The file is under 500 lines, with balanced code fences and no stray whitespace | A file that is hard to follow or renders badly |
| The method ends before an estimated 5,000 tokens | Losing the method when a long session is compacted |
| The examples inside the skill fit their own sizes | A skill that breaks its own rules |
| No shouted mandates | The tone the skill asks for |
| The ledger, the four sizes, the six loops, the four loop parts, the four delegation tests and the six-part block are all present | An edit that silently removes a feature |
| Each prompt in `examples/` fits its size, has its sections and its done-list, and has every part of any loop or delegation block it declares | Examples that drift from the rules |
| The word counts quoted in the documentation match the files | Stale numbers |
| Every relative link and anchor in the documentation resolves | Broken documentation |

One more check was made by hand for the delivery. The text passed to the review card was written
to a file first and compared byte for byte with the validated skill file.

### Step 7: Delivery

The skill was delivered as a review card in the chat, which the owner saves to replace the
installed version. The card first refused the update because it required the current file to be
shown in the conversation. That prompted one more comparison with version 1.0, which is where the
last two items in the revision table came from.

### Step 8: The repository

The repository was built in the same session. The owner created the repository, because the
session was not permitted to create one. The work was done on a branch and proposed as a pull
request, because the repository already had a first commit on its main branch.

The release was renumbered from the working label to 1.1 at the owner's request
([D20](DESIGN.md#d20-the-version-number)). Version 1.0 was archived unchanged.

Two workflows were added. One runs the checks on every pull request and on the main branch. The
other publishes a release, building the zip from the source being released so that the download
always matches the tag. It is started from the Actions tab or by a version tag.

The session was allowed to push branches and to merge the pull request once the owner agreed. It
was not allowed to push tags or to change repository settings, so publishing the release and
setting the repository description were left to the owner.

### What was not done

- **No independent evaluation.** The standard method for testing a skill is to run a set of asks
  in fresh sessions, with and without the skill, and compare the results. It was not run. The
  session was not asked to start sub-agents for its own work, and it did not start any.
- **No end-to-end runs.** None of the four prompts was executed by a coding agent.
- **No trigger test.** The description was not measured against asks that should and should not
  trigger the skill.
- **No comparison across agents.** The notes for Cursor and Codex come from their documentation.
  Nothing was run in either.
- **A small sample.** Four dry runs cover three of the four sizes and two of the six task types.

Each of these is a task for the next version. [MAINTAINING.md](MAINTAINING.md#testing-properly)
describes how to do them.

### What to do differently next time

1. **Run the independent evaluation before releasing.** It is the largest gap.
2. **Save the failing cases as they happen.** This build had to reconstruct five uses from old
   conversations. An issue filed at the time, with the ask, the prompt and the outcome, would be
   better evidence.
3. **Execute at least one Medium prompt end to end**, and compare what the agent built with the
   ledger.
4. **Re-read the product documentation first.** The agent notes were correct on the day and will
   not stay that way.

## Version 2.1: the run step

| | |
|---|---|
| Date | 10 December 2026 |
| Built by | Claude (Opus 5.5), in a Claude Code session in the Claude desktop app's Code tab, working with the owner and running its own sub-agents through workflows |
| Starting point | Version 1.1 from this repository. The installed copy differed only in how the top of the file was formatted. |
| Result | Version 2.1: the run step, two new checks, and this documentation. `SKILL.md` went from 438 to 495 lines. |

### 2.1: the request

The owner had just used the skill, in the desktop app, to forge a Large prompt. They then asked, in
a separate message, for the prompt to be started in a new session and for the forging session to
check on it and report progress. The skill had no step for that, and the forging session improvised
(the case is in [D21](DESIGN.md#d21-running-the-prompt-from-here-left-to-run-or-watched)). The owner
then asked for the behaviour to be built into the skill: it should be able to ask whether to run the
prompt as a new session, or as a new session that it checks on and reports progress from. They also
asked for everything to be documented here and for the number 2.1.

### 2.1: step 1, scouting

The repository was cloned and read in the order
[MAINTAINING.md](MAINTAINING.md#notes-for-claude-sessions) asks: `CLAUDE.md`, `DESIGN.md`,
`SKILL.md` in full, the usage guide and the checks. The baseline was 438 lines and about 4,496
estimated tokens before "Agent notes", so the method had about 500 tokens of room. One problem
turned up at once: the check for leftover "v2" labels from the 1.1 build matched "version 2.1" as
well. Its pattern was narrowed to bare "v2" and "version 2".

### 2.1: step 2, a judged design panel

One workflow ran seven sub-agents in about 46 minutes.

- **Three designers**, each from a different angle, wrote complete edits to `SKILL.md`: the smallest
  change (about 244 added method tokens), reliable supervision (about 408) and the ask and the
  launch (about 391).
- **A documentation agent** checked 27 statements about Claude Code against code.claude.com. 23
  were confirmed. Four were not documented, among them how the desktop app tells the starting
  session that a started one has stopped. For those, the app's own tool definitions are the source
  (S19 in [SOURCES.md](SOURCES.md)).
- **Two judges** scored all three designs, one for fidelity to the skill's principles and one for
  whether the mechanics would work with the real tools. They picked different winners: the smallest
  change and reliable supervision. Between them they listed 32 defects that any final design had to
  avoid and 22 ideas worth grafting from the runners-up.
- **A synthesizer** merged the smallest-change design with the grafts and fixed the listed defects,
  through twelve drafts on a scratch copy of the repository, where every check passed.

The main choices came out of this step: the offer as a fifth, conditional part of the delivery; a
fresh session with the prompt exactly as delivered; no appended keep-going line; watching that looks
only when told or asked; and the tool names kept in the agent notes.

### 2.1: step 3, applying it

The synthesized edits were applied with two changes in wording: who restarts a failed run, and the
desktop app's next-step buttons as a way to make the offer. Two checks were added: the run step's
key sentences must be present, and no product tool may be named before "Agent notes".

### 2.1: step 4, cold tests and reviews, round 1

One workflow ran twelve sub-agents in about 23 minutes.

- **Eight scenario agents** read only `SKILL.md`, never the documentation, and wrote down every tool
  call and message they would make. The scenarios were a delivery with no mention of running; "then
  run it and keep me posted"; a Claude chat with no session tools; a prompt written for Codex; a
  watched session that stops early and asks about an extra; one that stops at an ask-first item;
  one that fails; and "how's it going?" mid-run.
- **A grader** scored 33 expectations: 32 passed. The failure was real: the text never said what
  counts as "shown", and one agent marked "the existing tests pass unchanged" as shown without
  looking at the diff. Another agent read the same sentence the other way.
- **Three reviewers**, for facts, for the skill's principles and for the owner's request, reported
  19 findings, one of them high. All 19 were accepted, as 17 distinct changes:
  - The offer names its route in the agent notes, so a compacted session makes no offer instead of
    improvising one.
  - The folder: the offer names the folder the run notes name, this folder when they name none, and
    the session starts there.
  - A permission prompt cannot be answered by a message, so the user is sent to the session.
  - The watcher never nudges against something the user told the session directly.
  - After a compaction, the watcher re-reads the prompt at the start of the session's transcript.
  - A repaired prompt gets the offer too, with a note that a rerun repeats what the last run did.
  - In the agent notes: the background gives the goal and says the prompt is complete, instead of
    restating its rules; chat-only attachments are saved into the folder first; a watched run's
    launch message says the user can ask how it is going at any time; only a local start inherits
    the mode; messages wait for approval
    whenever the modes differ, not only when raised; a new worktree is cut from the base branch; a
    second run in a busy folder is flagged; the app wakes the starter only when no other started
    session is still working; `wake_when_done` adds nothing to a normal start; stopping a session
    leaves a queued message to run next; and the terminal note says exactly which part is
    unverified.
- **The "shown" fix:** an item is shown only when the watcher saw its output, file or diff itself.

The method grew to about 4,876 estimated tokens. One sentence that matters only at launch, when the
agent notes are certainly in context, moved there, bringing it back to about 4,854.

### 2.1: step 5, cold tests and a fact re-check, round 2

One workflow ran nine sub-agents in about 15 minutes, against the text as revised in step 4.

- **Seven scenario agents**, again reading only `SKILL.md`: the offer when the run notes name this
  folder; "then start it in a new session and keep me posted"; run notes that name another folder;
  a watched session that stops early and offers an extra; a session the user paused themselves by
  typing in it; a permission prompt waiting in the session; and a repaired prompt.
- **A grader** scored 23 expectations: 22 passed. The failure was the same rule as in round 1, in a
  new form. One watcher marked "the existing tests pass unchanged" as shown because the session's
  transcript showed which files it edited, without reading the diff; another watcher, on the same
  sentence, left the item open until it had read the diff. The definition was narrowed to what the
  watcher saw itself: a command's output, or a file or diff it read. A transcript that shows an
  edit being made does not show that the edit is right.
- **A fact-checker** compared the revised agent notes and run paragraphs with the tool definitions
  and the documentation notes. Of its four findings, three changed the text:
  - The exception for permission prompts was too narrow. A message reaches a session only at its
    next tool round, so it cannot answer any prompt the session is waiting on, an approval or a
    question. The rule now covers both.
  - A new worktree is only usually cut from the base branch; the tool's definition gives
    fallbacks. The sentence now says "usually".
  - The user can stop a sub-agent by stopping the turn it runs in. The reason a sub-agent is no
    stand-in is now that the user cannot open it as a session or talk to it.
  - The fourth finding, that the next-step box with two buttons was unsupported, came from a gap in
    what the checker was given: the box is defined by the app's own closing tool. Its definition
    was added to S19 in [SOURCES.md](SOURCES.md), and the text was kept.
- **Two observations** fell outside the run step and were left alone: one agent relabelled "Left
  out" in its delivery, and in the repair scenario the scenario itself fixed the repair, so the
  agent did not reach for the symptom table's loop.

### 2.1: step 6, re-checks and a full re-run (round 3)

- **A targeted re-check** (2 sub-agents, about 6 minutes) gave a fresh watcher read access to the
  folder, in the scenario where the "shown" rule had failed. It read the diff itself before
  marking "the existing tests pass unchanged" as shown: 4 of 4.
- **A full re-run of round 2** (9 sub-agents, about 17 minutes) repeated all seven scenarios and
  the fact check against the revised text. It was meant to repeat only two scenarios, but the
  script ignored the arguments that would have narrowed it, so it served as a regression round.
  All 23 expectations passed.
- Its grader found a slip of the editing scripts: two bullets in the agent notes had doubled list
  markers. Both were fixed.
- The grader and the fact-checker both questioned the rule for when the app wakes the forging
  session. The skill had applied the exceptions in the `wake_when_done` definition to every stop,
  while the definition can be read as applying them only to a start that fails. The rule was
  rewritten from the app's own instructions to the session, now part of S19: the app continues the
  starting session when the started one fails to start, or ends its first turn or a turn the
  starter's message began; notes from turns the user drove there, or turns that were stopped or
  failed, wait for the starter's next turn. The reason for not using the app's cards was softened
  in the same way: neither kind has a watch choice, and a session the user starts by clicking may
  not report back.

### 2.1: step 7, situations not yet tested (round 4)

One workflow ran eleven sub-agents in about 17 minutes.

- **Four new scenarios**, each with its own grader: an ask-first question at the end of a turn,
  relayed to the user and answered back in their words; a session blocked on a question the prompt
  already answers; a turn the user drove in the session; and a clean finish. All 16 expectations
  passed. Two grader notes changed the method's wording. The rule for a prompt waiting in the
  session now comes before the rule for quoting the prompt back, so a question the session is
  blocked on goes to the user even when the prompt answers it. And "asked how it's going, look once
  and send it nothing" became "take one look and ask it nothing": a status check never asks the
  session for its status, and it no longer blocks the watch rules.
- **A documentation-consistency critic** reported 29 findings, none high. Among them: the usage
  guide promised a report at every stop, which the skill tells the watcher not to promise; the
  README said "four things" above a five-item list and still called the repository private,
  though it is public; the maintainers' version table sent a change of method to 2.0; several
  places put the version sentence in the skill's "first paragraph", while it is the fourth; the rule
  on tool names claimed more than its check enforces; and the guides used `python`, which macOS
  does not provide. All 29 were fixed.
- **An owner-fit reviewer** judged that the release fits the request and found seven gaps. The main
  one: once the user types in the started session, as the skill itself asks them to for a secret,
  the app no longer tells the watcher when that turn ends, so a watched run could finish unchecked.
  The fix comes from the `SendMessage` definition: the watcher subscribes once, with
  `notify_when_idle`, to hear when that turn ends. The other six led to: a folder the app has never
  opened is opened by the user first, since the app may never report on it; a `/goal` line only
  when the run is left alone, because turns it starts do not reach the watcher; reports that say
  what the session is working on while it runs, not only an end-state tally; the permission mode
  named in the offer, so the user can change it first; a warning that a message queued in the
  session still runs after a stop; and "this folder only if the work belongs in it", so a new
  project does not start inside an unrelated repository.
- **A fact-checker** given the exact definitions reported three findings, all applied. A folder
  passed to a start must come from `list_start_targets`, which lists only the folders the app
  offers, so the skill now asks the user to open any other folder in the app first. The wake rule
  now says "usually" and "once you're idle", since the app names further cases where notes wait.
  And `wake_when_done` is set when watching, because it adds a wake-up if the session never gets
  its task.
- These fixes added lines, so wording elsewhere in the agent notes was tightened to keep the file
  at 495 lines.

### 2.1: step 8, the rules changed in step 7 (round 5)

One workflow ran nine sub-agents in about 24 minutes.

- **Six scenarios** on the rules changed in step 7: an offer from a session in default mode; a
  folder the app does not list; a watched launch whose run notes carry a `/goal` line; a secret the
  user types in the session; a mid-run status check; and stopping a run while a nudge is queued.
  All 22 expectations passed. The grader's notes led to three wording changes: the offer goes in
  words or in the next-step box, not both; an item is shown only when the watcher saw all of it, not
  one part of it; and the launch note names the mode, as the offer does.
- **A fact-checker** compared the final text with the definitions and with the live documentation
  pages, and found four problems, all fixed:
  - A subscription made while the session is already idle sends its notice at once. The skill had
    the watcher subscribe exactly then, when it sends the user off to type a reply, so the notice
    would have been spent before the user typed anything. The watcher now subscribes after the user
    says they have sent it.
  - The terminal note claimed that the documentation does not show `claude --bg` with
    `--permission-mode`. The permission-modes page does. The reason for making no offer in a
    terminal is now the true one: the watch steps rely on the desktop app's session tools, and a
    terminal route has not been tried.
  - Messages across permission modes are held only in some combinations, and the desktop app shows
    no dialog to approve them, so they "may be held there and expire unread".
  - In a terminal, the user can type into a sub-agent's transcript, so the reason a sub-agent is no
    stand-in is now that it runs inside the forging session, not as a session of its own.
- **A final documentation-consistency critic** reported 17 findings, two medium, all fixed. Among
  them: the design record said no forged prompt had ever been run, which D21's own case
  contradicts; "keeps you posted" promised more than the watcher does; D01's condition for
  revisiting the single file had been met at 495 lines; and the check's list of tool names left out
  two tools. Outside its brief, it noticed that `tests/run_checks.py` printed its headers out of
  order when its output was piped, as in CI; the prints now flush. It also noticed that the
  repository had no releases yet, so the install guide's download route waited for 2.1 to be
  published; it has been since, as the next section describes.

The step-8 fixes were checked by the scripts and by reading them against their sources, but no
further cold round was run on them.

### 2.1: the numbers

| | Version 1.1 | Version 2.1 |
|---|---|---|
| `SKILL.md` lines | 438 | 495 |
| Estimated tokens before "Agent notes" | about 4,496 | about 4,881 |
| Estimated tokens in all | about 6,284 | about 7,525 |

Sub-agent work, as each workflow reported it:

| Workflow | Sub-agents | Tokens | Time |
|---|---|---|---|
| Design panel (step 2) | 7 | about 1.45 million | about 46 minutes |
| Round 1 (step 4) | 12 | about 1.34 million | about 23 minutes |
| Round 2 (step 5) | 9 | about 0.87 million | about 15 minutes |
| Targeted re-check (step 6) | 2 | about 0.16 million | about 6 minutes |
| Round 3, the full re-run (step 6) | 9 | about 0.89 million | about 17 minutes |
| Round 4 (step 7) | 11 | about 1.21 million | about 17 minutes |
| Round 5 (step 8) | 9 | about 1.09 million | about 24 minutes |
| In all | 59 | about 7.0 million | about 2.5 hours, partly in parallel |

Across the five rounds and the re-check, 33 cold scenario runs were graded against 121
expectations, and 119 passed at the time they ran. Both failures were the same rule, what counts as
"shown". It was narrowed after each, and once more after round 5.

### 2.1: publishing

- **Pushing.** The work was committed on the `prompt-forge-2.1` branch. The first pushes failed: the
  computer had no GitHub sign-in, and then a token without write access to the repository. The
  owner updated the token, and the branch was pushed.
- **The pull request.** [Pull request #3](https://github.com/qSbinA/prompt-forge/pull/3) was opened
  against `main` and its check passed. The session's own safety check refused the first attempt to
  merge it; after the owner told the session to finish the job, it was merged on 10 December 2026.
- **The release.** The token could not start workflows, and the safety check refused pushing a
  `v2.1` tag, so the release workflow was started from the Actions tab in the owner's signed-in
  Chrome. It ran the checks, built the zip and published
  [v2.1](https://github.com/qSbinA/prompt-forge/releases/tag/v2.1), marked as the latest release.
  The zip was downloaded again and its `SKILL.md` compared with the repository's: they match.
- **The repository page.** These notes were brought up to date in a second, small pull request, and
  the repository's description and topics were set.

### 2.1: what was not done

- **No real watched run.** Every behaviour result comes from fresh agents writing down what they
  would do, with tool results supplied by the scenario. The first real watched run is the next
  test; [MAINTAINING.md](MAINTAINING.md#testing-properly) describes how to run one.
- **The idle subscription has not been seen working.** Its use, and its timing, come from the
  `SendMessage` definition and the cross-session messaging page.
- **No terminal route.** Claude Code in a terminal still gets no offer.
- **No independent evaluation** of forging quality, and no trigger test, for either version. The
  forging method itself is unchanged from 1.1, apart from the delivery's fifth part.
- **The installed copy is not updated.** The owner installs 2.1 from the release, as
  [INSTALL.md](INSTALL.md) describes.

### 2.1: what to do differently next time

- **Re-read the diff after every scripted re-wrap.** The scripts that re-wrapped prose merged
  bullets twice, doubled two list markers, joined two paragraphs and once flattened a table, which a
  failing check in the same script caught before it was saved. The checks catch none of these.
- **Give scenario agents every tool result they need.** One agent assumed a diff it was never
  shown.
- **Give fact-checkers the primary sources, live pages included.** A false finding in round 2 came
  from a source the checker was not given, and the two wrong claims found in round 5 had survived
  four checkers who worked from notes instead of the pages.
- **Pass narrowing arguments only to scripts that read them.**
- **Ask early whether the session may push, merge and start workflows**, and check that the token
  can, so the end of the work does not wait on a sign-in.
- **Budget the line count from the start.** By the end, the agent notes were rewritten several
  times to stay under 500 lines.

## Version 2.2: the chairman

| | |
|---|---|
| Date | 26 December 2026 |
| Built by | Claude (Opus 5.6), in a Claude Code session in the Claude desktop app's Code tab, for the owner, running its own sub-agents through workflows |
| Starting point | Version 2.1 from this repository |
| Result | Version 2.2: a third way to run a prompt, `references/chairman.md`, new checks and this documentation |

### 2.2: the request

The owner asked for the skill to be able to run a prompt not only as one session it checks on, but
as several sessions with one chairman, for better work and faster work, with the focus on quality.
They pointed to a finished run as an example of what they meant, and said it was not a model to
copy: one session had led 13 others through the rebuild of an application and had built nothing
itself.

### 2.2: step 1, reading the example

The transcripts of the lead and the 13 sessions were read, never changed. One workflow of nine
sub-agents did it in about seven minutes: five readers (the lead's time, the lead's follow-ups, two
waves of worker sessions, the briefs) and four who tried to refute what the readers found.

What held is in the table in [D22](DESIGN.md#d22-several-sessions-under-a-chairman). In figures:
about four and a half hours from start to end, about 15 hours of session work inside it, five
context compactions in the lead, and two waits of about 50 minutes each that nobody needed. Of 49
findings, 39 held and 10 did not. The refuted ones were kept out of the skill, among them:

- that merging several finished branches together would have saved ten minutes;
- that most follow-up messages came from interfaces (7 of 16);
- that sending review findings as one list would have saved a round;
- that long reading lists caused the early compactions, and that a missing brief line caused one of
  the failed merges.

A documentation agent read the current pages on agent teams, sub-agents, worktrees, cross-session
messages and costs (S28 to S32).

### 2.2: step 2, writing it

The method had room for about 120 tokens. The conditions and a pointer went into step 4, cuts
elsewhere paid for them, and the rest became a second file, which D01 had named as the next step
once the file was nearly full.

### 2.2: step 3, four rounds of tests

Fresh agents read only the skill and wrote what the user would see, or what they would do as lead.
Judges did not know which version wrote what. They read the results; nothing was built.

| Round | What was tried | What came out | What changed |
|---|---|---|---|
| 1 | A lending system for a makerspace (2.1 and 2.2), a database move, a small script "with several sessions", a research job; leading through ten events (2.1 and 2.2) | The database move stayed in one session, the small script got two with a warning that it would be slower, the research got six. The lending system was split into four, and the judge preferred version 2.1's one session: nearly every part waited for one small core. In the leading test 2.2 was narrowly better | Three parts must be able to run at the same time. One session gets an early review of the core. Gaps in the leading rules were closed: the report rule in every brief, a clean final checkout, a red test traced before it is assigned |
| 2 | The lending system again, alone and with "run it with several sessions"; a five-part gym system (2.1 and 2.2); the reference file missing; the ten events again | 2.2's one-session lending prompt beat 2.1's on quality and was slightly faster. Asked for outright, sessions were used. Without the file, the skill said so and used one session. The gym system: near tie on quality, 2.1 faster | A part others build on delivers a thin working version first, in place of stand-ins nobody owned. The refuter is for costly parts. Checks are run before a merge |
| 3 | The gym system again, two judges | Both preferred the chairman on quality (60 and 65% sure) and the one session on speed (by 20 to 40%). They missed requirements the prompt had squeezed out to fit | The chairman block no longer counts toward the ceiling. New folders, missing tools, shared ports and an owner for whole-system pieces were covered |
| 4 | The gym system a last time, and the lead's whole first turn in an empty folder, checked against the real tool definitions | The judge preferred the chairman on quality (65 to 70% sure) and the one session on speed (by a quarter to a third). No tool call in the first turn would have been refused. A first attempt at this round was lost to a dropped connection | Shared file formats belong to the interfaces, a core part reports twice, real branch names go on the board, missing tools are named in the offer (since step 4, on the card). These last edits were not rehearsed again |

### 2.2: step 4, a small real trial

The owner then named the example run's one major flaw: the lead kept asking for lines to be typed.
The transcript agreed. Its starts were refused in a turn the owner had not begun, so four sessions
waited for "start the four wave 2 sessions" and later one more for "start the repairs session", and
at the end it was planning a third line. The draft of 2.2 still allowed one such request. It was
replaced by one card at the start, and the new start was tried for real, on Remote Control as in the
example.

One chairman and four sessions built a throwaway text tool: a core, a command line, an HTML report
and a spare.

| What had to work | What happened |
|---|---|
| Sessions can be opened after a card is answered in the same turn | All four opened, over Remote Control |
| A finished part wakes the chairman | The first report arrived 12 seconds after its commit, while the chairman was idle and other sessions existed |
| A session on standby takes its brief by message | Both did, and built their part |
| Late work needs no new session | The spare took a repair the core session had found after its merge |
| The user types nothing after the card | Nothing was typed or approved until the four sessions had finished, about three minutes after they opened |

One rule came out of it: a part is merged after its report, not when its branch looks ready. One
session's first commit had a syntax error that its report warned about.

What the trial does not show: the job was tiny, the chairman checked the parts itself without the
separate reviewers, it had made the work folders by hand, and everything ran in auto mode. In a mode
that asks before edits, each session would still stop for approvals.

### 2.2: step 5, the start on a big job

Four fresh agents then took the new start to a clinic's booking system in five parts, on paper: one
acted out the delivery and first turn, one led through eight late events chosen to tempt it into
asking the user, and a judge checked each. No late event led to a request. The gaps were at the two
ends of the run. In a mode that asks before commands, the first look itself would have raised
approvals, so the mode is now named in the offer. Allowed installs could have come up again later,
so they are done straight after the card. The final report listed requests, so it now states facts.
Private data got rules of its own. Repeated on the corrected text, both judges passed it: one card
with everything on it, and no later request. They still suggested one-line improvements, such as
recommending the choice that exposes least private data and naming first in the final report what
does not work. Those were added and not rehearsed again.

### 2.2: the numbers

| | Version 2.1 | Version 2.2 |
|---|---|---|
| `SKILL.md` lines | 495 | 499 |
| Estimated tokens before "Agent notes" | about 4,881 | about 4,999 |
| `references/chairman.md` | none | 266 lines, about 4,690 tokens, read only for several sessions |

| Workflow | Sub-agents | Tokens | Time |
|---|---|---|---|
| Reading the example (step 1) | 9 | about 2.26 million | about 7 minutes |
| Round 1 | 9 | about 0.86 million | about 5 minutes |
| Round 2 | 8 | about 0.79 million | about 5 minutes |
| Round 3 | 3 | about 0.26 million | about 4 minutes |
| Round 4 | 3 | about 0.29 million | about 5 minutes |
| The start on a big job (step 5) | 4 | about 0.42 million | about 5 minutes |
| Step 5 repeated on the corrected text | 4 | about 0.42 million | about 5 minutes |
| Review of the documentation against the skill | 1 | about 0.22 million | about 3 minutes |

### 2.2: what was not done

- **No big job was led under these rules.** The example ran before they existed, and the trial was
  small.
- **Quality was judged on paper.** Nobody built the same system both ways and counted the faults.
- **One forge per ask and version.** Another run of the same ask may come out differently.
- **No terminal route** and no trigger test, as before.

### 2.2: what to do differently next time

- **Test the choice, not only the result.** The first draft led well and still chose wrong when to
  lead. A near miss among the test asks showed it.
- **Ask the forging agent what was unclear.** Its list in round 3 found more than the judges did.
- **Have findings refuted before they become rules.** Ten of 49 did not hold.

## Version 2.2.2: learning from real runs

| | |
|---|---|
| Date | 27 December 2026 |
| Built by | Claude, in a Claude Code session in the Claude desktop app's Code tab, for the owner, running its own sub-agents through workflows |
| Starting point | Version 2.2 from this repository |
| Result | Version 2.2.2: changed rules in both files, a check per new rule, and this documentation. No longer than 2.2 |

### 2.2.2: the request

The owner asked for an analysis of how the skill really performs, from six real runs, and for a
rebuild where the evidence supports it: better results with less waiting, everything that works
kept, and no longer than before. They gave four observations from one run as leads to check, and set
the test: a blind comparison with 2.2 on six new asks, which 2.2.2 may not lose, and must win on the
last two.

### 2.2.2: step 1, reading six runs

One reader per run read the first prompt, the turning points and the final report. A second agent
tried to refute every finding that would have changed the skill. Of 43 findings, 9 held, 26 were
weakened (true, but smaller or differently caused) and 8 fell. A finding could change the skill if
it was seen in at least two runs, or in one with a serious cost.

The runs lasted from about half an hour to over seven hours. Four were led by one session with
sub-agents, two by a chairman. Which version had made a prompt could be shown for one run only. For
the others it rests on the owner's word, or on date and shape.

What held up: in all six runs the size and the choice between one session and several were right, or
at least defensible. A fresh reviewer found serious faults in work whose own checks were green every
time one was used. The runs with a prompt from 2.x needed no step from the user after the start.

What cost time or trust is in decisions [D23](DESIGN.md#d23-waiting-is-designed-out) to
[D26](DESIGN.md#d26-the-joints-come-early).

Of the owner's four leads, two held (uneven tracks, a lead whose context was nearly full), one was
half right (a limit had been loosened by the lead, not miscounted across helpers), and one could not
be shown for that run but was seen in another (a skipped fresh read). The full context did no
visible harm, so no rule came of it.

### 2.2.2: step 2, writing it

All edits were made by one session, since they share one file. The first draft was about 200 words
too long. Two passes of cuts brought it under 2.2 again; the changelog lists what went.

Each new rule got a check that looks for its wording. A script then took every phrase out of a copy,
one at a time, and the matching check failed each time (48 of 48). A second script started from the
difference to 2.2 and took out every added clause: 70 of 74 were noticed. The other four are
rewordings of old text.

### 2.2.2: step 3, the blind comparison

The rubric and three asks of each kind were written before any prompt was forged. For each ask, one
fresh agent forged with 2.2 and one with 2.2.2. Three judges scored both answers on eight criteria,
without knowing which was which and with the order changed between judges. A judge's vote needed a
lead of at least 3 of 72 points, and two of three votes decided.

| Ask | Round | 2.2, mean of 72 | 2.2.2, mean of 72 | Votes for 2.2 / 2.2.2 / tie | Result | Prompt words, 2.2 and 2.2.2 |
|---|---|---|---|---|---|---|
| Micro: a small script | 1 | 65.7 | 67.8 | 0 / 1 / 2 | tie | 150, 149 |
| Small: a printable planner | 1 | 64.3 | 64.7 | 0 / 0 / 3 | tie | 369, 360 |
| Research: a comparison for a trip | 1 | 49.8 | 60.5 | 0 / 3 / 0 | 2.2.2 | 826, 798 |
| Medium: a booking app | 1 | 55.8 | 61.0 | 0 / 3 / 0 | 2.2.2 | 836, 799 |
| Large: a migration with uneven parts | 1 | 57.5 | 62.3 | 0 / 2 / 1 | 2.2.2 | 1,555, 1,600 |
| A hard limit shared by helpers | 1 | 56.2 | 54.7 | 1 / 0 / 2 | tie | 1,129, 1,206 |
| The same kind, new ask | 2 | 58.8 | 59.8 | 0 / 0 / 3 | tie | 988, 832 |
| The same kind, new ask | 3 | 58.8 | 59.2 | 0 / 0 / 3 | tie | 1,305, 1,168 |

Over the six asks of round 1 the mean was 58.2 for 2.2 and 61.8 for 2.2.2, about 5% of the scale.
**The target was not fully met:** 2.2.2 lost no ask and won the large one, but it was meant to win
the shared limit too, and tied in each of the three rounds that were allowed.

Each tie on the shared limit had a cause in the skill's text, and each was corrected:

| Round | What held 2.2.2 back | Correction |
|---|---|---|
| 1 | "Keep whatever shares one login or device together" put the slow half of the job on one helper, while the others finished in minutes. 2.2's prompt split it | One owner signs in and makes changes, several may read, after a trial with two |
| 2 | The limit rested on a price nobody had compared with the provider's own count, and the done-list proved the counts, not the result | A small trial compares the two while the user is there; the first done item proves the main result |
| 3 | The trial became a stop sign: the whole job waited for the user's answer, free work too | If the counts agree, the run goes on; if not, or if the count can't be seen, only spending waits for the user |

After each correction used asks were forged again, to see whether the wording did what it should:
five times after round 1, nine after round 2, eight and then five after round 3. The first wording
of the third correction didn't say what happens when nobody answers. Several forging agents pointed
that out, so it was rewritten once more. With the final wording four of five prompts go on alone
when the counts agree. The fifth still waits for the user's yes, because only the user can judge how
a name sounds. The third correction came after the last round, so no judge has seen it.

### 2.2.2: step 4, the final review

One fresh agent compared the finished work with the owner's list and nothing else. It recomputed
every score from the judges' files and found them right. It confirmed the missed target and found
nine smaller gaps, all corrected:

- the Codex note still asked for "wait for all", against the new rule;
- the larger example no longer told the reviewer to run the checks;
- parts of new rules had no check, because the first script only tried phrases the checks already
  knew. That is why there is a second one;
- the usage guide and two examples still described older behaviour;
- the changelog and README didn't say that three rules changed after the wins;
- the owner's private notes had gaps in the findings and in the table of changes.

These corrections change a few words in the skill. They were checked by the scripts, not by judges.

### 2.2.2: the numbers

| | Version 2.2 | Version 2.2.2 |
|---|---|---|
| `SKILL.md` words | 5,420 | 5,420 |
| `SKILL.md` lines | 499 | 497 |
| Estimated tokens before "Agent notes" | about 4,999 | about 4,989 |
| `references/chairman.md` words | 3,373 | 3,373 |
| Words in the chairman prompt block | 929 | 946 |

| Workflow | Sub-agents | Tokens | Time |
|---|---|---|---|
| Reading the runs, first four | 8 | about 2.17 million | about 10 minutes |
| Reading the runs, last two | 4 | about 1.32 million | about 9 minutes |
| Comparison, round 1 | 30 | about 3.00 million | about 5 minutes |
| Wording test after round 1 | 5 | about 0.63 million | about 5 minutes |
| Comparison, round 2 | 5 | about 0.52 million | about 5 minutes |
| Wording test after round 2 | 9 | about 1.14 million | about 5 minutes |
| Comparison, round 3 | 5 | about 0.52 million | about 5 minutes |
| Wording tests after round 3, two | 8 and 5 | about 1.71 million | about 7 and 4 minutes |
| Final review | 1 | about 0.29 million | about 7 minutes |

### 2.2.2: what was not done

- **No prompt from 2.2.2 has been run.** The comparison shows better prompts on paper, not better or
  faster builds.
- **One forge per ask and version.** Another run of the same ask may come out differently.
- **The judges are the same kind of model as the forgers**, so they may share blind spots.
- **The final text was not judged as a whole.** The other five kinds were forged once, with the
  first draft. The rules on shared logins, the first done item and the trial changed after that, and
  the owner's plan was to rerun only the kind that failed.
- **The chairman's new rules were not in the comparison.** None of the six asks was a case for
  several sessions. They rest on the runs alone.
- Version 2.2's small real trial did not include the reviews of each part, and they have still not
  been tried on their own.
- No terminal route and no trigger test, as before.

### 2.2.2: what to do differently next time

- **Test a rule against its opposite.** The rule about shared logins came from one run and a careful
  second reader, and still did harm on another job.
- **Have findings refuted before they become rules**, as in 2.2. Of 43, eight fell and 26 shrank
  once a second reader checked them.
- **Record the version in the prompt's answer or its session name.** It took longer to find out
  which version had made a prompt than to judge the prompt.

## Version 2.2.3: prompts run for the first time

**Date:** 28 December 2026. Tested as a beta, then released with the same rules. Only the version
number and the documentation changed for the release.

### 2.2.3: what was tried

- **A practice project** with twelve finished engines and everything around them missing, 28 hidden
  checks, false facts in the ask, one wrong expected value in a check, a shared limit of eight calls
  and a private folder. Prompts from 2.2.2 and from the beta ran on it undisturbed, with helpers that
  died, lied or misread their brief, cut off half-way, without helpers, and with the shared limit
  nearly used up: six finished runs each. Four runs used a plain request with no skill.
- **One large app ask,** forged four times with 2.2.2 and four times with each draft of the beta, and
  **one very large ask for a strong machine,** three times with each version.
- **Two small asks,** twice each. Judges read the answers without the version.
- **Teams** on the practice project, with stand-ins for sessions, twice.

### 2.2.3: what came out

| | 2.2.2 | 2.2.3 |
|---|---|---|
| Hidden checks passed, each of six runs | 28 of 28 | 28 of 28 |
| Large app ask, choice of one session or several | 2 and 2 | 4 of 4 the same |
| Its disk line held before each step | 2 of 4 prompts | 4 of 4 |
| Run that began with 5 of 8 calls used | stopped after one of three | finished all three |
| Large app ask, blind score of 10, last round | 6.0 | 7.9 |
| Very large ask, blind score of 10, one judge | 6.3 | 7.3 |
| Small asks, blind score of 50 | 44.0 and 43.8 | 44.3 and 42.5 |

The plain request passed the same 28 checks. On a job of that size the skill shows in the planning,
the proof and the saved state, not in the result.

### 2.2.3: what was not done

- No desktop-app sessions, so the third level and the leader's own sub-agents are untested there.
- No fresh reader for the Large prompts: the forgers had no sub-agents.
- Judges, forgers and builders are the same kind of model.
- Times are rough, because several runs shared one machine.
- The practice runs used the first draft of the text, except the last.

## Version 2.2.4: the goal comes first

**Date:** 28 December 2026. The work had two halves: a beta that stopped the skill from adding limits,
and the finished version, which turns the attention to the goal. The beta was never released.

### 2.2.4: the beta, limits only from the user

#### The beta: what was tried

- **One large app ask without any limit,** written by the owner, with a sheet of facts about the
  project and a small computer that also runs other programs. Forged three times with 2.2.3, three
  times with a first draft and three times with this text. Two judges per round counted the limits
  nobody had asked for, without knowing the version.
- **An ask that names limits,** a disk line among them: once with the first draft, twice with this text.
  **A very large ask with limits but no number:** once with the first draft.
- **Two small asks,** three forges in all.

#### The beta: what came out

Average of two judges and three prompts each, last round:

| Limits nobody asked for, per prompt | 2.2.3 | 2.2.4-beta |
|---|---|---|
| On the work itself (helpers, builds, rounds, disk, memory) | 5.3 | 2.8 |
| Bans and permission steps | 4.2 | 1.7 |
| Paperwork (message length, how sessions open and report) | 0.3 | 3.7 |
| Prompts with a fixed number of helpers | 3 of 3 | 0 of 3 |
| Prompts that cap or watch the machine | 3 of 3 | 0 of 3 |
| Score of 10 | 7.3 | 8.3 |
| Shape | one session, 3 of 3 | pyramid, 3 of 3 |
| Words in the prompt | about 1,640 | about 3,840 |

- **The first draft did not do it.** Its caps on helpers and builds were gone, but the total stayed level
  (9.5 before, 10.0 after), because it moved to the chairman's text, which had numbers and permission
  steps of its own. Those were cut for this text.
- **Named limits were kept** in every prompt. With the first draft the disk line was read before
  sessions and builds only, and it planned eight sessions on 1 GB of room. With this text both prompts
  chose one session because of the line, and read it before each install, build and full test run.
- **Small asks:** no change in size. The count of rounds is gone from them.

#### The beta: what was not done

- Nothing was built with these prompts, and no session was opened. The scores come from reading.
- Three forges per version, one ask, and judges of the same kind of model as the forgers.
- The two checks of named limits with this text were read by the author, not by a blind judge.
- The very large ask was not forged again after the first draft.
- No fresh reader for the Large prompts: the forgers had no sub-agents.

The first two rows fell, but the prompts still talked about limits, now in the skill's own
rules on how sessions speak to each other. The beta answered the complaint and did not cure it.

### 2.2.4: from limits to the goal

The owner put it this way: "Every session that gets a prompt from Prompt Forge should think about my goal
and how good the result can be." Eleven points came with it, from the order of a brief to the release
checks.

The work was led the way the beta's own guide describes: one session led, and others wrote the
skill, the chairman's guide, and the checks and documents, each in its own worktree. Another read
the older versions' prompts, and one that wrote none of it judged. What slowed that run down went
straight into the guide.

- **The skill** opens with what the user wants and what great looks like, and carries that passage into
  every brief. The word "limit" is all but gone from it.
- **The chairman's guide** chooses the shape by the work, opens the sessions before it asks anything, and
  checks each part by what a mistake would cost.
- **The release checks** were rewritten. The old ones looked for dozens of exact phrases. The new
  ones were tried on the 2.2.3 text, which fails nine of the ten that ask for the goal first, and on
  copies of the finished text with one thing taken out or put wrong at a time. All 25 faults were
  caught. The first round of this missed four, and those checks were tightened.
- **The four examples** were rewritten by hand to match. After the skill's last changes their checks were
  rewritten once more, so that each quotes the promise it proves.

### 2.2.4: what the old prompts showed

One session read 19 prompts forged with 2.2.3 and the beta. It knew which was which, so this is a reading
and not a blind test. "Build only what is listed" stood in all 15 build prompts. Seven of eight
one-session Large prompts had 1,590 to 1,610 words, and four Medium and research ones 800 to 803. One
RULES.md held a line about limits and eleven rules of procedure, and nothing about what the user wanted.

The judge also read the four new examples cold. Each opening told it what to aim for. In each, one promise
of the goal passage had no line behind it, and the examples were corrected for that. The judge has not
read them again.

### 2.2.4: the small check before the release

Four asks, forged once each with 2.2.3, the beta and 2.2.4. The versions were hidden and the order varied. Two
fresh judges scored each ask out of 80, and a third the large one, where the first two disagreed on first
place. A lead under 3 points counts as a tie; that rule was written before anything was forged.

This first round used the text before its last changes. Those came out of it and are listed below the
results.

| Ask | 2.2.3 | Beta | 2.2.4 | Against 2.2.3 |
|---|---|---|---|---|
| Small | 65.7, 68.0 | 68.6, 71.5 | 71.3, 73.0 | ahead by 5.6 and 5.0 |
| Medium | 61.5, 63.0 | 68.0, 68.0 | 68.0, 69.5 | ahead by 6.5 twice |
| Research | 62.5, 62.0 | 68.5, 68.5 | 73.0, 72.5 | ahead by 10.5 twice |
| Large, parts side by side | 68.0, 63.0, 65.5 | 55.5, 60.0, 59.5 | 66.0, 70.5, 68.0 | tie: -2.0, +7.5, +2.5 |

On average 2.2.4 is 5.8 points above 2.2.3 and 4.9 above the beta. With the beta it ties on the small and the
medium ask.

| Mean of nine judgements, 0 to 4 | 2.2.3 | Beta | 2.2.4 |
|---|---|---|---|
| The goal and what great looks like | 2.9 | 3.0 | 4.0 |
| Proof | 3.3 | 3.7 | 3.5 |
| Shape | 3.3 | 3.3 | 3.5 |
| Where the attention goes | 3.3 | 3.0 | 3.3 |
| Faithful to the ask | 3.0 | 3.5 | 3.6 |
| Length | 3.5 | 2.9 | 2.9 |
| Can start at once | 3.6 | 3.5 | 3.6 |
| The notes around the prompt | 3.4 | 3.4 | 3.2 |

| Words in the prompt | 2.2.3 | Beta | 2.2.4 |
|---|---|---|---|
| Small | 354 | 349 | 490 |
| Medium | 800 | 803 | 1,323 |
| Research | 800 | 800 | 1,254 |
| Large | 1,599 | 3,411 | 3,037 |

- **Better:** the goal, and being faithful to the ask.
- **Worse:** the prompts are longer, well past the usual words the skill itself names for the small and medium
  sizes, and the notes around them scored a little lower.
- **How much of the lead is the goal.** It has the highest weight in the score, and it is what 2.2.4 was
  written for. Without it the lead over each older version is about 1 point, which is no difference.
- **What it can't show.** One forge per ask, so chance is not measured. Nobody ran a prompt. Judges and
  writers are the same kind of model.

**What changed after it.** Promises get a check in their own words when the ledger is made. A feature that
only the picture asks for is an Extra. A requirement is a line or two, and the draft is cut line by line.
A whole Medium example, a street's cargo bike, replaced the block for a larger build.

### 2.2.4: the second round, after those changes

Two asks the skill's writers had not seen, kitchen timers and a pub quiz, forged once each with 2.2.3 and with
the changed text. Two blind judges per ask, with the order swapped, and the same rule for a tie. Two
judges were lost to a network error and replaced by fresh ones.

| Ask | 2.2.3 | 2.2.4 | Lead of 2.2.4 | Words, 2.2.3 and 2.2.4 |
|---|---|---|---|---|
| Small | 70.0, 70.0 | 72.5, 71.5 | tie: +2.5, +1.5 | 350, 431 |
| Medium | 68.5, 66.5 | 71.0, 70.5 | a slight edge: +2.5, +4.0 | 799, 1,117 |

| Mean of four judgements, 0 to 4 | 2.2.3 | 2.2.4 |
|---|---|---|
| The goal and what great looks like | 3.0 | 4.0 |
| Proof | 3.5 | 3.5 |
| Shape | 3.8 | 3.8 |
| Where the attention goes | 3.5 | 3.5 |
| Faithful to the ask | 3.4 | 3.5 |
| Length | 3.5 | 3.1 |
| Can start at once | 3.9 | 3.1 |
| The notes around the prompt | 3.5 | 3.3 |

- **Better:** the goal. All four judges would send 2.2.4's prompt, each by a small margin. They named the picture
  of the moment of use, and the checks that test it.
- **Worse:** the prompts are still longer, and they had the agent wait for an answer before it built anything.
  The one for the timers never said that a browser blocks sound until someone taps, which decides
  whether the alarm rings. 2.2.3's did.
- **Without the goal criterion** 2.2.3 is 1.4 points ahead on average. So this version's gain is the goal, and it
  has a price.
- **What changed after it.** Two sentences were added to the skill, for starting sooner and for facts that
  matter. That text has not been tested.
- **What it can't show.** The same as the first round, with fewer asks and no large one. The leads are smaller than
  before, but the asks differ, and the two texts of 2.2.4 were not compared with each other.

### 2.2.4: one large prompt with the final text

A 3D museum of flight with eight halls, forged once: 2,777 words, six sessions and a spare, four of them
teams. One fresh reader took it as the lead that receives it. The first look was one session's job, every
part had the user's words and its own "Great when", and nothing contradicted enough to stop the run. One
gap was real: the teams were told they could start on a thin core that lacked pieces they needed. The
guide now says that such pieces stand in the waiting part's row and are built first, what of a common look
is shared, and that the first look opens a brief. Those three sentences are not tested, and nobody ran
the prompt.

### 2.2.4: what was not done

- **No real build has been compared yet,** and the first large one with 2.2.4 is still ahead. A full
  comparison with more asks and several forges each has not been done either.
- The examples in `examples/` have not been run by an agent.
- The checks look for words near each other. They notice when the goal goes missing, not when a passage
  about it is dull.
- No Codex, Cursor or terminal run, and no test of when the skill starts by itself.
