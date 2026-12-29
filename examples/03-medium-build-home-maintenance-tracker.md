<!-- example: tier=Medium loop=fix+long-run delegates=no review=yes -->
# Example 3: a real app left running unattended (Medium)

## The ask

> Prompt for Claude Code to build me a home maintenance tracker: an asset registry for appliances and cars, maintenance schedules with Telegram reminders, and a simple web page showing what's due. It runs in Docker on my Mac mini. I have an Excel sheet with my assets and past services: import it and don't mess it up. I want to leave it running by itself.

## What Prompt Forge returns

Medium prompt, about 880 words: builds the tracker end to end. A fix loop plus a progress file for long runs; the agent works directly, with one fresh-context review before the Docker check.

````text
# HomeKeep: home maintenance tracker

## Goal
I want a home maintenance tracker: an asset registry for appliances and cars, maintenance schedules with Telegram reminders, and a simple web page showing what's due. It runs in Docker on my Mac mini. I have an Excel sheet with my assets and past services: import it and don't mess it up. I want to leave it running by itself.

Great looks like this: I stop thinking about maintenance. The right reminder reaches my phone in time, one look at the page tells me what's due, and all my records are there just as I kept them.

## Context
- My records are in assets.xlsx in this folder: one sheet of assets, one of past services. Read it first and design the tables around what is really in it.
- Stack: Python, FastAPI, SQLite in a mounted volume, server-rendered HTML. One container, for Apple silicon.
- Only I can supply TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID, read from .env. Ask me for them in your first message, and build and test with a fake sender meanwhile.

## Requirements
1. Due list: one function returns what is overdue and what falls due in the next 14 days. The page and the reminders both use it, so they always agree.
2. Schedules: each asset has one or more tasks with an interval in days, or for cars in kilometres or months, whichever comes first, worked out from an odometer reading I can update on the car's page. Between readings, estimate the kilometres from the past ones, so a kilometre task gets a due date too. Logging a service resets the clock for that task.
3. Import: load assets.xlsx from a copy. Rows that don't fit go to import_review.csv with the reason.
4. Reminders: at 08:00 local time, one Telegram message with overdue and due-soon tasks, on days when there are any. It says what to do on which asset. When a car's last reading is over a month old, it asks me for a new one. If sending fails, it tries again.
5. Web page: what's due on top, most urgent first, all assets below, each linking to its history and a form to log a service. It reads well on a phone.
6. Assets: name, type, make and model, location, purchase date, notes. Add, edit and retire; a retired asset keeps its history.

## Done when
- "One look at the page tells me what's due": a screenshot at phone width with my imported data. Pick three assets, work out their dates by hand from the spreadsheet, and compare.
- "All my records are there just as I kept them": for each sheet, rows loaded and in review add up to rows read, and every loaded value matches its cell. assets.xlsx has the same checksum before and after.
- Tests pass for the due-date rules with fixed dates, estimated readings included. Show the output.
- "The right reminder reaches my phone in time": a dry run for a fixed date prints the right message, and a day with nothing due sends none. Once you have my token, send me one real reminder and ask if it arrived.
- "Running by itself": `docker compose up` starts the app, a restart of Docker brings it back with its data, and 08:00 is my local time inside the container. Show the commands and output.
- README.md has the real steps to start it. Then live with it for a minute, as I would: page, car, service, reminder. Improve what still makes me think about maintenance.

## How to work
Milestones, in order: 1) read the spreadsheet and design the tables, 2) due-date logic with tests, 3) import, 4) web page, 5) reminders with the fake sender, 6) Docker packaging. After each one, run its checks, commit when green, and update PROGRESS.md (my goal at the top, then done, next, decisions, open points). If you start in a fresh session, read PROGRESS.md and the git log first and continue from there.

When a check fails, fix the cause and rerun. If the same failure survives two attempts, change approach; after three approaches, note the real output, go on with the rest and report it. If a check itself looks wrong, tell me and leave it as it is.

