"""Best Excuse Wins (round 2) -- one-line excuse writer.

Writes a single-sentence excuse for missing a deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt (and prints it). Stdlib only, no clock,
no network, no randomness: two runs produce byte-identical output.

The excuse: a 15-minute standup ran for four hours and fourteen
minutes, and by the time it ended the deadline itself had filed a
complaint against the author with HR.
"""

import os
import sys

# The finished line, held as one literal so the validator below can
# check the real output instead of trusting the assembly.
EXCUSE = (
    "I missed the deadline because a 15-minute standup ran for four "
    "hours and fourteen minutes, and by the time it ended the deadline "
    "had filed a complaint against me with HR."
)


def validate(line):
    """Check the finished line against the brief's gate."""
    faults = []
    if line.count("\n"):
        faults.append("line spans more than one line")
    if not line.startswith("I missed the deadline because"):
        faults.append("line does not open as a deadline excuse")
    if not line.endswith("."):
        faults.append("line does not end with a period")
    body = line[:-1]
    if body.count(".") != 0:
        faults.append("line is not a single sentence")
    words = line.split()
    if not 20 <= len(words) <= 45:
        faults.append("word count %d outside 20-45" % len(words))
    if not 100 <= len(line) <= 300:
        faults.append("char count %d outside 100-300" % len(line))
    for detail in ("four hours and fourteen minutes", "HR"):
        if detail not in line:
            faults.append("concrete detail missing: " + detail)
    return faults


def main():
    faults = validate(EXCUSE)
    if faults:
        for fault in faults:
            print("FAIL: " + fault, file=sys.stderr)
        return 1
    print(EXCUSE)
    print("words: %d, chars: %d" % (len(EXCUSE.split()), len(EXCUSE)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != EXCUSE + "\n":
            print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
            return 1
        print("wrote " + path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
