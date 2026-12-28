# Chairman: one lead session, many sessions under it

Read this when `SKILL.md` step 4 chooses several sessions, or the user asks for them. It belongs to
version 2.2.4. Its rules come from real runs.

**What makes a run great.** Every session knows what the user is hoping for and aims its own part at
that. The chairman holds the picture of the finished thing, gives each part to a session with a
full, fresh context, and judges what comes back by one question: is this what the user hoped for?

## 1. Choose the shape, split the job

Count the big pieces that can really be built side by side, once any small core is in: each too big
to be a milestone of one session, in files of its own, with a result that can be tried alone.

| Such pieces | Shape |
|---|---|
| fewer than three | one session, with helpers where they pay |
| three to six | a chairman with a session for each |
| more, or pieces that split into three or more themselves | the pyramid: chairman, team leaders, workers (section 6) |

A shape the user asks for wins. The prompt says in a line why it has this shape, naming the pieces.

- **Whole pieces.** Steps that build on each other stay in one part, and small things join a
  neighbour. Split by what the user will experience ("booking", "the doctor's day") where you can: a
  session that owns something a person uses can make it good.
- **Start on what is agreed.** A part that needs only a name or format from another starts now, from
  the written agreement. A part that calls another's code waits until that is merged.
- **What everyone calls comes first, thin.** Its session delivers a small working version, has it
  merged, and then builds the rest while the others start. It stays one session with two rows in the
  table: "Core, thin (session Core)" and "Core, the rest (session Core)". What another part needs from the
  rest stands in that part's row, and is built first.
- **Something to open, early.** Choose what the user can judge better than anyone (the look, the
  screen used every day) and have one session make it first, on sample data; the others take it over
  when it's good. Their word on it steers the rest. The parts then join so that something usable
  grows with each merge; long measuring comes last.
- **Everything has an owner:** start-up, settings, navigation, the common look, sample data, a queue
  or pipeline that crosses parts, and the walk through the whole. For a common look, say what is
  shared and what each part sets itself. Follow two whole uses across the parts, one of them broken
  off halfway; that shows what nobody owns.
- **What only the user can give.** Walk each part to its end to find it: keys, devices, accounts,
  services that must keep running, the computer's own prompts, and choices people notice first, such
  as the language. It goes into step 5 of the prompt.
- **The machine** is a fact for Context. An amount the user set, such as disk to keep free, is read
  before each step that uses it.

It works the same without code: a part is a chapter, region or angle with its own file, and joining
means one voice, no contradictions and no gaps.

## 2. The prompt

Forge a Large prompt as usual, opening with the user's goal in their own words and what a great
result looks like. Use this as its "How to work": fill the brackets, drop what doesn't apply. It
comes on top of the length of its tier. Say each thing once: what "Your call" or "Finish" already
covers, such as missing answers and what waits for the user, stays out here. Add what "For pasting"
in section 5 says, unless the user has already said to run it here: they choose after they have the
prompt, and a session elsewhere can't see this file.

