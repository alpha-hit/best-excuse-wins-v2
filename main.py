"""Round 2 excuse writer for the Best Excuse Wins bounty.

Prints one excuse for a missed deadline and, when the grader sets
MAKEFUN_OUTPUT_DIR, saves it as entry.txt there. Pure stdlib, no
clock, no network, no randomness: repeated runs are byte-identical.

The excuse: a fifteen-minute standup stretched to four hours and
fourteen minutes, and by the time it finally ended, the deadline had
gone to HR and filed a complaint against its own author.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "I missed the deadline because a 15-minute standup ran for four "
    "hours and fourteen minutes, and by the time it ended the deadline "
    "had filed a complaint against me with HR."
)


def gate_results(text):
    """Return a list of gate failures for the finished line."""
    found = []
    words = text.split()
    checks = [
        ("single line", "\n" not in text),
        ("opens as a deadline excuse", text.startswith("I missed the deadline because")),
        ("ends with a period", text.endswith(".")),
        ("exactly one sentence", text[:-1].count(".") == 0),
        ("20 to 45 words", 20 <= len(words) <= 45),
        ("100 to 300 characters", 100 <= len(text) <= 300),
        ("names the four-hour standup", "four hours and fourteen minutes" in text),
        ("names HR", "HR" in text),
    ]
    for label, passed in checks:
        if not passed:
            found.append(label)
    return found


def save_entry(text, folder):
    """Write the line to entry.txt inside folder, then read it back."""
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != text + "\n":
        return "entry.txt did not read back the same"
    return None


def run():
    failures = gate_results(EXCUSE)
    if failures:
        for label in failures:
            print("gate failed: " + label, file=sys.stderr)
        return 1
    print(EXCUSE)
    print("%d words, %d characters" % (len(EXCUSE.split()), len(EXCUSE)))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        problem = save_entry(EXCUSE, folder)
        if problem:
            print("FAIL: " + problem, file=sys.stderr)
            return 1
        print("saved to " + folder + "/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
