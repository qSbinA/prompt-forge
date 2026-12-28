# Chairman: one lead session, many sessions under it

Read this when `SKILL.md` step 4 ("Sessions under a chairman") says the job fits, or the user asks
for several sessions. It belongs to version 2.2.3. Most rules come from a real run in which
one lead session directed 13 others; the reasons say what happened.

The chairman plans, briefs, answers, reviews, joins and merges. Each part is built by a session of
its own, with a full, fresh context. Quality comes from the split of roles: no part is merged on
its builder's word. Speed comes from parts running side by side, and is lost whenever finished work
waits for the chairman. So protect the review first, then hunt the waiting. Expect better work, not
a record time.

## 1. Split the job

- **A part** is a session's worth of work: too big to be one milestone of a longer session, with
  files only it edits and a check it can run alone. Merge smaller pieces into a neighbour. Steps
  that build on each other stay in one part.
- **How many.** As many as there are such parts, usually three to six, at most five working at once
  (standby and short repairs don't count). More than six is more than one chairman reviews well:
  group them into teams (section 6). Fewer when builds are heavy or the machine is small.
- **Does it fit the machine?** A gate, before each session opens and each build starts: free now,
  less what this step was measured to use, stays above the user's line. Measure with the first
  worktree and the first build. If only one session fits at a time, it isn't a job for sessions: go
  back to one.
- **Order by need, not by round.** A part that needs only a value or format from another starts
  now, from the written interface. A part that calls another's code waits until that is merged,
  whatever else is still running.
- **The part others call goes first, thin.** When several call one big part (a server, a shared
  core), have it deliver a small working version with real state, reviewed and merged early. Its
  session reports twice: DONE for the core, then it goes on with the rest while the core is
  reviewed. A stand-in for it proves little and has no owner; use one only for hardware or services
  you don't have.
- **Too few at once?** If fewer than three parts can work at the same time, go back to one session
  with an early review of the core, unless the user asked for several outright: splitting would add
  cost and no speed.
- **Owned files cover the done-list.** Walk each part's "passes when" and name every file it has to
  touch, settings, registries and the start-up included, and every other part it needs: a check
  that uses a screen or choice another part builds waits for that part or moves to its owner. Grant
  a small edit in a shared file now; permission sent later arrives after the part has worked around
  it. Give the start command, sample data and the run through all parts an owner too; that run
  starts once two parts are merged, not last.
- **Walk whole uses across all parts**, including one stopped midway, one that fails halfway and
  one that is refused. Two parts can each meet their brief and still cancel each other out.
- **Models.** Leave the model alone for parts that need judgment. A narrow part with a scripted
  check (an inventory, a named fix, tooling) can go to a cheaper one.

The same shape fits work that isn't code: a part is a category, chapter or angle with its own
output file, "merge" means editing the files into one, and the join is a hunt for contradictions
and gaps between parts.

## 2. The prompt

Forge a Large prompt as usual, with this as its "How to work". Fill the brackets and drop what
doesn't apply. The block doesn't count toward the ceiling, so don't squeeze a requirement out to
make room for it. If you can't offer to run it here, or the user asks to paste it, add section 3
and the notes from section 5 at its end: the session that gets it can't see this file. Otherwise
leave them out and say in the run notes that you'll add them for pasting. Unlike other prompts,
each part gets its own review: in the real run, reviewers found over twenty real faults in five
parts that had all-green tests, some in code the lead had just read and called good.

```text
## How to work
You are the chairman. You plan, brief, answer, review, join and merge. Separate sessions, not
sub-agents, build the parts, each on its own branch in its own worktree. Don't build a part
yourself: nobody would check it.

| Part | Builds | Owns (only it edits these) | Needs merged first | Passes when |
|---|---|---|---|---|
| [name] | [one line] | [paths] | [to start: nothing, or parts; to finish: parts] | [a check it can run] |

Set up, all in this first turn:
1. Look, a few minutes at most: read [files], and check which tools, access, devices and accounts
   the job still needs.
2. Ask me once, on one question card, for everything you need from me until the end: how many
   sessions, spares included; what gets installed; what you'll touch outside the project ([devices,
   accounts, paid services]); [decisions only I can make]; whether to merge into [main], push, and
   archive the sessions at the end. Do the installs I allowed at once, licence and computer prompts
   first, without ending this turn.
3. Make branch `[job]` with a worktree for yourself; in a new folder, `git init` and a first commit
   come before that. Run the existing checks and note the count per suite, so a skipped test
   shows later.
4. Keep your memory in `[folder]/` on that branch: PROMPT.md (this text), PLAN.md (parts,
   interfaces, decisions), RULES.md (what binds every session), BOARD.md (session, branch, state,
   last result, open points, next step) and briefs/. Update the board at every change; after a
   compaction or in a fresh session, read it first.
5. Write the interfaces where parts meet, shared file formats included, as real files, and walk
   [two whole uses] through them, one of them stopped halfway. Only you change them; when one
   changes, tell every part it touches.
6. Write every brief and commit. Check that no command a brief names breaks a limit, and give each
   limit the parts share one owner.
7. Still in this turn, open a session for every part, later ones too, and [2] spares for repairs
   and late work: you may not be able to open any later. At most [5] work at once. A part that must
   wait, and each spare, gets one line: "Reply READY here and end your turn; your brief comes as a
   message." Once all are open and no prompt is left, tell me I can leave. Then end your turn.

After that card, don't ask me to type, confirm or start anything. New work goes by message to a
spare, or to a session whose part is merged. Where my answer doesn't cover something, take the
careful choice (it loses nothing, adds no limit I didn't ask for, is easy to change), note it on
the board and go on; if it can't be undone, costs money or reaches outside the project, leave it
undone and report it at the end.

Each time you wake, for any reason: look at the state of every session first, then act on each one
that has finished or asked. Don't wait for the others or for a build.

When a part reports, that is a claim:
1. Only now, not when its branch looks ready, check its commits, its uncommitted files and the list
   of files it added, and run its checks.
2. At once start a fresh read-only sub-agent to review its diff, with these questions: does it do
   what the brief says; what does it accept as proof that was already true before; what happens
   when it is stopped, repeated or fails halfway? For [the parts where a fault is costly], have a
   second one try to refute each finding. Meanwhile read the diff yourself for what its builder
   couldn't see: the other parts and shared rules.
3. Send back what holds, each to be fixed with a test that fails first. Rerun those cases and read
   the fix; review again only what changed a lot.
4. Merge, run all checks on the merged result and compare the counts. If one turns red, run it
   alone to find which side is at fault; that side's owner fixes it.
5. Once both sides of an interface are merged, have one of the two sessions run the real pair
   together, awkward orders included, and list what doesn't fit. Where a fault there is costly, a
   fresh sub-agent reads both sides too.
6. Send every part whose needs are now met its brief, starting with "merge `[job]` into your branch
   first". Update the board. Tell me in at most five plain lines: what works, what is next.

The same failure twice means change approach; after three, park that part, tell me, and go on with
the rest. At the end, check that every branch is merged and no worktree holds uncommitted work.
Then one fresh sub-agent that built nothing runs "Done when" in a clean checkout and reports only
gaps. Take `[folder]/` out of the branch in a last commit, run the checks once more, and merge,
push and archive only as my answer said. Do any one-time step the result needs, such as an import,
in the copy I'll open. Report in plain words, first anything I asked for that doesn't work yet: how
to open the result, what works, what you decided, what is undone or open and what it would take.
If you name a merge for me to do, say everything it brings. State these as facts, not requests.

If you can't open separate sessions, build the parts with sub-agents in separate worktrees, at most
four at once, under the same rules; without sub-agents, one part after another.
```

Give "Done when" one run through all parts together, the way a user would go. Under Boundaries, say
which merges the chairman may do itself (session branches into `[job]`) and which only if the card
allowed them (`[job]` into the main branch, any push).

## 3. The two files every session gets

The chairman writes these. A brief is complete at 400 to 700 words; a wrong or missing line in it
is the costliest mistake in the whole run, because a message to a busy session may be read late: in
the real run, when its turn ended.

**RULES.md**, once for all. It opens with the user's limits, every one, copied word for word, not
retold: a builder who isn't told the number can't keep it. Then this:

- Your files only. If another file has to change, list it with the exact lines in your report.
  Interfaces belong to the chairman. You may read the other sessions' committed branches; check
  names and result shapes against them.
- Real people's data, keys and passwords stay out of git, logs and reports, and source data is
  read-only. Output that holds them goes to the one folder PLAN.md names, which the chairman first
  lists in `.git/info/exclude`. Files that aren't in git don't appear in your worktree: use the
  full path the brief gives.
- Own branch, small commits, files staged by name. No push, no merge except `[job]` into yours, no
  sessions of your own, no generated files (the chairman regenerates them).
- The brief is the approved design: start building, tests first. Don't ask the user and open no
  question card: nobody is watching this session.
- Not sure, or the brief looks wrong? Message the chairman with the question, the reason and what
  you'll build unless told otherwise, then go on with that. A written safety rule outranks the
  brief: keep to it and ask. Post any fact that touches other parts the same way.
- [One] full build at a time per session, at most [n] workers in any script, your own range of
  ports, database and temporary folder. Give an untried command a short time limit first.
- Show that your tests can fail: take each guard out once and see red. Build fakes from the other
  part's real output, not from a guess.
- Before reporting: merge `[job]`, run the full checks in the foreground, read the result, then
  commit. Don't end a turn on "I'll commit when it finishes".
- Report by message to the chairman, first word DONE, QUESTION or BLOCKED: the commit, each check
  with its output, what is not proven, what doesn't fit, choices you made.

**The brief**, one per part:

```text
You are [part], one of [n] sessions building [goal in a line]. The chairman is session [id].
Message it when you are done, stuck or unsure (DONE, BLOCKED, or QUESTION with what you go on
building meanwhile); nobody else will notice. Read `[folder]/RULES.md` first and keep to it, then
[the interface files and exact sections you build against; no long reading list].
Build: [numbered list]
You own: [paths]. Next to you: [part] owns [paths].
Passes when: [exact commands and expected results; for "it worked" checks, what false proof to rule
out]
Reused code: [what in it does not meet the project's rules]
```

## 4. Chairing it from this session

When the user picks this in Deliver, **you are the chairman**, in this turn. Don't start a session
to be the chairman: it would have to open the others in a turn the user didn't begin, which may be
refused. Save the prompt unchanged as PROMPT.md and follow it as if you had just received it; the
Left-out extras stay out. For an existing project, work there and not in the folder of this chat:
give each start its `cwd`, or, when this chat is already long, let the user paste the prompt,
section 3 added, into a new session they open in that project, which then is the chairman. For a
new project they make the folder and open it in the app once. The offer in Deliver names this one
way to run it, and the permission mode this session is in, because the others inherit it. In a mode
that asks before edits or commands, every session would stop for approvals, and so would your first
look: ask the user to pick auto mode in the app first and then say yes, and bring it up on the card
only if the mode is still the same. Changing it is theirs, not yours; if they'd rather not, look
with file-reading tools only and say on the card what will stop.

**One card, then nothing.** In the real run the lead opened its sessions in waves, and at each later
wave the user had to type a line before anything moved. So everything the user has to allow goes on
the one card, early, and all sessions open in the same turn:

- Look before you ask, so the card is complete. Walk each part to its end and ask yourself where it
  would stop for the user: the computer's own prompts too (administrator, firewall, restart,
  sign-in), and choices the people using the result notice first, such as its language. Of private
  files, look only at names, headings and counts until the card is answered.
