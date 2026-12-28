# Examples

Four requests and the prompts Prompt Forge produces for them. Each file shows the ask, the full output, and the reasoning: the scope ledger, the size, and why a loop or sub-agents were or were not used.

| Example | Tier | Words | Loop | Sub-agents | Review |
|---|---|---|---|---|---|
| [a tiny script (Micro)](01-micro-heic-to-jpg.md) | Micro | 139 | none | no | none |
| [a research sweep with sub-agents and a coverage loop (Medium)](02-medium-research-supplier-directory.md) | Medium | 683 | coverage | yes | none |
| [a real app left running unattended (Medium)](03-medium-build-home-maintenance-tracker.md) | Medium | 885 | fix+long-run | no | one, before the slow check |
| [the same request, then and now (Small)](04-small-file-organiser-before-after.md) | Small | 362 | fix | no | none |

Each prompt opens with what the user wants, in their own words, and what a great result looks like for them. Everything after that serves it.

They were first forged with version 1.1 and rewritten by hand for 2.2.4: the goal passage is new, the lists of forbidden extras are gone, and every promise in the goal comes back as a check, in its own words. Nobody has run them with an independent agent; [`docs/BUILD-HISTORY.md`](../docs/BUILD-HISTORY.md) says what was and was not tested. In the desktop app the skill's answer ends with one more line, offering to run the prompt; the [usage guide](../docs/USAGE.md#14-running-the-prompt) shows that part.

The checks in [`tests/check_examples.py`](../tests/check_examples.py) read these files. Each one starts with a comment line that declares its tier, loop, delegation and review, and the checks hold the prompt to the skill's own rules for that declaration.
