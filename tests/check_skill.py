"""Mechanical checks on skill/prompt-forge/SKILL.md.

Run from anywhere:  python3 tests/check_skill.py
Exit code 0 means every check passed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import skill_meta as sm  # noqa: E402

CEILINGS = {"Micro": 150, "Small": 350, "Medium": 800, "Large": 1600}

ok = True


def report(label: str, passed: bool, detail: str = "") -> None:
    global ok
    ok = ok and passed
    print(f"[{'PASS' if passed else 'FAIL'}] {label}{(' — ' + detail) if detail else ''}")


def info(text: str) -> None:
    print(f"       {text}")


def main() -> int:
    text = sm.SKILL_MD.read_text(encoding="utf-8")
    version = sm.read_version()

    # --- frontmatter --------------------------------------------------------
    try:
        data, body, parser = sm.read_skill()
    except ValueError as err:
        report("frontmatter parses", False, str(err))
        return 1
    report("frontmatter parses", True, parser)
    problems = sm.validate_frontmatter(data, sm.SKILL_DIR.name)
    report("frontmatter is valid for upload", not problems, "; ".join(problems))
    desc = " ".join(str(data.get("description", "")).split())
    info(f"description: {len(desc)} of {sm.MAX_DESCRIPTION} characters")

    # --- version ------------------------------------------------------------
    meta_version = str((data.get("metadata") or {}).get("version", ""))
    report("metadata.version matches VERSION", meta_version == version, f"{meta_version!r} vs {version!r}")
    report("body states the version", f"version {version}" in body, f"looking for 'version {version}'")
    changelog_path = sm.REPO / "CHANGELOG.md"
    changelog = changelog_path.read_text(encoding="utf-8") if changelog_path.exists() else ""
    report("CHANGELOG has an entry for this version", f"## [{version}]" in changelog)
    import release_notes  # in tools/, next to skill_meta

    report("release notes can be extracted for this version", bool(release_notes.notes(version)))
    # "v2" was the working name of the 1.1 rebuild. A bare "v2" or "version 2" is a leftover of it;
    # a real number such as "version 2.1" is not.
    stale = re.findall(r"\bv2\b(?!\.\d)|\bversion 2\b(?!\.\d)|prompt-forge-v2\b(?!\.\d)", text, re.I)
    report("no leftover 'v2' labels", not stale, str(stale) if stale else "")

    # --- shape and size -----------------------------------------------------
    skill_files = [p for p in sm.SKILL_DIR.rglob("SKILL.md")]
    report("exactly one SKILL.md in the skill folder", len(skill_files) == 1, str(len(skill_files)))
    lines = len(text.splitlines())
    report(f"under {sm.MAX_LINES} lines", lines < sm.MAX_LINES, f"{lines} lines")
    fences = len(re.findall(r"^```", text, re.M))
    report("code fences are balanced", fences % 2 == 0, f"{fences} fence lines")
    report("no tabs or trailing spaces", "\t" not in text and all(l == l.rstrip() for l in text.splitlines()))
    long_lines = [i + 1 for i, l in enumerate(text.splitlines()) if len(l) > 100 and not l.startswith("|")]
    report("prose lines are at most 100 characters", not long_lines, f"lines {long_lines}" if long_lines else "")

    # Claude Code keeps roughly the first 5,000 tokens of an invoked skill after it compacts
    # a long session, so the method has to come before the reference material.
    core_end = text.find("## Agent notes")
    est_total = len(text) // 4
    est_core = core_end // 4 if core_end > 0 else est_total
    info(f"estimated tokens: about {est_total} in total, about {est_core} before 'Agent notes' (4 characters per token)")
    report("the method sits before 'Agent notes'", core_end > 0)
    report("the method fits in roughly 5,000 tokens", est_core <= 5000, f"about {est_core}")

    # --- embedded examples respect their own ceilings -------------------------
    blocks = re.findall(r"```text\n(.*?)```", body, re.S)
    report("five fenced text blocks (skeleton and four examples)", len(blocks) == 5, str(len(blocks)))
    if len(blocks) == 5:
        micro, small = sm.words(blocks[1]), sm.words(blocks[2])
        report("embedded Micro example is within its ceiling", micro <= CEILINGS["Micro"], f"{micro} words")
        report("embedded Small example is within its ceiling", small <= CEILINGS["Small"], f"{small} words")

    # --- tone -----------------------------------------------------------------
    shouts = re.findall(r"\b(NEVER|ALWAYS|MUST|ONLY|CRITICAL|IMPORTANT|DO NOT)\b", body)
    allowed = {"CRITICAL": 1}  # quoted once, as a thing to avoid
    bad = sorted(s for s in set(shouts) if shouts.count(s) > allowed.get(s, 0))
    report("no shouted mandates", not bad, str(bad) if bad else "")

    # --- the parts that make the skill what it is -----------------------------
    needles = {
        "five steps": ["## 1. Route", "## 2. Scope", "## 3. Size", "## 4. Shape", "## 5. Write"],
        "scope ledger": ["**Asked**", "**Needed**", "**Extras**"],
        "four tiers": ["| Micro |", "| Small |", "| Medium |", "| Large |"],
        "six loop kinds": ["| Fix |", "| Refine |", "| Queue |", "| Coverage |", "| Long-run |", "| Watch |"],
        "loop anatomy": ["**check**", "**exit**", "**cap**", "**where state lives**"],
        "four delegation tests": ["**Parallel tracks**", "**Heavy reading**", "**Fresh eyes**", "**Fan-out**"],
        "six-part delegation block": [
            "**The split**", "**The brief**", "**The return**", "**The run**", "**The merge**", "**The fallback**",
        ],
        "write, cut, test, deliver": ["### Write", "### Cut", "### Test", "### Deliver"],
        "agent notes and fix table": ["## Agent notes", "## Fixing an existing prompt", "| Symptom |"],
        "run offer, launch and watch": [
            "5. If you can start a session the user can open", "start it fresh", "To watch, look only when",
        ],
        "sessions under a chairman": [
            "### Sessions under a chairman", "Choose it when all four hold", "write the prompt from `references/chairman.md`",
        ],
    }
    for label, keys in needles.items():
        missing = [k for k in keys if k not in body]
        report(label, not missing, f"missing {missing}" if missing else "")

    # Rules added in 2.2.2, each from a fault seen in a real run or in the blind comparison
    # (DESIGN.md D23 to D26).
    flat_body = " ".join(body.split())
    new_rules = {
        "slow checks start clean, report early and overlap": [
            "A check longer than about ten minutes starts from a clean state",
            "reports its first failure at once", "runs beside any it shares nothing with"],
        "the review comes before the slow checks": [
            "after the quick checks pass and before the slow ones", "so those run once, on reviewed work",
            "then rerun what its fixes touch", "the slow end-to-end run last",
            "Once everything is merged and the quick checks pass, have one fresh sub-agent run them and review"],
        "limits reach the helpers whole": [
            "the user's limits word for word", "A limit on the whole job (sign-ins, calls, money) is one number with one owner, or divided",
            "A small trial, while the user is there, compares how far the provider's own count rose",
            "if they agree, go on", "if not, or it can't be seen, only spending waits for the user",
            "A check that spends it runs once and saves its answer for later checks",
            "no command in the brief breaks it",
            "Does any check or command break a stated limit?"],
        "warnings and open points are written down and closed": [
            "A warning or open point goes into the note the moment it comes up",
            "closed or reported at the end", "with what is unproven, not a transcript",
            "warnings and open points go in as they come up", "its check output and what is unproven",
            "each returns its table and what is unproven"],
        "tracks are about equal in work": [
            "named tracks about equal in work", "Split a track that has far more to do than the rest",
            "one owner signs in and makes changes, several may read, after a trial with two"],
        "helpers are merged as they report": [
            "The lead checks and merges each as it reports", "Merge each as it reports"],
        "the main result itself is proven": [
            "The first proves the main result right, the way the user will use it"],
        "every requirement has a check": [
            "give every entry a check or a line saying it stays unproven", "once on the live system if it goes live"],
        "requirements act on something that exists": [
            "check that what each requirement acts on exists today; if it doesn't, ask"],
        "the report shows failed rounds and part-checks": ["failed rounds and part-checks included", "is still open"],
        "word count and fresh read are shown": [
            "Count the words, with a tool if you have one", "for Large whether a fresh agent read it"],
        "the fix table covers waiting": [
            "| Long waits, or it kept needing me | uneven tracks, slow checks in a row, asks spread over the run |",
            "| even the tracks, overlap the checks, ask once at the start |"],
        "a small core means one session": ["once any small core is in; if what then remains are milestones, use one session"],
        # Added in 2.2.3 (DESIGN.md D27 to D29).
        "the machine is a condition for sessions": [
            "the machine can carry a copy and a test run of three parts at once", "Unknown or close to a limit counts as no",
            "which condition decided, with its number"],
        "a limit is a gate before the step": [
            "is a gate before each step that uses it", "Clearing up after crossing it is still a breach",
            "the real step is the trial"],
        "everything shared has an owner": ["Each file or piece several tracks need", "Who builds each requirement, in which milestone", "don't the helpers get?"],
        "very large jobs use teams": ["use teams, its section 6"],
    }
    for label, keys in new_rules.items():
        missing = [k for k in keys if k not in flat_body]
        report(label, not missing, f"missing {missing}" if missing else "")
    # The old rule and the new one can't both stand.
    report("nothing tells the lead to wait for all helpers", "wait for all" not in flat_body.lower())

    # The method is written in terms of capabilities (DESIGN.md D08). Session tools are named only
    # in "Agent notes", which carries the date it was checked.
    method = text[:core_end] if core_end > 0 else text
    tools = ["start_session", "SendMessage", "list_events", "get_session", "wake_when_done", "stop_session",
             "list_start_targets", "notify_when_idle", "list_sessions", "wrap_up"]
    named = [t for t in tools if t in method]
    report("no session-tool names before 'Agent notes'", not named, str(named) if named else "")

    # --- the chairman reference ------------------------------------------------
    # Loaded only when a job is split across several sessions (DESIGN.md D22).
    chair_path = sm.SKILL_DIR / "references" / "chairman.md"
    report("references/chairman.md exists", chair_path.is_file())
    if chair_path.is_file():
        chair = chair_path.read_text(encoding="utf-8")
        clines = chair.splitlines()
        info(f"chairman.md: {len(clines)} lines, about {len(chair) // 4} tokens")
        report("chairman.md stays under 320 lines", len(clines) < 320, f"{len(clines)} lines")
        report("chairman.md names the skill's version", f"version {version}" in chair)
        clong = [i + 1 for i, l in enumerate(clines) if len(l) > 100 and not l.startswith("|")]
        report("chairman.md prose lines are at most 100 characters", not clong, f"lines {clong}" if clong else "")
        report("chairman.md has no tabs or trailing spaces", "\t" not in chair and all(l == l.rstrip() for l in clines))
        report("chairman.md has no shouted mandates",
               not re.findall(r"\b(NEVER|ALWAYS|MUST|ONLY|CRITICAL|IMPORTANT|DO NOT)\b", chair))
        cblocks = re.findall(r"```text\n(.*?)```", chair, re.S)
        report("chairman.md has the prompt block and the brief", len(cblocks) == 2, str(len(cblocks)))
        if cblocks:
            cwords = sm.words(cblocks[0])
            report("the chairman block is at most 950 words", cwords <= 950, f"{cwords} words")
        cparts = ["## 1. Split the job", "## 2. The prompt", "## 3. The two files every session gets",
                  "## 4. Chairing it from this session", "## 5. Tools, by place", "## 6. Teams: a third level"]
        cmissing = [k for k in cparts if k not in chair]
        report("chairman.md has its six sections", not cmissing, f"missing {cmissing}" if cmissing else "")
        ask_once = ["Ask me once, on one question card", "don't ask me to type, confirm or start anything",
                    "Still in this turn, open a session for every part", "spares for repairs"]
        flat = " ".join(chair.split())
        amissing = [k for k in ask_once if k not in flat]
        report("the chairman asks once and opens every session in that turn", not amissing,
               f"missing {amissing}" if amissing else "")
        chair_rules = {
            "the run through all parts starts early": ["that run starts once two parts are merged, not last"],
            "costly joints get a fresh reader": ["Where a fault there is costly, a fresh sub-agent reads both sides too"],
            "shared limits have one owner": ["give each limit the parts share one owner"],
            "the board holds open points": ["last result, open points, next step", "what is undone or open"],
            "merge advice names what it brings": ["If you name a merge for me to do, say everything it brings"],
            "a session can be stopped before it breaks a limit": ["about to break one of the user's limits"],
            "the card says to stay online": ["stay awake and online"],
            "the machine gate": ["before each session opens and each build starts"],
            "limits are copied whole": ["every one, copied word for word, not retold", "pastes that part unchanged into every worker's brief"],
            "three levels at most": ["Three levels, no more", "the leader's own sub-agents"],
            "format or call decides who waits": [
                "needs only a value or format from another starts now, from the written interface", "A part that calls another's code waits"],
        }
        for label, keys in chair_rules.items():
            cr_missing = [k for k in keys if k not in flat]
            report(f"chairman: {label}", not cr_missing, f"missing {cr_missing}" if cr_missing else "")
        cnamed = [t for t in tools if t in chair.split("## 5. Tools, by place")[0]]
        report("no session-tool names before its tools section", not cnamed, str(cnamed) if cnamed else "")

    # No denser than 2.2: lines and tokens alone would not show it.
    report("SKILL.md has at most 5,420 words", sm.words(text) <= 5420, f"{lines} lines, {sm.words(text)} words")
    print("\nRESULT:", "ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
