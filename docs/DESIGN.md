# Design: why Prompt Forge works the way it does

This document records the reasoning behind versions 1.1, 2.1, 2.2, 2.2.2, 2.2.3 and 2.2.4: what was wrong with
version 1.0, what the current documentation says about how agents behave, the principles that
follow, and every design decision with the alternatives that were rejected. Version 2.1 added one
decision, [D21](#d21-running-the-prompt-from-here-left-to-run-or-watched), and amended D01, D10,
D14, D18 and D20. Version 2.2 added [D22](#d22-several-sessions-under-a-chairman) and amended D01,
D05, D14 and D18. Version 2.2.2 came from six real runs. It added
[D23](#d23-waiting-is-designed-out) to [D26](#d26-the-joints-come-early) and amended D05, D18, D20
and D22. Version 2.2.3 came from the first runs of its prompts. It added
[D27](#d27-the-machine-decides-too) to [D29](#d29-teams-a-third-level) and amended D20, D22 and D24. Version 2.2.4 added
[D30](#d30-limits-come-from-the-user) and [D31](#d31-the-goal-comes-first), and amended D02 to D05, D22,
D24 and D27 to D29. It is written for the owner, for anyone who wants to change the skill, and for
future Claude sessions that are asked to build the next version.

Source numbers such as (S2) refer to [SOURCES.md](SOURCES.md). The step-by-step account of how the
work was done is in [BUILD-HISTORY.md](BUILD-HISTORY.md).

**Contents**

1. [The problem the skill solves](#1-the-problem-the-skill-solves)
2. [What version 1.0 was](#2-what-version-10-was)
3. [What went wrong with version 1.0](#3-what-went-wrong-with-version-10)
4. [What the documentation says about current agents](#4-what-the-documentation-says-about-current-agents)
5. [Principles](#5-principles)
6. [Decisions](#6-decisions)
7. [Considered and rejected](#7-considered-and-rejected)
8. [Known limits](#8-known-limits)
9. [How to challenge a decision](#9-how-to-challenge-a-decision)

---

## 1. The problem the skill solves

A person has a rough idea and an autonomous agent that could carry it out. Between the two sits
the prompt. A prompt that is too thin gets a plausible half-result with no proof that it works. A
prompt that is too heavy gets a result buried under features, files and verification that nobody
asked for, at many times the cost.

Prompt Forge exists to write the prompt that sits between those failures: the smallest one that
still gets the result proven.

## 2. What version 1.0 was

Version 1.0 produced "build prompts" for software projects. Its description excluded any prompt
that was not about building software.

| Aspect | Version 1.0 |
|---|---|
| Method | Three moves: Understand, Forge, Deliver |
| Files | `SKILL.md`, plus `references/anatomy.md` and `references/example.md`, which the skill told Claude to read before every forge |
| Size loaded per forge | 4,933 words across 496 lines |
| Structure of every prompt | A "non-negotiable spine" of four elements at every size: a mission and autonomy frame, a Definition of Done restated as a live checklist, a build loop with test-first, and stop conditions with a final report |
| Section palette | 15 numbered sections (0 to 14) in `anatomy.md` |
| Sizes | Small, Medium, Large. Small was described as "one or two pages". |
| Sub-agents | An independent verifier sub-agent, presented as the most valuable reliability component and mentioned eight times across the three files |
| Loops | One: the build loop, ending on "repeated no-progress" |

The complete version 1.0 is kept in [`archive/v1.0/`](../archive/v1.0/README.md).

## 3. What went wrong with version 1.0

The owner asked for this version with three observations: the skill has limitations, it sometimes
overdoes things, and it does not use sub-agents or loops when they are needed. The audit confirmed
all three and found the causes in the text of the skill.

### 3.1 Evidence in the files

- **The framing pushed towards the maximum.** The description promised the "single best possible"
  prompt. The body spoke of the "most advanced techniques", of a "non-negotiable spine", and said
  "Your job is to make skipping impossible."
- **The smallest size was not small.** A one-file script still got "one or two pages".
- **The skill already said "right-size it".** The instruction was there and did not work, because
  nothing made it checkable. There was no budget, and no rule that tied a deliverable to the ask.
- **Its own worked example overbuilt.** The brief was a command-line tool that organises a folder
  by type and date, in Python, that never loses a file. The example prompt was 519 words in eight
  numbered sections. It added a dry-run mode, an undo command, a JSON-lines move log, lint and
  type-check gates, a README, test-first rules, a restated checklist and an independent check. The
  brief asked for none of them.
- **Reading the heavy material was compulsory.** "Read it now" loaded the full 15-section palette
  and a "gold standard" example before every forge, including forges for trivial asks. A writer
  who has just read a complete palette tends to use it.
- **Sub-agents had one role.** They appeared as a verifier, and once as a passing suggestion for
  investigating many files. Nothing said when delegation pays off, how to brief a sub-agent, what
  it costs, or what to do without one.
- **There was one loop, with a vague exit.** "Repeated no-progress" has no number. There was no
  loop for refining quality, for working through many items, for covering a research field, for
  work that outlasts a session, or for recurring jobs.
- **Product details were part of the method.** The text named a specific to-do tool, a settings
  file with a stop hook, and model aliases. Details like these age quickly.

### 3.2 Evidence from real use

Five earlier uses of version 1.0 were reviewed. They are described here without personal detail.

| The ask | What version 1.0 produced | The problem |
|---|---|---|
| Map every supplier of tools and workshop machines in a city | Claude had to say that the skill was built for software prompts and adapt its method by hand | The skill's own description put the ask out of scope |
| A travel-planning question sent under the skill's name | Plain research; the skill added nothing | No route for an ask that is not a request for a prompt |
| A printable mechanical adapter | A build prompt with a verifier sub-agent, a parameter table, ordered slices and a two-stage flow for physical measurements | Sound ideas, such as having the user measure before the design is final, but heavy by default |
| A skill that turns an assignment brief into a document | A full folder structure, seven checker scripts and a nine-phase workflow. The owner rejected it and asked for a rebuild around "paste the brief, get the document". | Scope inflation: the forger designed a system when the ask was a simple flow |
| A to-scale 2D site plan from a rough sketch | A prompt of about 2,000 words that required a JSON source of truth, tests for ten rules, a DXF export, and PDF, SVG and PNG renders. The forging session also worked out much of the layout itself before writing the prompt. | The ask was one drawing. Extras became deliverables, and the forger did the project in order to describe it. |

### 3.3 Root causes

| Symptom | Cause in version 1.0 | Answer in version 1.1 |
|---|---|---|
| Prompts too long for small asks | A fixed four-part spine at every size; the smallest size was one or two pages | Four sizes with word ceilings, starting at a paragraph ([D03](#d03-four-sizes-with-word-ceilings), [D04](#d04-a-three-part-spine)) |
| Deliverables nobody asked for | Nothing tied a deliverable to the ask | The scope ledger ([D02](#d02-the-scope-ledger)) |
| Agents over-build and over-verify | Verification stacked on verification; wording tuned for models that needed pushing | One check, one optional review, calm tone ([D05](#d05-a-check-not-a-pile-of-verification), [D11](#d11-calm-wording-and-scoped-rules)) |
| Heavy output whatever the ask | Compulsory reading of the full palette | One file with no compulsory extras ([D01](#d01-one-self-contained-file)) |
| No delegation | Sub-agents framed only as a verifier | Four tests and a six-part block ([D07](#d07-sub-agents-on-purpose)) |
| Loops that stop early or never stop | One loop kind, an exit with no number, no state | Six kinds, four required parts ([D06](#d06-six-loops-four-parts-each)) |
| Non-software asks not served | The description excluded them | Six task types ([D09](#d09-task-types-beyond-software)) |
| Advice that ages | Product details inside the method | Capability-first wording, dated agent notes ([D08](#d08-capability-first-commands-second)) |
| The result was wanted, a prompt was delivered | No routing | The Route step ([D10](#d10-route-first-prompt-or-result)) |

## 4. What the documentation says about current agents

The design leans on what Anthropic, Cursor and OpenAI publish about their own agents. Each finding
below is paraphrased; the pages are listed in [SOURCES.md](SOURCES.md) with the date they were
read.

| Finding | Source | What it changed |
|---|---|---|
| Recent models respond strongly to the prompt, so forceful wording that older models needed now causes over-application. Words like "never" are taken as absolute. | S1, S3 | Calm tone and scoped rules ([D11](#d11-calm-wording-and-scoped-rules)) |
| Left alone, recent models add files, abstractions and flexibility that were not requested. The recommended counter is an explicit instruction to keep to the request. | S1 | The "build only what's listed" line in every prompt ([D04](#d04-a-three-part-spine)) |
| For the newest Opus-class models, instructions such as "add a final verification step" or "verify with a sub-agent" cause wasted effort and should be removed. The models work best when given the whole specification up front and left to run. | S2 | Give a check and let the agent work; give the full specification at the start ([D05](#d05-a-check-not-a-pile-of-verification)) |
| The same guidance suggests telling the model to deliver what was asked at the scope intended, and to raise a better idea in a sentence without acting on it. | S2 | "Mention other ideas at the end instead of building them" |
| Models can delegate too much or too little. The advice is to say when delegation is worth it, when it is not, what it costs, and how to brief a sub-agent. | S1, S2, S3 | The four tests and the delegation block ([D07](#d07-sub-agents-on-purpose)) |
| A sub-agent receives its task message and not the conversation. It returns a summary, and it spends its own tokens. | S4, S13 | The brief, the return and the merge parts of the delegation block |
| Codex spawns sub-agents when it is asked to. | S14 | Delegation is always written out explicitly |
| A single agent often does better than a multi-agent design on quality, cost and speed, and a design should start from the simplest pattern that could work. | S12 | One context is the default; delegation has to pass a test |
| A loop needs a stop condition that can be verified and an explicit cap, and the simplest mechanism that fits should be chosen. | S11, S6 | The four parts every loop names ([D06](#d06-six-loops-four-parts-each)) |
| The `/goal` evaluator judges the condition from the conversation alone. It does not run commands or read files. | S7 | Prompts ask for output to be shown; goal lines are written as a measurable end state with a way out |
| For long work: structured state in files, free-form progress notes, and git as the checkpoint. | S1 | The state part of the long-run loop |
| Giving the agent a check it can run is the most valuable thing a prompt can contain. | S9 | The done-list carries most of the weight ([D05](#d05-a-check-not-a-pile-of-verification)) |
| A reviewer that is asked to find gaps usually reports some, and chasing all of them leads to over-engineering. | S9 | The narrow reviewer brief |
| After a long session is compacted, Claude Code keeps roughly the first 5,000 tokens of each invoked skill. | S10 | The order of the file ([D18](#d18-the-order-of-the-file)) |
| An uploaded skill may carry only a short list of keys at the top of `SKILL.md`. | S10 | The version lives under `metadata` ([D20](#d20-the-version-number)) |

## 5. Principles

1. **The goal comes first, and everything serves it.** The agent thinks most about what the prompt
   talks about most, so that has to be what the user wants and how good it could be (since 2.2.4,
   [D31](#d31-the-goal-comes-first)).
2. **No longer than the job needs.** Every sentence in a prompt is work the agent will do.
3. **Nothing goes in without an owner in the ask.** A deliverable or a check has to trace to
   something the user said, or to something that request cannot succeed without.
4. **A check beats an instruction.** Agents steer by what they can run. A rule becomes real when
   it is a check.
5. **Loops and sub-agents have a price.** They are used on purpose, and each comes with its exit,
   its cap, its brief and its fallback.
6. **Explain, do not shout.** A reason lets the agent make the small decisions itself. Capitals
   and absolutes make it over-apply.
7. **Capability first, commands second.** The prompt says what to do in plain words that work in
   any agent. Product commands are optional extras in the run notes.
8. **The method in one file.** `SKILL.md` has to work alone, because a chat review card can replace
   only that file.

## 6. Decisions

Each decision gives the context, what was decided, what else was considered, and what it costs.

### D01 One self-contained file

**Context.** Version 1.0 was three files, and reading two of them was compulsory. In the Claude
apps a skill is updated from a chat through a review card, and that card can replace `SKILL.md`
only.

**Decision.** Everything the skill needs is in `SKILL.md`. The text retires the version 1.0
reference files by name, so a copy that still has them does not load them.

**Considered.** Keeping reference files and using progressive disclosure, which is the usual
advice for skills: a short main file that points to detail on demand. It was rejected for two
reasons. Reference files cannot be updated through the card, so they would drift out of date. And
compulsory reading of a large palette was itself a cause of the overbuilding.

**Cost.** The file is long: 438 lines and an estimated 6,300 tokens at the 1.1 release. The order
of the file ([D18](#d18-the-order-of-the-file)) and the use of tables keep it usable.

**Revisit when** skills can be updated with several files from a chat, or the file approaches 500
lines.

**Since 2.1.** The file is at 495 lines, close to that limit. It stays one file: the run step is
short, and D18's rule to cut before adding now limits growth. The next large addition should come
with a cut, or with a decision to split the file.

**Since 2.2.** The file was nearly full, one of the two reasons to revisit. The other is half true:
a session in the desktop app can now save a skill with several files to the user's account, while
the chat card still replaces only `SKILL.md`. So the chairman's guidance
([D22](#d22-several-sessions-under-a-chairman)) is a second file, `references/chairman.md`. The
method still sits whole in `SKILL.md`, and nothing was moved out of it. The new file is read only
when a job is split across several sessions, so it adds no weight to other forges, and a copy
updated through the chat card, which lacks the file, says so and forges for one session.

### D02 The scope ledger

**Context.** Version 1.0 told the writer to right-size. That did not prevent a request for one
drawing from becoming a package with five export formats.

**Decision.** Before writing, sort everything into Asked, Needed and Extras. Only Asked and Needed
go into the prompt. Needed entries carry their reason, and the test is strict: if the Asked items
would succeed without it, it is not Needed. The best two or three Extras are offered after the
prompt, a line each.

**Considered.** A stronger exhortation to stay small, which is what version 1.0 already had. A
hard limit on the number of deliverables, which is arbitrary. The ledger was chosen because it
turns "do not overbuild" into something that can be checked: every deliverable and every check
must have an entry.

**Cost.** A useful extra now waits for the user to ask. That is intended. Offering it in a line
costs the user one word; building it unasked can cost hours.

**Since 2.2.4** Needed is what an Asked item can't do without, in its smallest form. It also covers what
keeps the people using the result safe. A feature that only the picture of great asks for is an Extra, and an Extra that is paid
or permanent but would clearly make the result better becomes a question instead of a line under Left
out. See [D31](#d31-the-goal-comes-first).

### D03 Four sizes with word ceilings

**Context.** Version 1.0 had three sizes and the smallest was one or two pages.

**Decision.** Micro, Small, Medium and Large, with ceilings of 150, 350, 800 and 1,600 instruction
words. The smallest size that fits is used, and between two sizes the smaller wins. Data and
specifications supplied by the user do not count. A prompt may exceed its ceiling only when the
writer can name the failure each extra block prevents. The user can name a size.

**Considered.** A single hard limit, rejected because large tasks need room. No numbers, rejected
because that is what version 1.0 did. Counting everything including user data, rejected because it
would push the writer to drop the user's own specification.

**Where the numbers come from.** They are judgment calls, checked against six prompts: the two
complete examples inside the skill (95 and 235 words) and the four dry runs. Among the dry runs, a
tiny script came to 97 words, a file organiser to 293, a research sweep to 554 and an unattended
app build to 768. Each sat inside its size with room to spare, except the app build, which is close
to the Medium ceiling. The numbers have not been tuned on a larger set. See
[Known limits](#8-known-limits).

**Since 2.2.4** the numbers say what a job of that size usually needs, and there are no ceilings. Seven of
eight one-session Large prompts had come out within ten words of 1,600, whatever the job: writers
filled and trimmed to the number. See [D31](#d31-the-goal-comes-first).

**How words are counted.** Every count in this repository splits the text on whitespace, so a
free-standing dash, bullet or heading mark counts as a word. The figures are therefore slightly
generous, and they are consistent with each other because the checks use the same counter.

### D04 A three-part spine

**Context.** Version 1.0 required four heavy elements in every prompt, including a restated
checklist and a test-first build loop.

**Decision.** Every prompt has three things, in as few words as its size allows: a Goal with the
reason behind it, a Done-when list with evidence to show, and Boundaries. Everything else is added
only when it applies: context, ordered requirements, milestones, loop and delegation blocks, honest
limits, and a closing report.

**Considered.** Keeping the four-part spine and shrinking each part. It was rejected because the
parts themselves, not their length, made small prompts heavy. A paragraph cannot carry a restated
checklist and a test-first loop.

**Why the reason is part of the Goal.** An agent that knows what the result is for makes the many
small decisions itself, and makes them well.

**Since 2.2.4** the third part is "Your call", the room the agent has to make the result great, in
place of a list of what is out of scope. See [D31](#d31-the-goal-comes-first).

### D05 A check, not a pile of verification

**Context.** Version 1.0 stacked several layers: test-first, pasted output for every step, a
verifier sub-agent and a stop hook. Current guidance says this now causes over-verification
(S2), while a single check the agent can run remains the most valuable thing a prompt can hold
(S9).

**Decision.** The done-list carries the weight. Each item is something the agent can run or look
at and then show, and each belongs to a ledger entry. Rules that must always hold become checks.
The prompt does not add "double-check" or "verify again". An independent review appears only in
Large prompts, or at any size where a wrong result is costly, and there is exactly one, at the
end. The reviewer gets the done-list and the result, and reports only gaps that break correctness
or a stated requirement.

**Considered.** A verifier for every non-trivial prompt, as in version 1.0. No review at all,
rejected because some results are expensive to get wrong: a data import, money, safety, a part
that will be manufactured.

**Cost.** A Small or Medium prompt relies on the agent running its own checks and reporting them
truthfully. The requirement to show the output is the safeguard.

**Since 2.2** there can be more than one. When everything else stands on one core, a review comes
right after that core, because a wrong rule found at the end has already been built upon. Under a
chairman every part is reviewed before it is merged, because the chairman's own reading is not
enough: in the run behind [D22](#d22-several-sessions-under-a-chairman), reviewers found over twenty
real faults in parts whose tests were green, some in code the lead had just read and called good.

**Since 2.2.2** the review no longer comes at the very end. It comes after the quick checks and
before the slow ones, so the slow ones run once, on reviewed work. See
[D23](#d23-waiting-is-designed-out).

**Since 2.2.4** the amount of checking follows what a mistake would cost, a reviewer also names the one
change that would improve the result most, and a chairman reviews by that measure too: a part seen at a
glance is tried, a part where a fault is costly gets a fresh reader. See
[D31](#d31-the-goal-comes-first).

### D06 Six loops, four parts each

**Context.** One loop kind could not describe a design that improves by iteration, a research
sweep, a queue of items, a multi-day build or a recurring job. And a loop with no numbers either
stops early or never stops.

**Decision.** Six kinds: fix, refine, queue, coverage, long-run and watch. Every loop written into
a prompt names its check, its exit, its cap and, for anything long, where its state lives. The
default cap for a fix loop is: the same failure twice means a change of approach, and three
approaches mean stop and report what is still failing with the real output. A task with a single
pass gets no loop.

**Considered.** A general "keep going until done" instruction, rejected because it is the vague
exit again. Relying on product commands such as `/goal` alone, rejected because they exist in one
agent and are typed by the user, so they cannot be part of a pasted prompt. The loops are written
in plain words so they work anywhere, and the commands are offered as optional reinforcement.

**Why the change-approach rule.** Repeating a fix that has already failed twice fills the context
with failed attempts. The guidance for people is the same: after two failed corrections, start
again with a better approach (S9).

### D07 Sub-agents on purpose

**Context.** Sub-agents give parallel work and a clean context, and they cost tokens, start
without context and return a summary that loses detail. Some agents delegate too readily and some
only when asked (S2, S3, S14).

**Decision.** Delegation has to pass one of four tests: parallel tracks, heavy reading, fresh eyes
or fan-out. When it does, the prompt writes a block with six parts: the split, the brief, the
return, the run, the merge and the fallback. The default is at most four at once and one level
deep. When it does not, the prompt leaves delegation out (until 2.2.4 a small job also got a
line telling the agent to work directly). If the user
asks for sub-agents outright, they are included and the cost is flagged.

**Considered.** Leaving delegation to the agent, rejected because behaviour differs between agents
and because agents split work better when told how. Mandatory delegation for anything large,
rejected because a single context often does better (S12). Nested teams, rejected for cost and
because one level is enough for every case reviewed.

**Why the fallback is always written.** The prompt may be pasted into an agent that cannot spawn
sub-agents. Without the fallback it would stall or improvise.

**A change made during the build.** The first draft required three or more chunks for the
parallel-tracks test. One of the skill's own examples then delegated two tracks, which
contradicted the rule. The rule was changed to two or more sizeable chunks, because size and
independence matter more than the count.

### D08 Capability first, commands second

**Context.** Version 1.0 named specific tools inside its method. Agent products change every few
weeks.

**Decision.** Prompts are written in terms of what the agent can do: run code, browse, spawn
sub-agents, keep going unattended. Product commands are confined to one section, "Agent notes",
which carries the date it was checked. A command is offered only in the run notes, as an optional
extra, and is left out when there is doubt that it exists. Since 2.2 the chairman's tool notes
are in section 5 of `chairman.md`, dated the same way.

**Considered.** A separate variant of the prompt for each agent, rejected as three times the
maintenance for little gain. No commands at all, rejected because `/goal` and similar are useful
for unattended runs.

### D09 Task types beyond software

**Context.** Most of the real uses reviewed were not software builds.

**Decision.** One table maps six kinds of task to their proof of done, their usual loop, and where
sub-agents pay off: software, research and sourcing, design and CAD, documents and skills, data,
and recurring automation.

**Considered.** A separate skill for each kind, rejected because the method is the same and the
difference fits in one table row.

### D10 Route first: prompt or result

**Context.** Two of the five reviewed uses were asks for the thing itself, sent under the skill's
name. One received a 2,000-word prompt when the user wanted a drawing.

**Decision.** The first step settles whether the user wants a prompt or the result. When the ask
names the thing itself and the session could produce it, the skill asks once. If nobody can
answer, it delivers the prompt and offers to run it. When the work is done in the session, the
same brief is written as the plan and carried out under the same rules.

**Considered.** Always delivering a prompt, which repeats the observed failure. Deciding silently,
rejected because the owner prefers a confirmation to a silent assumption.

**Cost.** One extra question in ambiguous cases. Saying "a prompt to…" or "do it here" avoids it.

**Since 2.1.** Where the session can start one, "offer to run it" takes the form of the run offer
of [D21](#d21-running-the-prompt-from-here-left-to-run-or-watched). It comes after the prompt is
delivered, and nothing starts without the user's word.

### D11 Calm wording and scoped rules

**Context.** Recent models over-apply forceful wording, and they treat absolutes as absolute (S1,
S3).

**Decision.** Prompts are written in the second person, plainly, with the reason attached to
anything demanding. Scoped rules replace blanket bans: "ask before deleting or overwriting
anything outside the project folder" in place of a list of things never to do. Stop-and-ask
conditions are few and specific. The skill file is written the same way, and a check fails if a
shouted mandate appears in it.

**Considered.** Keeping emphasis for the truly critical rules. Where a rule is truly absolute,
such as never overwriting a user's file, the word "never" is still used. It is used rarely so that
it keeps its meaning.

### D12 Questions, assumptions and named inputs

**Context.** Version 1.0 listed twelve dimensions to gather. The owner prefers that nothing is
assumed silently, and also prefers not to be questioned when it is not needed.

**Decision.** A question is asked only when the answer would change what gets built, with at most
three in one batch and normally none for Micro or Small prompts. Anything the skill settles that
changes the result is listed as an assumption. Values that only the user has, such as measurements
and credentials, become named inputs that the agent asks for and does not invent. Real secrets
stay out of the prompt.

**Considered.** A fixed interview, rejected as friction. No questions at all, rejected because
some answers change the whole build.

### D13 The forge tests its own draft

**Context.** Version 1.0 ended with "read it once with fresh eyes". The author of a text reads
what they meant, not what they wrote.

**Decision.** For Medium and Large prompts the skill reads the draft as the receiving agent, from
the text alone, with five questions: what would you deliver, what is ambiguous or missing, what
looks unnecessary, what are your first three actions, and when would you stop. For a Large prompt,
or one that will run unattended for hours, it gives the same questions and only the prompt text to
a fresh sub-agent when it can spawn one. There are at most two rounds.

This is the skill using a sub-agent and a loop in its own process, with the same discipline it
asks of the prompts it writes: a check, an exit and a cap.

**Evidence that it works.** During the build, the self-read of a Medium draft caught two problems:
a documentation check that nobody had requested, and a requirement the agent could not have met
without guessing. That result is why the self-read applies to Medium prompts and not only to Large
ones. See [BUILD-HISTORY.md](BUILD-HISTORY.md#step-5-dry-runs).

**Cost.** One sub-agent for the largest prompts. Micro and Small prompts skip the step.

### D14 A fixed delivery format

**Decision.** One line, the prompt in a single copyable block, run notes of at most five lines,
then up to three assumptions and up to three left-out extras. Nothing more.

Since 2.1 there is a fifth part, and it is conditional: one line offering to run the prompt in a new
session ([D21](#d21-running-the-prompt-from-here-left-to-run-or-watched)). It appears only where the
session can start one, and only when the user has not already said how to run the prompt. Since 2.2,
a prompt written for several sessions is offered as led by this session.

**Why.** Earlier answers arrived with long explanations and menus of variants. The caps apply the
skill's own rule to its own output. The copyable block matters on a phone, where plain text has no
copy button.

### D15 Repairing an existing prompt

**Decision.** Diagnose what is missing and what is too much, change as little as solves it, and
return the revised prompt with three lines on what changed. A table maps eight symptoms (seven
before 2.2) to their usual cause and fix.

**Why a table.** The owner's complaints about version 1.0 were symptoms of this kind: it overbuilt,
and it did not delegate. The same table that fixes other people's prompts is a checklist for this
skill's own output.

### D16 Examples inside the skill

**Decision.** Four short examples: a complete Micro prompt, a complete Small prompt, and two "How
to work" blocks that show a loop and delegation written out. The two complete prompts show the ask
that produced them.

**Why the ask is shown.** The first draft of the Micro example included a dry-run flag with no ask
shown. It looked as though dry-run modes were standard, which is exactly the kind of extra the
ledger is meant to stop. Showing the ask makes it visible that every item in the prompt traces to
it.

**Why they are generic.** Examples steer strongly. Examples taken from one person's projects would
pull every later prompt towards those projects.

**Since 2.2.4** three examples are whole: Micro, Small and Medium. The fourth is a "How to work" block for
research, with parallel tracks and a coverage loop. The block for a larger build made way for the Medium
one, a booking page for a street's shared cargo bike. A block of procedure can't show the goal steering
anything. The whole prompt shows each promise coming back in Done when, in its own words, and
requirements of a line each.

### D17 What was removed from version 1.0

| Removed | Why |
|---|---|
| Compulsory reading of the palette and the example | It primed heavy output on every forge |
| The four-part spine at every size | It made small prompts large |
| A project harness by default: memory file, settings, hooks, custom agents, project skills | Needed only for work that spans sessions, or on request |
| Test-first as a default | Kept only where the logic is not trivial and a test is the natural check |
| A named to-do tool, model aliases, swapping in the run date | Product details that age; the date is given only when recency matters |
| A closing offer of variants and tailoring | Replaced by the user naming a size or an extra |
| A "kickoff line" telling the agent where to start | Agents do not need it |

Nothing that protected the user was removed. Reading prior material first, honest limits when the
build and deploy environments differ, treating outside content as data, working on a copy of real
data, and the honest closing report are all still in the skill.

### D18 The order of the file

**Context.** Claude Code keeps roughly the first 5,000 tokens of an invoked skill once a long
session has been compacted (S10).

**Decision.** The method comes first: Route, Scope, Size, Shape and Write ended at an estimated
4,500 tokens in 1.1, and end at about 4,880 in 2.1. The agent notes, the repair table and the
examples follow. If the tail is dropped after compaction, the method survives. A check enforces the
order and the estimate.

**In 2.1.** The run step's launch and watch rules sit at the end of the method, because the
watching session is the one most likely to compact, and they have to survive. The desktop-app
details are in the agent notes, and the run offer names them as its route, so a compacted session
makes no offer instead of improvising one. To make room, the maintainers' pointer moved from the
version paragraph near the top to the end of the file. About 120 tokens are left. The next addition
to the method should come with a cut.

**In 2.2.** It did. The chairman's test and pointer (about 200 tokens) went into step 4, and as much
was cut elsewhere: repeated reasons, two calibration examples the table already covers, and asides.
The method ends at about 4,999 tokens and the file at 499 lines, so there is no room left.

**In 2.2.2.** The new rules were paid for in full: the file has as many words as in 2.2, and the
method is a few tokens shorter. What went were reasons behind a rule, repeats and asides; the
[changelog](../CHANGELOG.md) lists them. The word count is now a limit too, because lines and tokens
alone let text get denser unseen.

### D19 The description and its triggers

**Decision.** The description names what the skill makes, the kinds of task, the phrases that
should trigger it, the repair use, and what should not trigger it. It includes "prompt fort",
because dictation writes the name that way.

**Considered.** A short description, rejected because the description is what decides whether the
skill is used, and Claude tends to under-use skills. A plain request to do a task is excluded so
the skill does not appear where no prompt is wanted.

**Not yet done.** The trigger accuracy has not been measured. See [Known limits](#8-known-limits).

### D20 The version number

**Decision (1.1).** The rebuild was numbered 1.1. The owner asked for that number in place of 2. It
fits: the name, the purpose and the way the skill is invoked are unchanged, and a 2.0 was then
reserved for a change of method. The number is stored in `VERSION`, under `metadata.version` at the
top of `SKILL.md`, and in the version paragraph near the top of the skill text.

**Why three places.** The review card keeps only the name and description from the top of the
file, so the number in the body is the one that survives every install route. The `metadata` entry
is the standard place and survives a zip upload. A check keeps the three in step.

**Version 2.1.** The owner asked for 2.1 for the release that added the run step. By the table in
[MAINTAINING.md](MAINTAINING.md#version-numbers), a behaviour change inside the same method would
be 1.2. The owner's number reflects that the skill now does more than write a prompt: it can start
the run and supervise it. There is no 2.0. The check that guards against leftover "v2" labels from
the 1.1 build now accepts real numbers such as 2.1.

**Version 2.2.2.** The owner asked for 2.2.2 for the release that followed the study of six real
runs. It adds rules inside the same method, so the table would have called it 2.3. There is no
2.2.1.

**Version 2.2.3.** Again rules inside the same method, which the table would call 2.3. The owner
asked for 2.2.3.

**Version 2.2.4.** The owner asked for 2.2.4 and calls it a beta.

### D21 Running the prompt from here: left to run or watched

**Context.** In December 2026 a user asked the skill, in the Claude desktop app, for a Large prompt
to fix, build and deploy a home-assistant agent. Once the prompt was delivered, they wrote in a
separate message: run it in a new session, and check on that session and tell me how it goes. The
skill had no step for this, so the forging session improvised. It started a separate session with
the prompt as its brief, in a fresh context, in the same folder and permission mode. It appended a
line telling the session to keep going until the done-list held, in place of a `/goal` line only the
user could type. It checked once that the session was running and promised to report when it
stopped. The owner then asked for this to become part of the skill, with two choices: run the
prompt as a new session, or run it as a new session that the forging session checks on and reports
progress from.

**Decision.** The delivery gets a fifth part, and the method gets two short paragraphs after it.

- **Where.** At the end of Deliver, and after a repaired prompt too. Not as a question at Route and
  not as a sixth step: the user sees the prompt, its assumptions and Left out before anything runs,
  and can change them first. Route's "do it here" stays for asks that name the thing itself.
- **When.** Only where this session can start a session the user can open, by a route the agent
  notes describe, in the agent and folder the run notes name (this folder only when the work
  belongs in it), and only if the user has not already said how to run it. Naming the route makes
  the rule fail closed: a session that has lost its agent notes to compaction makes no offer
  instead of improvising one. It is one line that names the folder and the permission mode and
  costs nothing to ignore; in the desktop app it can be the closing question with two buttons.
  Nothing starts without the user's word, which may already be in the first message.
- **Launch.** A fresh session with the prompt exactly as delivered and its attachments, never the
  forging conversation, whose Left-out extras would come back as work. Nothing is appended to the
  prompt: what runs is what the user saw and what the Test step checked. The only other text sent
  is a short background with the goal, a note that the prompt is complete and the paths of attached
  files. The user is told where it runs, in which permission mode, and that its approvals wait for
  them there. A `/goal` line stays the user's to type only when the run is left alone: turns it
  starts do not reach the watcher, whose nudges do the same job.
- **Watching** is a loop with the four parts of D06, named in plain words rather than repeated as
  labels. Its check is the done-list against what the session ran and showed: the report is a
  claim, an item is marked shown only when the watcher saw all of it, in the command's output or in
  a file or diff it read itself, because a transcript that shows an edit being made does not show
  that the edit is right, and the result or diff is looked at once before the run is called done.
  Its exit is the done-list holding, or the user saying stop. Its cap is two nudges without
  progress, never past an ask-first item, the prompt's own cap, or anything the user told the
  session directly. Its reports lead with the verdict and, while the session runs, what it is
  working on, because a tally of end-state checks says little about progress on a long run. Its
  state is those replies, so no file is written; after a compaction the watcher re-reads the prompt
  at the start of the session's transcript, because it must mark against the exact done-list. It
  looks only when the session stops or the user asks, because polling only spends tokens.
- **Relay.** Questions the prompt does not answer, every approval and any failure go to the user.
  Their answers go back in their own words, except at a prompt the session is waiting on, an
  approval or a question. A message is delivered only at the session's next tool round, so it
  cannot answer one, and the user is sent to the session. The app does not report turns the user
  drives there, so when the watcher sends the user to type something, such as a secret, it
  subscribes once to hear when that turn ends. It does so after the user says they have sent it,
  because a subscription made while the session is idle sends its notice at once. A failed run is
  restarted only on their word, because a rerun repeats its actions.
- **Scope.** The watcher does none of the session's work, since two sessions editing one folder
  collide, and adds nothing the prompt left out unless the user asks.
- **Capability first** (D08). The method speaks of "a session the user can open". The desktop
  app's tool names, how it wakes the forging session, and what to do where no session can be
  started are in the agent notes, with their date.

**Considered.** Forking the forging conversation into the new session; appending the keep-going
line, as the case did; sending `/goal` into the session as a message; checking on a timer; the
app's own offer card; a menu of run choices after every forge; asking at Route; a sub-agent as the
runner; a state file; rerunning the session's checks; relay-only watching; starting a terminal
background session; asking the session to message back at milestones. Section 7 says why each was
turned down.

**Evidence.** Three competing designs were written by independent sub-agents, scored by two judges
with different lenses, and merged by a synthesizer. The result was acted out by fresh agents from
the skill text alone, in five rounds of scenarios, with reviews for facts, principles, fit to the
owner's request and documentation consistency between them. Most rounds changed the text. See
[BUILD-HISTORY.md](BUILD-HISTORY.md#version-21-the-run-step). It has not yet been tried in a real
watched run under its final wording.

**Cost.** About 380 tokens of method (from about 4,500 to about 4,880) and 57 lines (438 to 495).
A watched run spends tokens in the forging session each time it looks.

### D22 Several sessions under a chairman

**Context.** In December 2026 the owner had a large application rebuilt by one session that directed
13 others and built nothing itself, and asked for that to become a way Prompt Forge can run a
prompt: several sessions and one chairman, for better work first and faster work second. The run
was offered as an example of what was meant, not as the design. So it was studied for what helped
and what cost time (S26), and each finding was handed to a second reader to refute.

What the run showed:

| Seen | What the design does with it |
|---|---|
| Independent review plus a refuter took about five minutes a time and found about 26 distinct real faults in five parts whose tests were green, after the lead had read part of that code and called it good | Every part is reviewed by someone who didn't build it, before it is merged |
| Two parts, green alone, failed when their real versions ran together | A join test of each real pair, awkward orders included |
| The lead's own reading caught what crossed parts: two meanings of "stop", a privacy gap in reused code | The chairman reads for the seams while the reviewers read the part |
| The app told the lead nothing until every session had stopped: a part done in 11 minutes waited 49 | Sessions message the chairman themselves; it acts on each one as it comes |
| New sessions were refused in turns the user had not begun: four ready parts waited 51 minutes | One card at the start asks for everything; all sessions, spares included, are opened in that turn; later parts stand by for their brief |
| At each later wave, and again for repairs, the user had to type a line such as "start the repairs session". The owner named this the one major flaw of the run | After the card the chairman may not ask the user to type, confirm or start anything; late work goes to a spare or a finished session |
| A correction sent to a busy session arrived after the mistake was made | Briefs and shared rules are checked before anything starts; messages are written to survive being read late |
| A test count per suite exposed 103 tests that had been silently skipped | Counts are noted before the start and compared after each merge |
| The lead's context was compacted five times without a decision being lost | Plan, rules, board and briefs are files on the job's own branch |

**Decision.**

- **When.** Three conditions, all needed: Large with three or more parts too big to be a milestone
  of one session; at least three that can run at the same time, each with its own files and check;
  what they exchange can be written down first. Otherwise one session is better and faster. An
  outright request overrides this, with the cost named. The second condition was tightened after a
  test: the first wording split a lending system whose parts nearly all waited for one small core,
  and a blind judge found the one-session prompt better and probably faster.
- **Who leads.** The session that forged the prompt, on the user's word. It saves the prompt
  unchanged and follows it. This turns D21's "do none of its work" into the chairman's own rule: it
  plans, reviews and merges, and builds nothing, because nobody would check what it built.
- **One card, then nothing.** The chairman looks for a few minutes, then asks once for every
  permission and decision until the end, before the long planning, so the user can leave early. What
  the card missed is decided carefully and reported; a step that can't be undone, costs money or
  reaches outside the project is left undone, never assumed. The permission mode is named in the
  offer and stays the user's to change. The same rule, in a sentence, now holds for every long
  prompt.
- **What is written.** A Large prompt whose "How to work" is the chairman block. It can still be
  pasted anywhere: an agent that cannot open sessions uses sub-agents under the same rules, or goes
  one part at a time.
- **Order by need, not by rounds.** A part starts when what it needs is merged, whatever else is
  running. A part that others build on delivers a thin working version first. An earlier wording let
  everyone start on stand-ins made from the written interface; nobody owned them, and they proved
  little.
- **The chairman block doesn't count toward the word ceiling.** When it did, it pushed requirements
  out of the prompt, and both judges named the missing ones as the chairman prompt's weak spot.
- **What is promised.** Better checked work, not the shortest time. A single session with parallel
  sub-agents was judged faster, and the guide says so.
- **Where it lives.** Conditions in the method, everything else in `references/chairman.md`
  ([D01](#d01-one-self-contained-file)).

**Considered.** Section 7 lists what was turned down.

**Evidence.** The observed run (S26), then four rounds of rehearsal in which fresh agents
forged prompts or acted out the leading, and blind judges compared them with version 2.1's. The
judges read; nothing was built. On a five-part job one round was a near tie on quality; after
corrections three judges leaned towards the chairman, 60 to 70% sure, and all preferred one session
for speed. On a job with one small core the
stricter rule and the early review beat version 2.1's prompt on both. A small real trial with four
sessions then showed the start and the hand-overs working without the user (S33). See
[BUILD-HISTORY.md](BUILD-HISTORY.md#version-22-the-chairman).

**Cost.** About one full session per part, plus reviews. In the method about 200 tokens, paid for by
cuts; the reference is about 4,690 tokens, loaded only when used.

**Since 2.2.2** two lines that contradicted each other are one rule, the run through all parts
starts early, and the sentence that called one session "likely faster" is gone from the reference,
because it rested on paper estimates only. See [D26](#d26-the-joints-come-early).

**Since 2.2.3** a fourth condition asks what the machine can carry, and very large jobs get teams. See
[D27](#d27-the-machine-decides-too) and [D29](#d29-teams-a-third-level).

**Since 2.2.4** the number of big pieces that can be built side by side decides the shape, the sessions
open before the questions are asked, and the checking of a part follows what a mistake in it would
cost. The run's memory is a folder beside the project, not files on its branch. See [D31](#d31-the-goal-comes-first).

### D23 Waiting is designed out

**Context.** Version 2.2.2 rests on six real runs, from about half an hour to over seven hours, read
from their transcripts: four builds or repairs led by one session with sub-agents, and two led by a
chairman. Every finding was handed to a second reader to refute. Most of the lost time had four
causes:

| Seen | Runs |
|---|---|
| Long checks ran one after another, started on leftovers of the last attempt, and showed a failure only at the end. In one run that cost about half an hour | 2 |
| The review came after the slow checks. Its fixes changed the work, so the slow checks had to run again, or did not and the proof was out of date | 3 |
| One helper or session had about twice the work of the others, who were finished and idle | 3 |
| Finished work lay waiting until the last helper reported | 2 |

**Decision.**

- A check longer than about ten minutes starts from a clean state, reports its first failure at
  once, and runs beside any it shares nothing with.
- The review comes after the quick checks and before the slow ones. Then whatever its fixes touch is
  rerun.
- Tracks are about equal in work, not only separate in files, and a track with far more to do is
  split.
- The lead checks and merges each helper as it reports. "Wait for all" is gone from the block and
  from the Codex note.

**Considered.** A time budget per check, rejected because nobody knows the times when the prompt is
written. Always reviewing twice, rejected as stacked verification
([D05](#d05-a-check-not-a-pile-of-verification)). A rule that keeps everything behind one login on
one helper: it was in the first draft of 2.2.2, which only tied with 2.2 on a job it was meant to
win, because the slow half went to one helper while the others idled. What a shared login limits is
signing in and changing things, so one owner does those and several may read, after a trial with
two.

### D24 A limit belongs to the whole job

*Amended by [D30](#d30-limits-come-from-the-user) and [D31](#d31-the-goal-comes-first): the goal goes to
every helper first, and what the user set goes to whoever does the work it touches.*

**Context.** In three of the six runs a limit the user had set was broken, loosened or contradicted,
though the lead knew it. A limit on attempts was rephrased more generously in a helper's brief. A
command in a brief did what the user had ruled out. A prompt asked for a check that its own
boundaries forbade. A check that used up a limited resource was run by a helper and then repeated by
the lead.

**Decision.** The brief carries the user's limits word for word. A limit on the whole job is one
number with one owner, or is divided. A small trial, while the user is still there, compares that
number with the provider's own count, because a price or a quota that was only assumed can break a
limit the agent keeps perfectly. If they agree, the run goes on. If not, or if the count can't be
seen, only spending waits for the user: a draft of this rule held up the whole job, free work
included, and left a run idle if nobody answered. A check that spends the limit runs once and saves
its answer, so later checks and the reviewer read that instead of spending again. No command in a
brief may break it, and the forge asks itself that when it tests the draft. Under a chairman, a
session about to break a limit may be stopped in mid-turn.

**Considered.** A general "respect all limits", rejected because it gives nobody a number to keep. A
shared counter file in every prompt, rejected as ceremony; a prompt can still ask for one.

### D25 Nothing open gets lost

**Context.** In three runs a helper or a check raised a warning, the lead meant to act on it, and it
was gone by the final report. The reports also looked cleaner than the runs: failed rounds and
checks that covered only a part were left out, and requirements without a check were reported as
done.

**Decision.** A warning or open point goes into the state note the moment it comes up, and is closed
or reported at the end. Helpers return what is unproven. The first done item proves the main result
right, the way the user will use it, because counts that add up can hide wrong values. Every ledger
entry gets a check or a line saying it stays unproven; a build that goes live is used once on the
live system. The closing report includes failed rounds, part-checks and what is still open. The
forge holds itself to the same: it counts the words with a tool where it has one, and says whether a
fresh agent read a Large prompt.

It also checks, before writing, that what each requirement acts on exists today. In two runs a
requirement rested on something that was not there, and the agent had to guess.

**Considered.** A separate risk log, rejected because the state note is already read at the start of
every session. A second report by the reviewer, rejected as another layer.

### D26 The joints come early

**Context.** In the longest chaired run no version had run from end to end after about seven hours.
The review across parts, also late, found faults no single session could have seen. In another, the
final advice to merge a branch did not say that it would bring in unfinished work with it.

**Decision.** The run through all parts starts once two parts are merged. Where a fault at a joint
would be costly, a fresh sub-agent reads both sides. A part that needs only a value or format from
another starts at once, from the written interface; a part that calls another's code waits until
that is merged. "One small core" now means a milestone, not a session's work. If the report names a
merge for the user, it says everything the merge brings. The card reminds the user that the computer
has to stay awake and online.

**Considered.** A dedicated integration session, rejected because the chairman already owns the
joints. An end-to-end run after every merge, rejected for its cost.

**Evidence for D23 to D26.** Six runs, a blind comparison of forged prompts between 2.2 and 2.2.2,
and a check per rule that fails when the rule is taken out. See
[BUILD-HISTORY.md](BUILD-HISTORY.md#version-222-learning-from-real-runs). What it does not show is
in [Known limits](#8-known-limits).

### D27 The machine decides too

*No longer in force. [D30](#d30-limits-come-from-the-user) made the machine a plain fact, and in
[D31](#d31-the-goal-comes-first) the work alone decides the shape.*

**Context.** One large app ask was forged four times with 2.2.2. Two prompts used one session with
helpers and two a chairman with five sessions, on a computer with about 1 GB to spare. Only the
chairman guide spoke of a small machine, and it is read after the choice.

**Decision.** What the machine can carry is a fourth condition in the method, and unknown or close to a
limit counts as no. The run notes name the condition that decided, with its number.

**Considered.** Always asking the user about the machine, rejected as one more question on every large
forge. **Cost.** A strong machine that nobody described gets one session; the note says what it needs.

### D28 A limit is a gate

*Amended by [D30](#d30-limits-come-from-the-user) (only the user's numbers) and
[D31](#d31-the-goal-comes-first) (RULES.md opens with the goal).*

**Context.** Two of those four prompts let a disk line be crossed and cleaned up afterwards, and one
left four of the user's limits out of the helpers' rules. A run that began with 5 of 8 calls used
spent one on a trial and stopped early.

**Decision.** A limit on an amount is read before each step that uses it. RULES.md opens with the user's
limits, copied whole. A trial compares the rise of the count, and the real step is the trial when too
little is left for both. Each file or piece that several tracks need has one owner.

**What it did not fix.** In three of four prompts one technical rule still stood only under
Requirements, and about three shared pieces per prompt still had no named owner.

### D29 Teams: a third level

*Amended by [D31](#d31-the-goal-comes-first): the work decides when, a leader owns an area's result and
not just its tasks, and the prompt's table has a row per leader.*

**Context.** The owner asked for a bigger pyramid: a chairman, team leaders and workers. More than about
six parts is also more than one chairman reviews well.

**Decision.** Three levels, for more than six parts or a part that splits again. Leaders are sessions the
chairman opens in its first turn. Workers are the leader's own sub-agents, because a leader's turn is
begun by a message and the app may refuse to open sessions there. One session with helpers and the
chairman with sessions stay as they were.

**Considered.** Workers as full sessions, opened by the chairman and lent to the leaders. The user could
open each one, but about twenty sessions would need a copy of the project each. Left for a real trial.

**Evidence.** For D27 to D29, see
[BUILD-HISTORY.md](BUILD-HISTORY.md#version-223-prompts-run-for-the-first-time). Teams passed every check
on a small job and took about four times as long; they have not been run in the desktop app.

### D30 Limits come from the user

*Written for a beta that was never released. [D31](#d31-the-goal-comes-first) keeps its rule, says it in
a few positive words, and replaces the way it chose the shape.*

**Context.** The owner saw that finished prompts limited the sessions in ways nobody had asked for, and
that this came in while the skill was being upgraded. It did: D24 and D28 taught it to pass limits on
and to gate them, D27 let the machine shrink the team, and the text held fixed numbers for helpers,
rounds and builds. An agent obeys an invented limit like a real one.

**Decision.** A prompt carries the limits the user named and no others. The one line the writer may add
is about what is permanent, costs money or exposes private data. A number is a gate only when the user
gave it. The machine is a fact in Context, and nothing says how much may run at once. Helpers get the
limits that touch their part. The Test step asks who asked for each limit.

**Fixed numbers, one by one.** Turned into a judgement: helpers at once, sessions at once, workers per
leader, builds at a time, the length of a brief, the minutes of the first look, nesting of helpers.
Dropped: counts of rounds in the refine and coverage loops. Kept: the same failure twice and three
approaches, because they end an endless loop; three to six parts and three levels, because a chairman
has to review them all; the forger's own limits (three questions, two readers, word ceilings), because
they bind the skill and not the session.

**This amends** D24 (limits go to the helpers they touch, not to all), D27 (the machine is no longer a
condition; a number the user gave still is) and D28 (the gate is for the user's numbers only).

**Cost.** A very large ask now becomes a pyramid of sessions even on a small computer, unless the user
gave a number or asks for one session. Those prompts are more than twice as long, and that shape has
not been tried on a real large job. See
[BUILD-HISTORY.md](BUILD-HISTORY.md#224-the-beta-limits-only-from-the-user).

### D31 The goal comes first

**Context.** The owner's words: "Every session that gets a prompt from Prompt Forge should think about my
goal and how good the result can be. In 2.2.3 the sessions went looking for limits, and that took their
focus away." The beta behind [D30](#d30-limits-come-from-the-user) fought invented limits by describing
them: the skill said "limit" 12 times where 2.2.3 said it 7 times. A writer who reads that is still
thinking about limits, and so is the session that gets the prompt. Meanwhile only the limits were
copied to the helpers word for word. The goal reached them as a line in the writer's own words, or not
at all.

Nineteen prompts forged with 2.2.3 and the beta show the effect. "Build only what is listed" stood in all
15 build prompts, and nearly every large one told its reviewer to report only gaps. Asked for something
"as good as you can", 2.2.3 wrote "use only free tools" and then listed a paid voice under Left out as
"the biggest quality gain": it saw the best improvement and ruled it out unasked.

**Decision.**

- **A goal passage opens everything.** What the user wants, in their words, and what great looks like for
  them, as a moment of using the result. The prompt opens with it, and so do every brief, RULES.md and
  the progress note, copied and not retold. If the user didn't say what great is, the writer says it and
  lists it as an assumption.
- **One positive rule about what the user set.** It stands beside the work it touches and goes to whoever
  does that work. The rest is the agent's judgment. What is permanent, paid or private waits for a yes.
- **Room to aim higher.** "Your call" takes the place of "Boundaries". A small improvement to a listed
  thing is made and named; new features and bigger changes are suggested. A reviewer reports what is
  broken and the one change that would improve the result most, and the lead decides.
- **The best paid or permanent improvement becomes a question,** with what the user would see or hear
  differently. It is not ruled out for them.
- **A missing answer** gets the choice that serves the goal best and can still be undone. "The careful
  choice" invited sessions to play safe.
- **Checking follows the cost of a mistake.** In a real run a small converter page took about 2 minutes to
  build and about 5 to check, with 195 checks and 13 broken copies.
- **The work chooses the team.** Count the big pieces that can be built side by side: fewer than three,
  one session; three to six, a chairman; more, or pieces that split again, the pyramid. The prompt says
  why. 2.2.3 always chose one lead for the same large ask, and the beta always the pyramid.
- **A lighter chairman.** The text keeps what stops sessions from colliding. The sessions open first and
  the questions follow in an ordinary message, because a question card keeps the turn open and the
  reports of finished sessions wait behind it. The user sees the first screen early, and what they say
  about it steers the rest. The run's files live beside the project, where every session sees a change at
  once and nothing has to be cleaned out at the end.
- **Usual lengths, no ceilings.** Of eight one-session Large prompts from 2.2.3 and the beta, seven came out
  at 1,590 to 1,610 words, and four Medium and research ones at 800 to 803. Different jobs, one length:
  the number wrote the prompt. The answer no longer states a word count either.
- **Every promise in "great" gets a check that quotes its words,** when the ledger is made. "In ten seconds"
  gets timed. What no run can show is written as a hope, or goes. A cold read of the four examples in
  `examples/` had found the same gap in each: "as good as the original" or "forget about it" stood in the
  goal, and no requirement or check carried it.
- **The picture settles choices, and adds no features.** What only the picture asks for is an Extra.
  Otherwise the writer's own idea of great would bring back what the ledger keeps out.
- **A requirement is a line or two:** what it must do for the user. An agent that holds the goal designs the
  rest. Detail stays where the user gave it or a wrong guess would be costly.
- **The cut goes line by line.** A line stays only if the result would be worse without it. This and the
  short requirements answer the small check, where the prompts had grown.

**Fixed text was part of the cause.** The release check demanded dozens of exact phrases, so old wording
survived every upgrade. It now checks places and meanings, and above all that the goal comes first. The
cap of 5,420 words on `SKILL.md` went too: it made each sentence denser. The 500 lines and the 5,000
tokens stay, because the second decides what is left of the method after a compaction.

**Considered.** Deleting every word about limits, rejected because what the user did set has to reach the
helper it concerns. A number of quality points per prompt, rejected as another thing to count. Letting
builders add features that serve the goal, rejected because that is how version 1.0 overbuilt; they
suggest them.

**This amends** [D03](#d03-four-sizes-with-word-ceilings), [D04](#d04-a-three-part-spine),
[D05](#d05-a-check-not-a-pile-of-verification), [D22](#d22-several-sessions-under-a-chairman), D24, D27,
D28, D29 and D30.

**Cost.** The prompts got longer: in the first round of the small check, before the shorter requirements and
the line-by-line cut, by about 40% for a small ask, 60% for a medium one and
90% for a large one, where the chairman's text is part of it. Each prompt and brief also carries the
passage again, three to six sentences. And "what great looks
like" may be guessed wrong; it is therefore the first assumption the user sees.

**Evidence.** The 19 prompts, read by one session that knew their versions. Then a small
blind check on four asks, with the text before the last changes: 2.2.4's prompts scored highest on the goal, 4.0 of 4 against 2.9 for 2.2.3, and
lower on length, 2.9 against 3.5. Without the goal criterion the lead of 5.8 points shrinks to about 1.
A second round put the shorter text against 2.2.3 on two new asks: a tie and a slight edge, 2.6 points on
average, with the goal at 4.0 against 3.0. Without the goal criterion 2.2.3 is 1.4 points ahead, on length, on
how soon the agent can start, and on the notes around the prompt.
No real build has been compared yet. See [BUILD-HISTORY.md](BUILD-HISTORY.md#version-224-the-goal-comes-first).

## 7. Considered and rejected

| Idea | Why it was not adopted |
|---|---|
| A hard word limit for every prompt | Large tasks need room, and writers fill and trim to a number. Since 2.2.4 the sizes give what a job usually needs |
| Always including a verifier sub-agent | Over-verification and cost; see [D05](#d05-a-check-not-a-pile-of-verification) |
| Always asking which agent will run the prompt | One more question on every forge; capability-first wording makes it unnecessary |
| Doing the task without asking when the ask names the thing itself | A silent assumption; see [D10](#d10-route-first-prompt-or-result) |
| Putting `/goal` inside the prompt | It is a command the user types, and it exists in one agent |
| A bundled script that counts the words of each prompt | It would need code execution on every forge; an estimate is enough, and the repository checks the examples exactly |
| A separate prompt variant for each agent | Three times the maintenance; the fallback line covers the difference |
| Keeping the version 1.0 "gold standard" as the template for Large prompts | It primes heavy output; Large is defined by what it adds |
| Splitting the skill into one file per task type | Cannot be updated through the review card; see [D01](#d01-one-self-contained-file) |
| Calling the 1.1 release 2.0 | See [D20](#d20-the-version-number) |
| Starting the run as a fork of the forging conversation | The Left-out extras would come back as work, and the prompt was written and tested to stand alone; see [D21](#d21-running-the-prompt-from-here-left-to-run-or-watched) |
| Appending a keep-going line to the prompt at launch, as the first improvised run did | What runs would differ from what the user saw and the Test step checked, and "stop only at ask-first items" can override a prompt's other stops. The watcher's capped nudge does the job |
| Sending `/goal` into the new session as a message | It is not verified that a sent message runs as a command; the line stays the user's to type |
| Checking on the run on a timer, or asking it "are you done?" | It spends tokens in both sessions. The app already says when the session stops, and the user can ask at any time |
| The desktop app's own offer card for the run | It has only "New session" and "Do it here", with no watch choice; a session the user starts from a proposal card does not report back |
| A menu of run choices after every forge, with a recommendation by size | Friction on every delivery, Micro included; one ignorable line does the job |
| Asking how to run the prompt at the Route step | The user should see the prompt, its assumptions and Left out before anything runs |
| A sub-agent as the runner | It runs inside the forging session, not as a session the user can open, and it returns only a summary |
| Leaving a `/goal` line to the user in a watched run | Turns it starts do not reach the watcher, so the run's end could go unchecked; the watcher's nudges do the same job |
| A state file for the watch | It would write into the user's project; the progress replies are the state |
| Rerunning the session's checks before calling the run done | Stacked verification ([D05](#d05-a-check-not-a-pile-of-verification)); one look at the result or diff is enough |
| Strict relay-only watching, with no nudges | Every premature "should I continue?" would come back to the user, which is the failure the step exists to prevent |
| Starting a background session from a terminal with `claude --bg` | The watch steps rely on the desktop app's session tools, and a terminal route has not been tried. (`claude --bg` can be given a mode with `--permission-mode`.) |
| Asking the new session to message back at each milestone | It changes what runs and wakes the forging session mid-run; "how's it going?" gives the same view on demand |
| Starting a separate session to be the chairman | It would have to open the others in a turn the user did not begin, which the app refused in the observed run; see [D22](#d22-several-sessions-under-a-chairman) |
| Offering several sessions for every Large prompt | Splitting work whose steps build on each other adds hand-overs and saves nothing |
| Working in rounds, each waiting for the last to finish | The slowest part holds up all the others |
| Letting the chairman build a part, to save a session | Nobody would review it, and finished parts would wait while it builds |
| Trusting the chairman's own reading in place of reviewers | It missed faults the reviewers then found |
| Merging several finished branches in one go to save test runs | The time saved was not shown, and a red result no longer points at one part |
| Holding back review findings to send one list | A refuter showed it would not have saved a round; known points are sent at once |
| Keeping everything behind one login with one helper | It put the slow half of a job on one helper while the others idled; see [D23](#d23-waiting-is-designed-out) |
| A time budget for every check | Nobody knows the times when the prompt is written; "longer than about ten minutes" is enough to act on |
| Agent teams in a terminal as the main route | Experimental, switched on by a setting, and teammates share one folder (S28) |

## 8. Known limits

These are stated plainly so that nobody mistakes the current evidence for more than it is.

- **No full evaluation yet.** The blind comparison for 2.2.2 covered six asks, once each. The set in
  MAINTAINING.md, with its near misses and special routes, has not been run.
- **2.2.4 has had a small check only,** four asks with one forge each, judged by reading. No real build has
  been compared yet, and the first large one with 2.2.4 is still ahead.
- **Only a small practice project has been built** with prompts from 2.2.2 and 2.2.3. Every run passed,
  and so did plain requests. Large prompts were judged by reading. That they lead to better or faster
  large builds is likely, not measured.
- **Teams are untried in the desktop app** and on a job large enough to need them.
- **One forge per ask and version** in that comparison, so chance plays a part.
- **Trigger accuracy is unmeasured.** The description was written with care and not tested against
  a set of should-trigger and should-not-trigger asks.
- **The numbers are judgment calls.** The usual lengths and the caps of
  two attempts and three approaches were chosen by reasoning and checked on six prompts.
- **The agent notes will age.** They were checked in November 2026, and the desktop-app notes in
  December 2026.
- **The file is long.** The method stays in one file for good reasons, and it is near the size where
  a skill becomes harder to follow.
- **The examples are few.** Four cases cannot cover six task types and four sizes.
- **The run step has not run for real under its final wording.** Its evidence is mechanical checks,
  a judged design panel, cold scenario runs by fresh agents and reviews. It needs one real watched
  run, as [MAINTAINING.md](MAINTAINING.md#testing-properly) describes.
- **No run offer in a terminal.** Claude Code in a terminal can start background sessions, but a way
  to start and watch one from inside a session at no higher permission mode has not been verified.
- **The watcher sees what the session shows.** An item whose command output the session did not
  show can only be marked "claimed", since the watcher does not rerun checks, and an approval
  waiting in the session does not wake the watcher. Nor does a turn the user drives in the session,
  unless the watcher subscribed to hear when it ends; otherwise it hears of it at its own next
  turn. That subscription is taken from the tool's definition and has not been seen working in a
  real run.
- **The chairman has led one small trial, not a big job.** The trial proved the start and the
  hand-overs: one card, every session opened in that turn, messages that wake the chairman, a spare
  that takes late work. It took minutes and was built to test that and nothing else. That chaired
  work is better remains a judgment on paper, not a measurement.
- **The method is full,** at nearly 5,000 tokens. A new rule needs a cut.

[MAINTAINING.md](MAINTAINING.md#testing-properly) describes the evaluation that would close the
first three gaps.

## 9. How to challenge a decision

Bring a case. The most useful challenge is an ask, the prompt the skill produced, and what the
agent did with it. With that in hand, find the decision above that produced the behaviour, read
what was considered, and propose the smallest change. [MAINTAINING.md](MAINTAINING.md) has the
procedure, and [CONTRIBUTING.md](../CONTRIBUTING.md) has the issue template.

A decision should not be reversed on taste alone. Each one was made in response to a failure that
was observed, and reversing it without new evidence invites the failure back.