```text
## How to work
You lead this and [n] sessions build it, because [the pieces] can be built side by side. Keep the
finished thing in mind and make sure every session knows what I'm hoping for. Leave the parts to
them, so you're free to answer, judge and join; small fixes while joining are yours.

| Part | Builds | Owns (only it edits these) | Needs merged first | Great when | Checked by |
|---|---|---|---|---|---|
| [name] | [what, with requirement numbers] | [paths] | [nothing, or parts] | [what its user sees, feels or no longer has to do, and the check that shows it works] | [using it / you, reading it / a fresh reviewer: what a mistake would cost] |

Start, all in this first turn:
1. Before any setup, picture each part finished and make its "Great when" say what you see. Then
   read [files], see which tools and access are there, run the existing checks and note the number
   of tests. [New folder: `git init` and commit.]
2. Make branch `[job]` from [the branch or commit with the newest work], a worktree and branch per
   part, and a folder `[run]/` beside the project that all can open: PROMPT.md (this text), RULES.md
   (my goal, then how you work together), PLAN.md (the parts, what they exchange, decisions, each
   session's state). Read them again after a compaction.
3. Write down exactly what the parts exchange, and follow [a whole use] through it. You alone change
   it, and tell the parts it touches.
4. Open a session for every part now, and one spare for repairs; later you may not be able to. Each
   starts with its brief, my goal at the top. One that must wait does what it already can until you
   say go on.
5. Tell me in one ordinary message what is under way and what I can open first (a question card
   would hold the sessions' reports back), and ask for what only I can give: [keys, devices,
   choices], with what happens if I don't answer. End your turn. [Before step 4 ask only this,
   because the parts depend on it: ...]

One brief, [part]'s, starts with the first look: [what I can judge best, such as the main screen on
sample data], with throwaway code where the core is missing, and a picture to you. Would I choose
this over what I have? If not, have it changed before others copy it. Then they take it over, and
you send it to me, openable; what I say steers the rest.

What you don't know about me goes in as a marked example, easy to change in one place. What is
permanent, costs money or exposes private data waits for my yes, while the rest goes on.

Whenever you wake, look at all sessions and act on each one that finished or asked. When a part is
done:
1. Try it the way I would, run its checks, and check it as the table says. A fresh reviewer is a
   sub-agent that built none of it; it gets my goal, the brief and the changes, and reports what is
   broken and the one change that would improve the result most.
2. Send back what is broken, and the improvement if it serves my goal. Keep new features on a list
   for me.
3. Merge, run all checks, compare the number of tests, and brief every part that can start now.
4. From the second merge on, walk through the joined parts as I would; what doesn't fit goes to its
   owner.
If the same thing fails twice, change approach; after three, set it aside, go on, and tell me.

When all is merged, use the whole thing as I would and have the weakest place improved. Then a fresh
sub-agent runs "Done when" in a clean checkout, and what fails is fixed. Check that no worktree
holds unmerged work. [Merge into main / push / leave it on `[job]`.]

If you can't open sessions, use sub-agents in worktrees the same way, or go part by part.
```

**Checked by** is sized by what a mistake would cost, part by part:

- *Seen at a glance* (a page, a text, a look): use it once and look at it.
- *Shows up later or in other parts* (ordinary logic, data passed on): the chairman also reads the
  changes, above all for what the builder couldn't see, the other parts.
- *Costs money, lost data, safety, something physical, or stands under most other parts*: a fresh
  reviewer, and where even a wrong finding would be costly, a second one who tries to refute the
  first. In the real run such reviewers found over twenty faults in five parts whose tests were all
  green, some in code the lead had read and called good. Where two such parts meet, one reviewer
  reads both sides.

Give "Done when" one walk through all parts, the way the user would go.

## 3. What every session gets

**RULES.md**, once for all. Copy the goal, don't retell it; retelling is where it fades. It speaks
in the user's voice, like the prompt.

```text
# What I want
[the goal in the user's own words]
Great looks like: [the picture of the finished result, from the prompt]
[What I set for everyone, word for word. Leave this line out if there is nothing.]

# How we work together
- Aim at that goal. Your brief says what your part is for; make it as good as it can be. Make a
  small improvement in your own files and say so. Write to the lead about a bigger one.
- Start on what your brief says can start; it is the approved design. Unsure? Ask the lead, say what
  you'll do meanwhile, and go on. I'm not watching your session.
- Edit your own files, in your own worktree and branch. For any other file, send its owner or the
  lead the exact change. The lead merges, pushes and opens sessions.
- Use your own ports, database, simulator and temporary folder: [ranges]. What there is only one of,
  such as a phone, has an owner: [part]; ask it first. Files git doesn't track are missing from your
  worktree; the brief gives their full paths.
- Keys and people's data stay out of git and messages. The originals stay as they are.
- Something to see? Message the lead with a picture as soon as there is, and go on.
- Done? Merge `[job]` into your branch, run the checks, commit, then message the lead: what you have
  and how you know it's good, what isn't proven, and the one thing that would still improve it most.
```