Work directly: the parts are small and share one data model. After milestone 5, before the Docker check, have a fresh sub-agent read the goal above, use the app and compare it with "Done when", Docker aside. It reports what is broken and the one change that would improve the result most. If you can't spawn one, do that yourself from a clean checkout.

## Your call
Make each of these six things as good as it can be. If a small improvement to one serves the goal, make it and tell me; suggest new features at the end. Where something is open, take what serves the goal best and can still be changed, and note it. Anything permanent waits for my yes.

## Finish
Report what works with its evidence, what is still open, the rows waiting in import_review.csv, what you still need from me, and how I can check what you couldn't: a reboot of the Mac mini, and anything else if you weren't on it.
````

The prompt is 885 words.

**Run notes**

- Open Claude Code in an empty folder that contains `assets.xlsx`, and paste the prompt as the first message.
- For a hands-off run, use auto mode, answer its first message, then send the `/goal` line below.
- Cost: one reviewer sub-agent, before the Docker check.

```text
/goal every item under "Done when" is shown with its command output and what the reviewer found broken is fixed, or the same check still fails after three approaches
```

**Assumptions**

- Great means: the right reminder in time, one look tells what's due, every record as it was.
- Python, FastAPI and SQLite, for a single user without a login.
- A daily reminder at 08:00, a 14-day look-ahead, and a new odometer reading asked for once a month.

**Left out, offered instead**

- User logins.
- Attaching manuals or receipts to an asset.
- A smart-home hook.

## Why it came out this way

**The goal.** The user's own words come first, then what great looks like: "I stop thinking about
maintenance." That sentence decides things no requirement could list. The most urgent task is on top,
the page reads well on a phone, and the reminder says what to do on which asset. It also found a gap:
car tasks depend on an odometer reading somebody has to remember. So the app estimates between readings
and asks for a new one when the last is old.

**The ledger**

- **Asked:** an asset registry; schedules; Telegram reminders; a web page of what is due; Docker on a
  Mac mini; a safe import of the spreadsheet; an unattended run.
- **Needed:** an estimate between odometer readings, or "I stop thinking about maintenance" wouldn't be
  true for the cars. A single due-list function, so the page and the reminders cannot disagree. A fake
  Telegram sender, so everything can be tested before the real token exists. Import counts that add up
  and a checksum of the spreadsheet, because that is the proof that "don't mess it up" held. Tests for
  the date rules, because the logic is not trivial and a test is the natural check. `PROGRESS.md`,
  because an unattended run can outlast one context.
- **Extras:** logins, attachments, cost tracking, calendar and smart-home integrations, backup tooling.
  The best three are offered under the prompt. The prompt doesn't list them as forbidden.

**Done when.** Each promise in the goal comes back with its check, in its own words. The first is the one the
user would do: does one look show the right things as due? It is worked out by hand from the spreadsheet,
so the tests and the page can't agree on a wrong date. "Reaches my phone" is only true once a real message
has arrived, so the agent sends one when it has the token and asks.

**Size.** One small service. It has a few parts that build on each other and one person using it, so Medium, not Large.

**Loops.** A fix loop (the same failure twice means a change of approach; after three the agent notes it
and goes on with the rest) and a long-run loop (commit at each green milestone, update `PROGRESS.md`,
read it first in a fresh session).

**Sub-agents.** None for the build. The parts are small and share one data model, so the prompt says
"work directly". There is one review, because these records exist only once and a mistake in them is
costly. The reviewer reads the goal, uses the app, and reports what is broken and the one change that
would improve the result most. It comes before the slow Docker check, so that runs on reviewed work.

**Named inputs.** The Telegram token and chat ID are values only the user has. The prompt has the agent
build against a fake sender and ask for the real values in its first message, so nothing waits, and it keeps the secret out of the prompt.

**Honest limits.** The agent can't reboot the machine it works on, and off the Mac mini it can't prove the
container runs there. So the report tells the user how to check both.
