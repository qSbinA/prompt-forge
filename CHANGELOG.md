# Changelog

Every notable change to Prompt Forge. The rules for version numbers are in
[docs/MAINTAINING.md](docs/MAINTAINING.md#version-numbers), and the reasons behind the changes are
in [docs/DESIGN.md](docs/DESIGN.md).

## [2.2.4] - 2026-12-28

Every session that gets a prompt now thinks about what the user wants and how good it can be. In 2.2.3
the rules about limits had taken the first place, and sessions went looking for limits nobody had set.
The reasons are in [D30 and D31](docs/DESIGN.md#d31-the-goal-comes-first).

### Changed

- **The goal comes first, in the user's words,** with what a great result looks like for them. The same
  passage opens the prompt, every helper's brief, every session's brief, the rules file all sessions share, and the progress
  note.
- **"Your call" replaces "Boundaries".** The agent makes each listed thing as good as it can be, makes
  small improvements and says so, and suggests anything bigger.
- **The skill adds no limits of its own** on helpers, sessions, money or the computer. Its only caps stop
  an agent from going in circles. What the user set goes, in their words, to whoever does the work it touches. What is
  permanent, paid or private waits for a yes.
- **Checking follows what a mistake would cost.** Something seen at a glance is used once and looked at;
  money, data, safety or a physical part gets an independent review. A reviewer also names the one change
  that would improve the result most.
- **A missing answer** gets the choice that serves the goal best and can still be undone, not the most
  careful one.
- **The work chooses the team:** one session, a chairman with three to six, or the pyramid, by how many big
  pieces can be built side by side. The prompt says why.
- **The chairman's guide is lighter.** Its prompt block went from 948 to 700 words. The sessions
  open first, and the questions come after, in an ordinary message instead of a card. The run's
  files live beside the project, not in it, and the user gets something to look at early.
- **Something paid or permanent that would clearly make the result better becomes a question,** not a line
  under Left out.
- **Every promise in "what great looks like" gets a check in its own words:** "in ten seconds" gets timed. A
  feature that only that picture asks for is offered as an extra.
- **Shorter requirements.** Each says in a line or two what it must do for the user, and the agent designs
  the rest. Before delivery the draft is cut line by line.
- **The sizes give usual lengths, no ceilings.** A prompt is as long as its job needs.
- **The release checks** look at places and meanings instead of exact sentences, and above all that the
  goal comes first. The cap of 5,420 words on `SKILL.md` is gone; the 500 lines and 5,000 tokens stay.
- The four examples in `examples/` were rewritten to match. In the skill, a whole Medium prompt, a booking
  page for a street's cargo bike, takes the place of the block for a larger build.

### Added

- **A license:** free to use, change and share, never for sale (MIT with the Commons Clause).
- Rows in the repair table for a session that plays safe or delivers something dull, for one that holds
  back over limits nobody set, and for one that checks longer than it builds.

### Known limits

- **The prompts got longer.** In a small check, made before the shorter requirements and the line-by-line cut,
  they had 490 words against 354 for a small ask, 1,323 against
  800 for a medium one and 3,037 against 1,599 for a large one. The judges scored their length lower than
  2.2.3's.
- **The lead over 2.2.3 is about the goal and little else.** On four asks, one forge each, 2.2.4 scored 5.8 of
  80 points more on average; without the points for the goal about 1 is left, which is no difference. On
  the large ask the two tied.
- **The second round, with the shorter text,** had two new asks: a tie on the small one and a slight edge for
  2.2.4 on the medium one. All four judges would send 2.2.4's prompt. Without the points for the goal, 2.2.3 is
  1.4 ahead. The prompts are still longer, 431 words against 350 and 1,117 against 799, they had the agent
  wait for answers before starting, and one missed a fact that mattered. The two sentences added for the
  last two are not tested.
- **Nobody ran the prompts of either round.** No real build has been compared yet, and the first large one with 2.2.4 is
  still ahead. That sessions really think more about the goal is not measured.
- **One large prompt was forged with the final text,** for six sessions, four of them teams, and read cold by
  one fresh reader as the lead. It found nothing that would stop the run. Three sentences in the chairman's
  guide were changed after that reading and are not tested.
- **A last review of the finished text** led to four small wording fixes: one owner for a device there is only
  one of, a named starting branch, one rule for when an area is a team, and a `/goal` example without a turn
  limit. The lines saying the lead decides how much runs at once were taken out. They are not tested either.
- The pyramid has not been run on a job large enough to fill it.
- By the table in `docs/MAINTAINING.md` this would be version 2.3. The owner chose 2.2.4.

## [2.2.3] - 2026-12-28

The same plan each time, limits checked before each step, and a third level for very large jobs.
Prompts from 2.2.2 were run for the first time, and one large ask was forged four times. This
version changes what those runs showed. One session with sub-agents and a chairman with sessions both
stay; teams are added above them, and the skill picks by the size of the job and the machine.

### Changed

- **One session or several has one more condition, the machine.** Four forges of one ask split two
  and two, because only the chairman guide, read after the choice, spoke of a small machine. The run
  notes now name the condition that decided.
- **A limit on an amount is a gate before each step.** Two of four prompts let a disk line be crossed
  and cleaned up afterwards.
- **The trial of a shared limit compares the rise of the count,** and is skipped when too little is
  left for both. A run that began with 5 of 8 calls used spent one on the trial and then stopped.
- **Each file or piece that several tracks need has one owner,** and the Test step now asks who builds
  each requirement, whether its checker can run the check by then, and which of the user's rules the
  helpers don't get.
- **RULES.md opens with the user's limits, copied whole.** One prompt had dropped four of them there.
- A job gets each kind of loop it needs, not one. `/goal` is sent once the prompt's questions are answered.

### Added

- **Teams** (`references/chairman.md` section 6): chairman, team leaders, workers, for more than six
  parts or a part that splits again.
- Checks for each new rule.

### Known limits

- **Teams are new and untried in the real app.** They ran on a small practice job, with stand-ins for
  sessions. They passed every check, and took about four times as long as one lead with helpers. They
  have not been run on a job large enough to need them.
- On the practice job 2.2.2 was faster in the normal run, and a plain request passed the same checks.
- The practice runs used the first draft of this text, except the last one. The second draft changed
  the ownership rule, the Test step and who gets repairs in a team.
- In three of four forged prompts one technical rule still stood only under Requirements, where the
  helpers' briefs don't carry it. About three shared pieces per prompt still had no named owner.
- `references/chairman.md` grew from 266 to about 308 lines, so its limit moved from 280 to 320.
  `SKILL.md` did not grow.
- By the table in `docs/MAINTAINING.md` these changes would be version 2.3. The owner chose 2.2.3.

## [2.2.2] - 2026-12-27

Better runs with less waiting. Six real runs were read from their transcripts to see where prompts
from this skill help and where they fail, and the rules were changed where the evidence was strong
enough. The skill is no longer than 2.2.

### Changed

- **Slow checks.** A check longer than about ten minutes starts from a clean state, reports its
  first failure at once, and runs beside any it shares nothing with.
- **The review comes earlier:** after the quick checks and before the slow ones, so those run once,
  on reviewed work. Whatever its fixes touch is rerun.
- **Even tracks.** Sub-agents get about equal work, and a track with far more to do is split. Behind
  a shared login or device one owner signs in and makes changes, and several may read, after a trial
  with two.
- **Helpers are checked and merged as they report.** The lead no longer waits for all of them.
- **Limits hold for everybody.** The brief carries your limits word for word. A limit on the whole
  job is one number with one owner, or is divided. A small trial compares it with the provider's own
  count while you are still there. If they agree, the run goes on; if not, or if the count can't be
  seen, only spending waits for you. A check that spends it runs once and saves its answer for later
  checks. The forge tests that no command in the prompt breaks a limit.
- **Nothing open gets lost.** Warnings and open points go into the state note when they come up, and
  the final report lists them, with failed rounds and checks that covered only a part.
- **The done-list proves the result, not only the counts.** Its first item shows that the main
  result is right, the way you will use it. Every requirement has a check, or a line saying it stays
  unproven. Something that goes live is used once on the live system.
- **Requirements are checked against what exists** before the prompt is written.
- **The answer shows its own steps:** a counted word total, and for a Large prompt whether a fresh
  agent read it.
- **Several sessions:** the run through all parts starts once two are merged. A costly joint gets a
  fresh reader. A part that needs only a format starts at once, and one that calls another's code
  waits. A session about to break one of your limits may be stopped. Advice to merge says everything
  the merge brings. The card says the computer has to stay online too.

### Added

- A repair-table row for prompts that led to long waits or kept needing the user.
- A check for each new rule that fails when the rule is taken out, and one that `SKILL.md` has no
  more words than 2.2.
- Decisions D23 to D26, source S34, and a section in the build history.

### Removed

No feature was removed. To make room, these reasons and repeats went; the rules they belonged to
stay:

- in Route, the note that optional commands can be offered (still in Agent notes), and in Scope the
  warning not to start building while describing;
- why each part of a loop matters, why `/goal` needs shown output, and why the watcher doesn't poll;
- the warning that chasing every review remark over-engineers a build (the reviewer is still told to
  report only gaps that break a requirement);
- "wait for all" in the delegation block, replaced by the rule above;
- in the chairman guide, the line that one session with sub-agents would likely finish sooner. It
  rested on paper estimates, and one of the runs points the other way.

### Known limits

- A blind comparison judged prompts, not finished builds. 2.2.2 won three of six asks (research, an
  app, a large job with uneven parts), tied three and lost none. One target was missed: on a hard
  limit shared by helpers it was meant to win, and it tied in all three rounds. The three wins come
  from the first draft: rules on shared logins, the first done item and the trial changed
  afterwards, and the last wording on shared limits has not been judged.
- Each version forged each ask once, so chance plays a part.
- No job has been run with a prompt from 2.2.2 yet.
- By the table in `docs/MAINTAINING.md` these changes would be version 2.3. The owner chose 2.2.2.

## [2.2] - 2026-12-26

Prompt Forge can now run a big job in several sessions at once, with the session you are in as
chairman. The aim is better work first, faster work second.

### Added

- **Sessions under a chairman.** A third way to run a prompt, next to "left to run" and "watched".
  When a job is Large, has three or more sizeable parts that can run at the same time with their own
  files and checks, and the points where they meet can be written down first, the prompt gives each
  part its own session. One session leads them: it plans, briefs, answers, reviews and merges, and
  builds nothing itself. You can also ask for it outright; the cost is then named, and the better
  way if there is one.
- **A review of every part** by someone who didn't build it, before the part is merged. Where a
  fault would be costly, a second reader tries to refute each finding. Parts that depend on each
  other are also run together for real.
- **One card at the start, then nothing to type.** The chairman asks once for every permission it
  needs until the end, opens all sessions in that same turn, spares included, and afterwards may not
  ask you to type, confirm or start anything. Any long prompt now asks its questions once, at the
  start.
- **Less waiting.** Each session reports to the chairman itself, a part starts as soon as what it
  needs is merged, and all sessions are opened at the start.
- **`references/chairman.md`**, the guidance for writing and leading such a run. It is read only for
  those jobs. It rests on a real run of one session leading 13 others, read from its transcripts.
- A repair-table row for a big job that was slow and got shallow, checks for the new section and
  file, a usage section, decision D22, sources S26 to S33, and new evaluation asks.

### Changed

- The skill is no longer a single file. The whole method is still in `SKILL.md`, and a copy without
  the new file says so and writes the prompt for one session.
- One review at the end stays the rule for a single session, with a second one right after the core
  when everything else stands on it. A chairman adds one per part.
- Several sentences were shortened to make room. The method is about 4,999 of its roughly 5,000
  tokens, and the file 499 of 500 lines.

### Known limits

- The chairman was acted out by fresh agents, compared on paper by blind judges, and tried once for
  real with four sessions on a tiny job. It has not yet led a big one under this wording. On a job
  with several big parts, one round was a near tie on quality; after corrections three judges leaned
  towards the chairman (60 to 70% sure), and expected it to take a fifth to two fifths longer than
  one session with sub-agents.
- Several sessions need the Claude desktop app's Code tab. Elsewhere the same prompt falls back to
  sub-agents, or to one part after another.
- Updating through the chat review card brings only `SKILL.md`. Use the zip for both files.

## [2.1] - 2026-12-10

Prompt Forge can now run the prompt it wrote. Where the session can start another one, it offers to
start the prompt in a new session, left to run or watched, and when it watches it checks the
session's work against the prompt's done-list when it stops and whenever you ask.

### Added

- **Run offer.** When the session can start a session you can open, in the agent and folder the run
  notes name (or its own folder when the work belongs there), the answer ends with one line
  offering to start the prompt in that folder and permission mode, left to run or watched. In the
  Claude desktop app's Code tab it can be the closing question with two buttons. If you have
  already said how to run it ("…then run it and keep me posted"), there is no question. A repaired
  prompt gets the same offer, with a reminder that a rerun repeats what the last run already did.
- **Launch.** The new session starts fresh, with the prompt exactly as delivered and its
  attachments, never with the conversation the prompt was forged in, so the extras under Left out
  stay out. Anything that exists only in the chat you are asked to save into the folder first. You
  are told where it runs, in which permission mode, and that its approvals wait for you there.
- **Watching.** The forging session looks when the session stops or when you ask, never on a timer.
  It treats the session's report as a claim, marks each done-list item shown (only when it saw all
  of it: the command's output, or a file or diff it read), claimed or open, looks at the result or
  diff before calling it done, and reports verdict first, with what the session is working on while
  it runs. It points a session that stops early back to the prompt, at most twice without progress,
  and never past an ask-first item, the prompt's own cap or anything you told the session yourself.
  Questions the prompt does not answer, every approval and any failure come to you; your replies go
  back in your own words, except for a prompt the session is waiting on, which you answer there.
  When it sends you to type something in the run yourself, it asks, once you have, to hear when
  that turn ends. It does none of the work and adds nothing the prompt left out.
- **Agent notes** for the Claude desktop app's session tools, checked against their definitions and
  the app's own instructions in December 2026, and for agents that cannot start a session.
- **Checks.** The run step's key sentences are guarded, and none of the desktop app's session tools
  may be named before "Agent notes".
- **Documentation.** A usage section on running the prompt, decision D21 with the alternatives that
  were turned down, sources S19 to S25, new evaluation asks, and a build record for this version.

### Changed

- **Delivery format.** A fifth part, conditional: the run offer.
- **The maintainers' pointer** moved from the version paragraph near the top to the end of the
  skill, to leave more room in the method's token budget.
- **The version check** accepts real numbers such as 2.1 and still flags a bare "v2".
- **Tooling.** `tests/run_checks.py` flushes its headers, so they appear in order in CI logs, and
  the guides use `python3`.

### Known limits

- The run step was checked by scripts, acted out by fresh agents in five rounds of scenarios, and
  reviewed for facts, fit and consistency. It has not yet been tried in a real watched run under
  its final wording. See [docs/BUILD-HISTORY.md](docs/BUILD-HISTORY.md#version-21-the-run-step).
- Claude Code in a terminal gets no run offer yet. It can start background sessions, but a way to
  start and watch one from inside a session has not been verified.
- Cloud sessions can be left to run but not watched, because they never report back.
- The method is now about 4,880 of its roughly 5,000 tokens, and the file 495 of 500 lines.

The owner chose the number 2.1. There is no 2.0; see
[docs/DESIGN.md](docs/DESIGN.md#d20-the-version-number).

## [1.1] - 2026-11-21

A rebuild of the skill around one idea: current agents do everything a prompt says, so the prompt
should be the smallest one that still gets the result proven.

### Added

- **Route step.** Settles whether the user wants a prompt or the result, whether the prompt is new
  or needs repair, and which agent will run it.
- **Scope ledger.** Everything is sorted into Asked, Needed and Extras. Only the first two go into
  the prompt; the best extras are offered in a line each.
- **Micro size, and word ceilings for all four sizes:** 150, 350, 800 and 1,600 instruction words.
- **Six loop kinds:** fix, refine, queue, coverage, long-run and watch. Each loop names its check,
  its exit, its cap and where its state lives.
- **Sub-agent delegation.** Four tests for when it pays off, a six-part delegation block, a
  sequential fallback, and a "work directly" line for small jobs.
- **Six task types.** Software, research and sourcing, design and CAD, documents and skills, data,
  and recurring automation, each with its proof of done.
- **Prompt repair.** A table of seven symptoms with their usual cause and fix.
- **A self-test.** The skill reads its own draft as the receiving agent, and gives large prompts to
  a fresh sub-agent for a cold read, for at most two rounds.
- **Agent notes** for Claude Code, Codex, Cursor and Claude chat, dated November 2026, with
  optional commands such as `/goal` and `/loop` offered in the run notes.
- **Named inputs.** Values only the user has are requested by the agent and never invented; real
  secrets stay out of the prompt.
- **A version stamp** in the skill file.
- **This repository:** usage guide, design notes, build history, maintenance guide, examples,
  checks, a zip builder, and workflows that run the checks and publish each release.

### Changed

- **One self-contained file.** The skill no longer depends on reference files.
- **A three-part spine.** Every prompt has a Goal, a Done-when list and Boundaries. The four-part
  "non-negotiable spine" is gone.
- **Verification.** The prompt gives the agent a check it can run and does not stack further
  verification on top. An independent review appears only in Large prompts or where a wrong result
  is costly, and its brief is narrow.
- **Tone.** Calm wording with reasons, and scoped rules in place of blanket bans.
- **Questions.** At most three, in one batch, and only when the answer changes what gets built.
- **Delivery.** One line, the prompt in a copyable block, run notes of at most five lines, then
  assumptions and left-out extras.
- **Triggers.** The skill now covers any task handed to an agent, not only software, and
  recognises its own name as dictation writes it.

### Removed

- Compulsory reading of `references/anatomy.md` and `references/example.md`.
- The default project harness: memory file, settings file, hooks, custom agents and project
  skills. It is now added only for work that spans sessions, or on request.
- Test-first as a default.
- References to a specific to-do tool and to model aliases, and the instruction to swap in the
  run date.
- The closing menu of variants.

### Fixed

- Prompts that made agents build and verify far more than was asked.
- Asks outside software, which the skill used to declare out of scope.
- Loops with no clear exit.
- Requests for a result that were answered with a prompt.

### Known limits

Version 1.1 was checked by scripts and by four dry runs written by its author. It has not yet
been evaluated by independent runs. See
[docs/BUILD-HISTORY.md](docs/BUILD-HISTORY.md#what-was-not-done).

## [1.0] - 2026

The original version. The exact release date was not recorded.

- Produced "build prompts" for software projects in three moves: Understand, Forge, Deliver.
- Used a fixed four-part spine, a palette of 15 sections and a worked example held in two reference
  files.
- Recommended an independent verifier sub-agent.

Archived unchanged in [`archive/v1.0/`](archive/v1.0/README.md).