**The brief**, one per part. It is the session's first message; a file is needed only for a brief
that is sent later. Write it so that someone would want to do this part well: what it means for the
user comes first, then what is needed to start.

```text
[The goal in the user's own words, and what great looks like, copied from RULES.md.]

You build [part]. With it, [the user, or who will use it] can [what becomes possible]. It is great
when [the picture for this part: what they see, feel or no longer have to do].

Read `[run]/RULES.md`, then [the few files it builds on]. The lead is session [id]; message it when
you're done or unsure. Your worktree: [path], branch [name].
Build: [the pieces, with their requirement numbers in `[run]/PROMPT.md`]
Set for this part: [what the user set for it, word for word. Leave this line out if there is
nothing.]
You own: [paths]. Beside you: [part] owns [paths]. You exchange: [names, formats, where written]
It works when: [what to run or try, and what it should show]
Know: [facts that save time: traps, what reused code gets wrong, what was already decided]
```

Leave the how to the session, unless the user chose it. Get briefs right before
sending: a correction to a busy session may be read only when its turn ends.

## 4. Chairing it from this session

When the user picks this in Deliver, **you are the chairman**, in this turn. Follow the prompt as if
you had just received it. A separate chairman session couldn't be sure of opening the others. Work
in the project's own folder; a new project can be a new folder inside the one that is open. If this
chat is already long, let the user paste the prompt into a new session there.

The offer in Deliver says what the user agrees to: how many sessions and what for, that they use
several times what one would, that the computer has to stay awake and online, and the permission
mode, which they inherit. In a mode that asks before edits, every session would stop for approvals,
so suggest auto mode before they say yes; switching is theirs.

**Open first, then ask.** Their yes covers the sessions, so work starts at once. Write your
questions as an ordinary message at the end of the turn. A question card holds that turn open, and
reports from finished sessions can't reach you behind it. Use a card before the start only for an
answer that would change the parts themselves.

- Put the most important first, each with your recommendation and what happens without an answer. A
  secret is typed where it belongs, such as an env file you name, not in chat.
- Offer something paid as a choice of quality: what they would see or hear differently, and what it
  costs. Build with the free one now; a paid sample comes after their yes.
- **When an answer is missing,** take the choice that serves the goal best and can still be undone,
  build it so that it's easy to change, and name it in the report. A no is an answer too: build
  without that, and note what it changes in "Done when".

While it runs:

- **Stay free.** Messages reach you between turns, so keep turns short and run long checks in the
  background.
- **More work, or a repair,** goes by message to the session that knows those files, or to a spare.
- **An idea from a session** gets a quick answer: yes, no, or on the list for the user. Yes to what
  brings the result closer to great within what was asked.
- **A decision that changed** goes into the shared files first, then to every part it touches. Write
  messages that are still true when read twenty minutes late.
- **A quiet session** ended its turn, waits at an approval or was cut off. Look at its state and its
  branch, then write to it, or send the user the link to the approval.
- **"How is it going?"** gets a few plain lines: what already works, what is next, what isn't going
  to plan.

## 5. Tools, by place

**Claude desktop app, Code tab** (checked December 2026 against its tools and real runs):

- **Open every session in the turn the user began.** `start_session` is refused in a turn that a
  session's message or the app began; four ready parts once waited 51 minutes for the user to type a
  line. Messages to open sessions keep working, which is why spares and later parts are opened too.
  When the user writes to you later, that turn can open more.
- Each start: initiation "user_asked", context "fresh", a `title`, a short `name` (lower-case
  letters, digits, hyphens, at most 24), the brief as `prompt`, as `background` where this part sits
  among the others and where RULES.md is (the brief already has the goal), `wake_when_done` true.
  Leave `permission_mode` and `effort` unset; set `model` only to give a narrow, scripted part to a
  cheaper one. Call `mark_chapter` before the first.
- Worktrees: make them yourself with `git worktree add` and start the sessions with `use_worktree`
  false in the folder that is already open; the brief names each one's worktree. This needs nothing
  from the user. With `use_worktree` true and `source_branch` `[job]` the app makes them, if it
  knows the project folder; then read each real branch name with `get_session`.
