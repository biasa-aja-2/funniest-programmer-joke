"""Funniest Programmer Joke — The One-Liner Room.

Writes one line of programmer comedy about rubber-duck debugging to
/output/entry.txt. Pure stdlib only (os, sys).

Why it lands: every programmer has explained a bug out loud to a
silent object and found the fix mid-sentence — the duck is the
perfect straight man because it never interrupts. The joke flips the
credit at the end: the mute bystander who did nothing gets praised
at standup, while the engineer who fixed it watches. It is a desk
story, not a setup-and-punchline gag, which is why it reads like
something a teammate would actually say.
"""

import os
import sys

LINE = "I explained my bug to the rubber duck. It said nothing, I fixed it myself \u2014 and now the duck takes credit in standup."
# The joke works because the twist flips the roles: the silent rubber
# duck — the classic debugging companion — walks away with the credit
# at standup for work it did not do. The setup (explaining the bug out
# loud) is the most recognisable debugging ritual in programming; the
# middle beat ("It said nothing, I fixed it myself") makes the fix
# feel earned, so the final phrase lands as an office joke every
# programmer has lived: a mute bystander gets the praise. At 117 chars
# it fits the 140-character gate and reads like something said aloud at
# a desk.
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

    print("wrote %s (%d chars, within the 1-%d char gate)" % (path, len(text), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
