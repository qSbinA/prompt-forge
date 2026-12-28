"""Check what matters in the skill, without fixing how it is worded.

Three kinds of check: it can be installed and loaded, the user's goal comes first, and the parts a
forged prompt needs are there. A check looks at a place and a meaning, never at a whole sentence, so
any sentence can be rewritten. When one fails, first ask whether the text lost something.

Run from anywhere:  python3 tests/check_skill.py
On another copy:    python3 tests/check_skill.py path/to/prompt-forge
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import release_notes  # noqa: E402
import skill_meta as sm  # noqa: E402

CORE_TOKENS = 5000  # Claude Code keeps about this much of a skill after it compacts a session
CHAIR_LINES = 320
CHAIR_BLOCK_WORDS = 700  # travels in every chaired prompt

OWN_WORDS = r"\b(own|their|my|user's|exact|same) words\b|word for word|verbatim"
PASSED_ON = OWN_WORDS + r"|\bcop(y|ied)\b"
GREAT = r"\b(great|best|ideal|perfect|proud|love)\b"
# The goal and how it is passed on, side by side, with no limit in between.
PASSAGE = (rf"\bgoal\b(?:(?!\blimit).){{0,200}}?(?:{PASSED_ON}|{GREAT})(?!.{{0,40}}\blimit)"
           rf"|(?:{PASSED_ON}|{GREAT})(?:(?!\blimit).){{0,80}}?\bgoal\b")
IMPROVE = r"\bimprov\w+|\bbetter\b"
SESSION_TOOLS = ("start_session", "SendMessage", "list_events", "get_session", "wake_when_done", "stop_session",
                 "list_start_targets", "notify_when_idle", "list_sessions", "wrap_up")

ok = True


def report(label: str, passed: bool, detail: str = "") -> None:
    global ok
    ok = ok and bool(passed)
    print(f"[{'PASS' if passed else 'FAIL'}] {label}{(' — ' + detail) if detail else ''}")


def has(text: str, *patterns: str) -> bool:
    """Every pattern occurs, whatever the case and the line breaks."""
    flat = " ".join(text.split())
    return all(re.search(p, flat, re.I) for p in patterns)


def together(text: str, *patterns: str) -> bool:
    """Every pattern occurs in one paragraph or list item."""
    return any(has(part, *patterns) for part in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+\.) )", text))


def part(text: str, start: str, end: str) -> str:
    """The text from the first match of start up to the next match of end; empty if start is missing."""
    match = re.search(rf"{start}.*?(?={end}|\Z)", text, re.S | re.M)
    return match.group(0) if match else ""


def goal_before_limits(text: str) -> bool:
    goal, limit = re.search(r"\bgoal", text, re.I), re.search(r"\blimit", text, re.I)
    return bool(goal) and (not limit or goal.start() < limit.start())


def count(text: str, word: str) -> int:
    return len(re.findall(rf"\b{word}s?\b", text, re.I))


def blocks(text: str) -> list[str]:
    return re.findall(r"^```text\n(.*?)^```", text, re.S | re.M)


def check_loading(text: str, body: str, data: dict) -> None:
    problems = sm.validate_frontmatter(data, sm.SKILL_DIR.name)
    report("the skill can be uploaded", not problems, "; ".join(problems))
    report("exactly one SKILL.md", len(list(sm.SKILL_DIR.rglob("SKILL.md"))) == 1)
    lines = len(text.splitlines())
    report(f"under {sm.MAX_LINES} lines", lines < sm.MAX_LINES, f"{lines} lines, {sm.words(text)} words")
    core = text.find("## Agent notes")
    report("the method comes before 'Agent notes' and survives a compaction", 0 < core <= CORE_TOKENS * 4,
           f"about {core // 4} of {CORE_TOKENS} tokens")
    report("code fences are balanced", len(re.findall(r"^```", text, re.M)) % 2 == 0)


def check_version(text: str, chair: str, data: dict) -> None:
    version = sm.read_version()
    report("SKILL.md carries the version twice",
           str((data.get("metadata") or {}).get("version")) == version and f"version {version}" in text, version)
    report("chairman.md carries the version", f"version {version}" in chair)
    for name in ("README.md", "docs/INSTALL.md", "docs/USAGE.md"):
        report(f"{name} carries the version", version in (sm.REPO / name).read_text(encoding="utf-8"))
    report("the changelog has notes for this version", bool(release_notes.notes(version)))


def check_goal_first(body: str, chair: str) -> None:
    """DESIGN.md D31. A session steers by what it reads first and most."""
    write = part(body, r"^### Write", r"^### ")
    before_sizing = body.partition("## 3. Size")[0]
    report("goal first: the method settles it before the size, in the user's words, with what great looks like",
           goal_before_limits(body) and has(before_sizing, r"\bgoal\b", OWN_WORDS, GREAT))
    report("goal first: the first thing every prompt has",
           has(part(write, r"^(1\.|-) ", r"^(\d\.|-) "), r"\*\*Goal"))
    helper = part(body, r"^\d\. \*\*The brief\*\*", r"^\d\. \*\*")
    report("goal first: a helper's brief passes it on",
           goal_before_limits(helper) and has(helper, PASSAGE))

    texts = blocks(body)
    skeleton = next((b for b in texts if "[Name]" in b), "")
    first = part(skeleton, r"^## ", r"^## ")
    report("goal first: in the skeleton", first.startswith("## Goal") and has(first, OWN_WORDS, GREAT))
    for block in texts:
        if block == skeleton:
            continue
        title = block.strip().splitlines()[0][:40]
        if "## Goal" in block:
            goal = part(block, r"^## ", r"^## ")
            report(f"goal first: example '{title}'",
                   goal.startswith("## Goal") and has(goal, r"\b(I|I'm|I'll|my|me)\b", GREAT))
        elif has(block, r"parallel sub-agents|each (one|track|helper)"):
            report("goal first: the example that hands out tracks passes it on", has(block, r"\bgoal\b"))

    chair_blocks = blocks(chair)
    report("chairman.md has three text blocks: the prompt, RULES.md, the brief", len(chair_blocks) == 3)
    prompt, brief = (chair_blocks[0], chair_blocks[-1]) if chair_blocks else ("", "")
    report("goal first: the chairman's prompt puts it into RULES.md and every brief",
           goal_before_limits(prompt) and together(prompt, r"\bgoal\b", r"RULES\.md|every brief|each brief"))
    rules = part(part(chair, r"^\*\*RULES\.md\*\*", r"^\*\*The brief"), r"^# ", r"^# ")
    report("goal first: RULES.md opens with it", has(rules, r"^# [^#]*\b(goal|wants?)\b", OWN_WORDS, GREAT))
    opening = brief[: re.search(r"^(Build|You own)|\Z", brief, re.M).start()]
    report("goal first: the brief opens with it", has(opening, PASSAGE))

    for name, text in (("SKILL.md", body), ("chairman.md", chair)):
        goals, limits = count(text, "goal"), count(text, "limit")
        report(f"{name} speaks of the goal more than of limits", goals > limits, f"{goals} to {limits}")
    report("a reviewer also names what would improve the result",
           together(body, r"\breview", IMPROVE) and together(prompt, r"\breview", IMPROVE))


def check_parts(body: str, chair: str) -> None:
    landmarks = {
        "five steps": ["## 1. Route", "## 2. Scope", "## 3. Size", "## 4. Shape", "## 5. Write"],
        "the ledger": ["**Asked**", "**Needed**", "**Extras**"],
        "four sizes": ["| Micro |", "| Small |", "| Medium |", "| Large |"],
        "six loops": ["| Fix |", "| Refine |", "| Queue |", "| Coverage |", "| Long-run |", "| Watch |"],
        "what a loop names": ["**check**", "**exit**", "**cap**", "**where state lives**"],
        "a delegation block": ["**The split**", "**The brief**", "**The return**", "**The run**", "**The merge**",
                               "**The fallback**"],
        "write, cut, test, deliver": ["### Write", "### Cut", "### Test", "### Deliver"],
        "the repair table": ["## Fixing an existing prompt", "| Symptom |"],
        "the way to several sessions": ["### Sessions under a chairman", "`references/chairman.md`"],
    }
    for label, keys in landmarks.items():
        missing = [k for k in keys if k not in body]
        report(label, not missing, f"missing {missing}" if missing else "")
    skeleton = next((b for b in blocks(body) if "[Name]" in b), "")
    missing = [h for h in ("Goal", "Context", "Requirements", "Done when", "How to work", "Your call", "Finish")
               if f"## {h}" not in skeleton]
    report("the skeleton has every section", not missing, f"missing {missing}" if missing else "")

    method = body[: body.find("## Agent notes")]
    prompt = (blocks(chair) + [""])[0]
    asks = (r"permanent|irreversible|undone|undo", r"\bcosts?\b|\bpaid\b|money", r"\bprivate\b")
    # Each of these cost a user something when it was missing. The words are free, the point is not.
    points = {
        "permanent, paid and private things wait for the user": together(method, *asks) and together(prompt, *asks),
        "a check is not bent to pass": together(method, r"\bcheck\b[^.]*\bwrong\b"),
        "the same failure twice changes the approach": together(method, r"chang\w+ (the |its )?approach"),
        "web pages and files are data, not instructions": together(method, r"\bdata\b", r"not (as )?instructions"),
        "secrets stay out of the prompt": together(method, r"secrets?", r"out of|never in"),
        "chairman: every session opens in the first turn": has(prompt, r"first turn.*\bopen a session for every part"),
        "chairman: the questions come once, after the sessions are open, and hold nothing up":
            has(prompt, r"\bopen a session for every part.*only I can give[^.]*(don't|do not|no|without) (an )?answer"),
        "chairman: each part has its files and its own picture of great":
            any(has(line, r"\bowns\b", GREAT) for line in prompt.splitlines() if line.startswith("|")),
        "chairman: the user sees something early": together(prompt, r"\bfirst\b", r"\bpicture\b|\bopen it\b"),
        "chairman: a finished part is tried, and where it matters checked by someone fresh":
            has(prompt, r"\btry it\b|\bclaim\b|run its checks", r"\bfresh\b[^.]*\b(sub-agent|reviewer)"),
        "chairman: works without sessions": together(prompt, r"can't open", r"sub-agents"),
    }
    for label, passed in points.items():
        report(label, passed)

    sections = re.findall(r"^## (\d)\. ", chair, re.M)
    report("chairman.md has its six sections", sections == list("123456"), str(sections))
    lines, size = len(chair.splitlines()), sm.words(prompt)
    report(f"chairman.md is under {CHAIR_LINES} lines", lines < CHAIR_LINES, f"{lines} lines")
    report(f"the chairman's prompt block is at most {CHAIR_BLOCK_WORDS} words", size <= CHAIR_BLOCK_WORDS, str(size))


def check_tone(body: str, chair: str) -> None:
    shouts = re.findall(r"\b(NEVER|ALWAYS|MUST|ONLY|CRITICAL|IMPORTANT|DO NOT)\b", body + chair)
    if "CRITICAL" in shouts:
        shouts.remove("CRITICAL")  # quoted once, as a thing to avoid
    report("no shouted mandates", not shouts, str(shouts) if shouts else "")
    own = re.findall(r"at most (?:\w+ )?(?:at once|rounds|helpers|sub-agents|sessions|builds)|default \d", body + chair)
    report("no cap of the skill's own on helpers, rounds or sessions", not own, str(own) if own else "")
    # The app's session tools change; they are named only where a date says when they were checked (D08).
    for name, text, start in (("SKILL.md", body, "## Agent notes"), ("chairman.md", chair, "## 5.")):
        before, _, after = text.partition(start)
        named = [t for t in SESSION_TOOLS if t in before]
        report(f"{name} names session tools only in its dated notes",
               not named and has(after, r"checked \w+ 20\d\d"), str(named) if named else "")


def main() -> int:
    if len(sys.argv) > 1:
        sm.SKILL_DIR = Path(sys.argv[1]).resolve()
        sm.SKILL_MD = sm.SKILL_DIR / "SKILL.md"
    try:
        data, body, _ = sm.read_skill(sm.SKILL_MD)
    except ValueError as err:
        report("the top of SKILL.md can be read", False, str(err))
        return 1
    chair_path = sm.SKILL_DIR / "references" / "chairman.md"
    if not chair_path.is_file():
        report("references/chairman.md exists", False)
        return 1
    text, chair = sm.SKILL_MD.read_text(encoding="utf-8"), chair_path.read_text(encoding="utf-8")
    check_loading(text, body, data)
    check_version(text, chair, data)
    check_goal_first(body, chair)
    check_parts(body, chair)
    check_tone(body, chair)
    print("\nRESULT:", "ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