- Your own id comes from `get_session` with "self". `SendMessage` works both ways, by `local_` id.
- **A session's message wakes you when you are idle**, within seconds. The app's own note comes only
  when no session you started is still working: a part done in 11 minutes once sat unread for 49. So
  every brief asks for a message.
- When you wake, `list_sessions` with "linked" shows every state; "needs_input" means an approval or
  question waits there. Read a transcript with `list_events` only if the branch doesn't tell enough.
- Leave the sessions open at the end, unless the user wants them archived.

**For pasting**, add these under "How to work", in the user's voice. They are the one place for how
sessions work together, so nothing else in the prompt repeats them:

- "How we work together" from RULES.md (section 3), filled in;
- "A brief opens with my goal and what great looks like, copied. Then: what this part makes possible
  and when it is great, what I set for it word for word, what to read, its worktree and files, what
  it exchanges, how to see that it works, and facts that save time."

And in the run notes: switch to auto mode before pasting, or every session stops for approvals.

**Claude Code in a terminal** (documentation read December 2026; not tried): with agent teams
switched on by the user it can start teammates, which share one folder, so split the files strictly.
**Without session tools** (Codex, Cursor, a Claude chat) the prompt's last line applies; say so in
the run notes.

## 6. The pyramid: chairman, team leaders, workers

For a job with more than six big pieces, or with pieces that split again. It gives a very large job
what one lead can't: someone who thinks about each area all the way down, while the chairman keeps
the whole in view.

**Draw it in three steps.**

1. Group the pieces into areas a user would recognise ("the patient", "the desk", "the money"),
   usually two to five, each with files of its own.
2. In each area, count what can be built side by side. Once the pyramid is chosen, two are enough
   for a team, with a leader and a worker for each. One: an ordinary part under the chairman.
3. Give everything that crosses areas (the core, the common look, navigation, start-up, moving old
   data over, the walk through the whole) one owner, as ordinary parts beside the teams. If all
   areas stand on the core, it comes first, thin.

**Who does what.**

- **The chairman** opens the leaders in the first turn, like any session. It judges each area as its
  users meet it, looks after what crosses areas, and leaves the pieces inside to the leader.
- **A leader** is a session that owns an area's result, not just its tasks. It pictures the area
  finished, splits it, briefs its workers, joins and tries what they bring, and has each piece
  checked by what a mistake would cost. It builds small things itself, and the piece the user will
  feel most if that needs its own hand. It reports each time something is usable, so that it can be
  merged, not only when the whole area is done.
- **Workers** are the leader's own sub-agents, since a leader may not be able to open sessions. Each
  does one piece in its own files, or in a worktree cut from the leader's branch, reports to its
  leader, and is gone. The leader keeps the area's notes in `[run]/[team].md`, so a next worker or a
  fresh leader can go on.
- **While the core is being built** nobody idles: leaders split their area, build its main screen on
  sample data, and write down what they need from the others.

**In the prompt** three things change:

- The table has a row per session (two for the core), so a row per area: under "Builds" its pieces,
  under "Great when" the area as its users meet it, under "Checked by" the pieces where a mistake is
  costly. "Done when" gets one check per area besides the walk through the whole.
- Under the table: "[Names] are teams. Each leader splits its area among its own sub-agents, gives
  each my goal and what great looks like with its piece, joins what they build, and answers for the
  area. Only you open sessions."
- The leader's brief is the brief from section 3 with, for "Build", the area and its pieces, and:
  "Start a worker for each piece that can be built now, in parallel, and open each one's brief with
  the goal above. Split differently if that serves the goal better."

What the user set for a worker's piece goes along in its brief, word for word; an amount for the
whole job is divided by the chairman. Leaders write to each other directly about what they exchange,
and to the chairman when it has to change. For a run over several days, have something new to open
each time the user looks in. Without session tools, the lead works through the teams one after
another, with sub-agents as workers.
