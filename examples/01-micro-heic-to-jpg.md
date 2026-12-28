<!-- example: tier=Micro loop=none delegates=no review=no -->
# Example 1: a tiny script (Micro)

## The ask

> Prompt for Claude Code: a script that converts every HEIC in a folder to JPG.

## What Prompt Forge returns

Micro prompt, about 140 words: one script and one check at the end. No loop, no sub-agents.

````text
I want to turn every HEIC photo in a folder into a JPG. Great means I point it at a folder once and every picture is there, looking as good as the original and the right way up. Write a Python 3 script, heic2jpg.py, that takes the folder as an argument and saves a .jpg with the same name next to each .heic. Keep the originals, and skip a photo that already has its .jpg. Print one line per file, with the reason if it failed. Use Pillow with pillow-heif. Then try it twice on a temp folder with three sample HEIC images, one taken sideways, and show me both outputs. "Every picture is there": count them. "As good as the original and the right way up": open each JPG beside its original and compare colours, detail and direction.
````

The prompt is 139 words.

**Run notes**

- Paste it into Claude Code, or any agent that can run Python, in the folder where you want the script.

**Assumptions**

- Great means: one go, every picture there, as good as the original and the right way up.
- The original files are kept.
- Each JPG is written next to its source file.

**Left out, offered instead**

- Converting subfolders as well.
- A setting for JPG quality.
- Keeping the photo's date, so the JPGs sort by when they were taken.

## Why it came out this way

**The goal.** The first two sentences say what the user wants and what great looks like. The user didn't
say the second part, so it is listed as an assumption. It earns its place at once: "the right way up"
is what a plain converter gets wrong with photos taken sideways, and a script can pass every check
about file counts and still do that.

**The ledger**

- **Asked:** a script; HEIC to JPG; a whole folder at once.
- **Needed:** three sample images, one of them sideways, each compared with its original. The prompt
  quotes the two promises it made, "every picture is there" and "as good as the original and the right way
  up", and says how each is checked. A second run, because running it
  twice should do no harm. Keeping the originals, because nobody wants to
  lose photos to a converter; it is an assumption the user can overrule.
- **Extras:** subfolders, a quality setting, metadata copying, a GUI, parallel conversion. They are
  offered under the prompt. The prompt itself doesn't list them as forbidden: it says what to build.

**Size.** One artifact that can be checked at a glance, so Micro: a single paragraph with no headings.

**Loop.** None. There is one pass and one check, so the prompt asks for the check once at the end.

**Sub-agents.** None. The whole job is a handful of tool calls.
