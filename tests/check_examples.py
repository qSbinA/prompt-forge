"""Hold the prompts in examples/ to the skill's own rules.

Each example file starts with a comment such as
    <!-- example: tier=Medium loop=coverage delegates=yes review=no -->
and contains the forged prompt in its first ````text block.

Run from anywhere:  python3 tests/check_examples.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import skill_meta as sm  # noqa: E402
from check_skill import GREAT, IMPROVE, has, part  # noqa: E402

DONE_RANGE = {"Micro": (1, 2), "Small": (2, 4), "Medium": (4, 7), "Large": (6, 99)}

ok = True


def report(label: str, passed: bool, detail: str = "") -> None:
    global ok
    ok = ok and passed
    print(f"  [{'PASS' if passed else 'FAIL'}] {label}{(' — ' + detail) if detail else ''}")


def section(text: str, name: str) -> str:
    match = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match.group(1) if match else ""


def load_example(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    meta_match = re.match(r"<!-- example: (.*?) -->", text)
    prompt_match = re.search(r"^````text\n(.*?)\n````", text, re.S | re.M)
    if not meta_match or not prompt_match:
        raise ValueError(f"{path.name}: needs an '<!-- example: ... -->' line and a ````text block")
    meta = dict(pair.split("=", 1) for pair in meta_match.group(1).split())
    return meta, prompt_match.group(1)


def check_example(path: Path) -> None:
    meta, prompt = load_example(path)
    tier, loop = meta["tier"], meta["loop"]
    n = sm.words(prompt)
    print(f"\n{path.name}  ({tier}, {n} words)")
    opening = " ".join(re.split(r"(?<=\.)\s", prompt)[:2]) if tier == "Micro" else part(prompt, r"^## ", r"^## ")
    report("opens with the user's goal, in the user's voice, and what great looks like",
           (tier == "Micro" or opening.startswith("## Goal"))
           and has(opening, r"\bI (want|need|have|would like)\b", GREAT))

    shouts = re.findall(r"\b(NEVER|ALWAYS|MUST|ONLY|CRITICAL|IMPORTANT|DO NOT|STOP)\b", prompt)
    report("no shouted mandates", not shouts, str(shouts) if shouts else "")
    stacked = re.findall(r"double-?\s?check|re-verify|verify again|triple-check", prompt, re.I)
    report("no stacked verification", not stacked, str(stacked) if stacked else "")
    banned = re.findall(r"\b[Nn]o [\w-]+(?: [\w-]+)?(?=[,;.])", section(prompt, "Your call") or prompt)
    report("no list of things the user never mentioned", len(banned) < 3, str(banned) if banned else "")

    goal, rest = (opening, prompt[len(opening):]) if tier == "Micro" else (opening, section(prompt, "Done when"))
    quotes = [" ".join(q.split()).lower() for q in re.findall(r'"([^"\n]+)":', rest)]
    strangers = [q for q in quotes if q not in " ".join(goal.split()).lower()]
    report("promises in the goal come back as checks, in their own words",
           len(quotes) >= 2 and not strangers, f"not in the goal: {strangers}" if strangers else f"{len(quotes)} quoted")

    if tier == "Micro":
        report("plain paragraph, no headings", "#" not in prompt)
        report("asks for the output to be shown", has(prompt, r"\bshow me\b"))
        return

    missing = [h for h in ("Requirements", "Done when", "Your call") if not section(prompt, h)]
    report("has every section", not missing, f"missing {missing}" if missing else "")
    done = section(prompt, "Done when")
    items = len(re.findall(r"^- ", done, re.M))
    lo, hi = DONE_RANGE[tier]
    report(f"done-list has {lo} to {hi} checks", lo <= items <= hi, f"{items} checks")
    report("done-list asks for evidence", has(done, r"\bshow\b"))
    report("leaves room to make the listed things better", has(section(prompt, "Your call"), r"small", r"\bsuggest\b"))

    how = section(prompt, "How to work")
    if loop != "none":
        report(f"loop ({loop}) ends and can't go in circles",
               has(how, r"stop when|when a check fails|until", r"change approach|rounds? .*(nothing new|no gain)"))
    if "long-run" in loop:
        report("long-run loop says where state lives", has(how, r"progress\.md", r"git log"))
    if meta["delegates"] == "yes":
        parts = {
            "split": r"tracks", "goal in the brief": r"brief[^.]*\bgoal\b", "return": r"returns[^.]*unproven",
            "run": r"parallel", "merge": r"merge.*spot check", "fallback": r"if you can't spawn sub-agents",
        }
        missing = [k for k, pattern in parts.items() if not has(how, pattern)]
        report("delegation block has all six parts", not missing, f"missing {missing}" if missing else "")
    else:
        report("tells the agent to work directly", has(how, r"work directly"))
    if meta["review"] == "yes":
        report("one fresh review: what is broken, and what would improve it most",
               has(how, r"fresh sub-agent[^.]*\bgoal\b", r"\bbroken\b", IMPROVE, r"if you can't spawn one"))


def before_after() -> None:
    """Compare example 4 with the prompt version 1.0 shipped for the same request."""
    old_doc = (sm.REPO / "archive" / "v1.0" / "references" / "example.md").read_text(encoding="utf-8")
    block = re.search(r"\*\*The forged build prompt.*?\n\n(.*?)\n\n\*\*Why it's shaped", old_doc, re.S).group(1)
    old_prompt = "\n".join(l[2:] if l.startswith("> ") else l.lstrip(">") for l in block.splitlines())
    new_path = next((sm.REPO / "examples").glob("04-*.md"))
    _, new_prompt = load_example(new_path)
    old_n, new_n = sm.words(old_prompt), sm.words(new_prompt)
    print(f"\nExample 4 against version 1.0: {new_n} words, then {old_n}")
    stated = re.search(r"\| Words \| (\d+) \| (\d+) \|", new_path.read_text(encoding="utf-8"))
    report(
        "the word counts quoted in example 4 are current",
        bool(stated) and (int(stated.group(1)), int(stated.group(2))) == (old_n, new_n),
    )


def main() -> int:
    files = sorted(p for p in (sm.REPO / "examples").glob("*.md") if p.name != "README.md")
    if not files:
        print("no example files found")
        return 1
    index = (sm.REPO / "examples" / "README.md").read_text(encoding="utf-8")
    for path in files:
        check_example(path)
        _, prompt = load_example(path)
        report("word count in the examples index is current", f"| {sm.words(prompt)} |" in index and path.name in index)
        own = re.search(r"The prompt is (\d+) words\.", path.read_text(encoding="utf-8"))
        report("word count stated in the file is current", bool(own) and int(own.group(1)) == sm.words(prompt))
    before_after()
    print("\nRESULT:", "ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
