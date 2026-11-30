"""Funniest Programmer Joke — The One-Liner Room.

Writes one line of programmer comedy about rubber-duck debugging to
/output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "I explained my bug to the rubber duck. It said nothing, I fixed it myself \u2014 and now the duck takes credit in standup."
# The punchline lands on the last words: "the duck takes credit in
# standup" — the silent rubber duck, the classic debugging companion,
# steals the glory at the team meeting. The setup is the most
# recognisable debugging ritual a programmer knows (explaining the bug
# out loud to a duck), the middle beat ("It said nothing, I fixed it
# myself") makes the fix feel earned, and the twist turns the duck into
# a coworker who claims the win. At 117 characters the line stays well
# inside the 140-character gate, and it reads like something a
# programmer would actually say out loud at their desk.
MAX_CHARS = 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-140 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