- One card of at most four questions, the go-ahead first, each with your recommendation as the
  first choice, and every choice complete when clicked ("English and Arabic", not "another
  language"). For private data recommend what exposes least, and say that what a session reads goes
  to the AI. In plain words and short: how many sessions and what for, what gets installed, where
  and with whose licence, what is touched outside the project, what happens to the result. What is
  private, paid or hard to undo is a choice of its own, never a clause inside the go-ahead. Say
  that the computer has to stay awake and online, and that the run uses several times one
  session's usage.
- A no is an answer: build without that item, or with sub-agents if the no is to the sessions. Write
  in PLAN.md which "Done when" items it changes, and tell the final reviewer.
- A secret is typed by the user where it belongs (an env file you name on the card), not in chat.

While it runs:

- **More work than planned?** Give it to a spare or to a session whose own part is merged, best one
  that knows those files. If none is free, queue it for the first that is. Don't
  ask the user to type a line so that you can open another. Only if they write to you anyway can
  that turn open one, within the number the card allowed.
- **Keep your own turns short.** In the trial, a report sent while the chairman was working reached
  it only when its turn ended.
- **"How is it going?"** gets one look at the board and the states, and at most five plain lines,
  with anything left out or not going to work named as a fact.
- **A session that goes quiet** ended its turn without a report, waits at an approval, or was cut
  off. Look at its state and its branch before you write to it: it may have resumed by itself. Send
  the user to an approval, with the link, and by push notification if you can and they are away. If
  nobody answers, finish the rest and list that part as undone.
- **Write messages that stay true if read twenty minutes late:** a decision or a rule, not a
  snapshot of its files.
- **A rule or decision that changed** is written to the shared files and committed first, then sent
  to every part it touches, waiting briefs included. Stop a session in mid-turn only when it is
  destroying work or about to break one of the user's limits.
- **A decision the card missed** doesn't stop the run. Take the careful choice, build so that it can
  be changed, and list it in the final report.

## 5. Tools, by place

**Claude desktop app, Code tab** (checked December 2026 against its tools and a real run):

- Open each with `start_session`: initiation "user_asked", context "fresh", `use_worktree` true,
  `source_branch` `[job]`, a `title`, a short `name` (lower-case letters, digits and hyphens, at
  most 24), `wake_when_done` true, the brief as `prompt`, and a `background` with the goal and
  where RULES.md is. Leave `permission_mode` and `effort` unset, and set `model` only for a narrow
  part (section 1). Ask the card with `AskUserQuestion`: its answer comes back inside the turn, so
  the starts still count as the user's. Call `mark_chapter` before the first start. Then read each
  session's real branch name with `get_session` and put it on the board. Outside a git repository
  leave the worktree out and give each session its own subfolder.
- Your own id, for the briefs, comes from `get_session` with "self". Sessions reach you with
  `SendMessage`, and you reach them the same way.
- **The app's own note comes only when no session you started is still working.** In the real run a
  part finished in 11 minutes and sat unread for 49. The DONE message wakes you earlier.
- **Starts are refused in a turn that a session's message or the app began.** There, four ready
  sessions waited 51 minutes for the user to type a line. Messages to sessions already open kept
  working, which is why every session is opened in the first turn. In a small trial with this start
  the user answered one card and typed nothing more: four sessions opened after it, over Remote
  Control; their DONE messages woke the idle chairman within seconds; the ones on standby took
  their briefs by message, and the spare took a repair.
- At each wake, `list_sessions` with "linked" shows every state in one call; "needs_input" means an
  approval waits there. Read a transcript with `list_events` only when the branch doesn't tell you
  enough. Run merges and test suites in the background.
- Archive sessions only if the card allowed it; otherwise leave them open and don't ask.

**Claude Code in a terminal** (documentation read December 2026; not tried): paste the prompt. With
agent teams switched on by the user, Claude can start teammates itself, but they share one folder,
so split the files strictly. Without them the prompt's sub-agent fallback applies.

**Codex, Cursor, a Claude chat:** the fallback applies. Say so in the run notes.

## 6. Teams: a third level

For a job with more than six parts, or with a part that itself splits into three or more sizeable
pieces that can be built side by side in their own files. Otherwise leave it out: each level retells
the one above it, and that costs time and detail.

- **Three levels, no more.** Chairman, team leaders, workers. A team is one area (say design, data,
  engines, screens): two to five teams. Its leader is one of the chairman's sessions, opened with
  the others in the first turn. Its workers are the leader's own sub-agents, two to four at once: a
  leader's turn is begun by a message, and the app may refuse to open sessions there.
- **The leader** splits the team's work, writes each worker's brief, checks and joins what comes
  back, and has a fresh sub-agent review it before reporting DONE. It builds only what is too small
  to hand out. In its brief, "no sessions of your own" stands, and "you may start up to [n]
  sub-agents, one level deep" is added.
- **The chairman** no longer reviews each piece. It checks each team's joined result, reads for what
  crosses teams, and spends its fresh reviewers on the joins and the costly parts.
- **Limits go down as a file.** The user's limits stand word for word at the top of RULES.md. Each
  leader pastes that part unchanged into every worker's brief. A shared amount is divided per team
  by the chairman, and per worker by the leader.
- **What crosses teams** (interfaces, start-up, navigation, settings, the run through everything) is
  a table in PLAN.md: the thing, its one owner, who uses it, the check of the real pair. A team that
  needs a change asks the owner, by message, and goes on.
- **Workers in a row.** Follow-up work and repairs go to the leader of that area, whose session
  knows the files. It does small ones itself and gives larger ones to a new worker, with the notes
  the last one left in the team's file: a sub-agent does one job and is gone. A checker is always
  fresh.
- **How big.** Teams at once times workers at once is what the machine and the plan have to carry:
  start with two teams, measure, then open up. Say on the card how many run at the same time.
- **The board** has a line per team; each leader keeps its own `[folder]/teams/[team].md` with its
  workers, results and open points, so a fresh leader can go on.

In the prompt's table add a column "Team", put the leader's brief in place of the part's, and give
"Done when" one check per team besides the run through all of them. If sessions can't be opened,
there are only two levels: the lead with sub-agents, team after team.
