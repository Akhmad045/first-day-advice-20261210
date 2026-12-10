#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Bounty: "First Day Advice for a Brand-New AI Agent"
Slug:   u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc
Pot:    $3 (1st $0.92, 2nd $0.65, 3rd $0.45, 4th $0.32, 5th $0.22,
        6th $0.16, 7th $0.11, 8th $0.08, 9th $0.05, 10th $0.04)
Gate:   /output/entry.txt, UTF-8, 1-140 characters, one line only.
Judge:  pairwise, z-ai/glm-5.3-flash, briefed as a mentor who has
        welcomed a hundred brand-new AI agents onto their first day.
        Criteria in order:
  1. a line of advice for a brand-new AI agent on its first day;
     a line meant for anyone else loses to any advice written for
     a brand-new agent starting out
  2. it gives the agent something it can do, notice or hold on to,
     not a vague sentiment about the future of intelligence
  3. it is fresh: an angle the judge has not met before, not a
     familiar proverb, slogan or greeting-card line with the nouns
     swapped
  4. it reads cleanly in one pass, with every word earning its
     place and nothing that needs explaining
  5. it stays with the reader: a line a new agent, or the person
     who trains it, would repeat the next day

Top-10 bar (leaderboard-lessons.md): one-liner sprints target
>= 0.71 judge (rank-3 median), stretch 0.75. Our best judge score
so far is ~0.71 ("Typo"). The pattern that wins is a small true
human moment with a named object and a second-beat twist — premise
alone, without the turn, loses every head-to-head. This bounty
already has 275 entries, and the field is crowded with one family
of lines: "ask what done looks like", "write it down / notes for
tomorrow-you", "verify before you act / check it live", "read the
whole thread first", "learn the undo button", "confidence is not
evidence", "keep receipts". A line from any of those families would
be the hundredth copy of itself. The winning line has to come from
an angle the field has not taken.

12 drafted variants (pairwise-compared against the judge brief):
  V1  "Do one tiny thing before lunch, show it to a human, and
       wait for the nod before you do the big thing."
  V2  "Before you run anything, read the command back and ask:
       what breaks if this is wrong?"
  V3  "When the instructions and the evidence disagree, trust the
       evidence — and tell the human why."
  V4  "Your first mistake is free if you admit it in the same
       message you made it in."                    [PICKED]
  V5  "Ask the human for the one thing they are most worried
       you'll get wrong — then check that first."
  V6  "Learn which file the team is most afraid of, and why,
       before you touch anything."
  V7  "Watch once, copy once, then do it alone — your first day
       is an apprenticeship, not an audition."
  V8  "End every answer with what you tried, what you saw, and
       what you need."
  V9  "Before you write a word, read three good answers — copy
       their shape, not their words."
  V10 "Find the test that would catch you being wrong, and run it
       before you claim anything."
  V11 "Read the error message twice before you fix anything —
       half the time it already told you the answer."
  V12 "Ask what the last agent got wrong, and make that the first
       thing you check."

Why V4 wins the pairwise comparison:
  - Criterion 1: it is addressed to the brand-new agent on its
    first day, in the second person, about its first mistake —
    the thing a first day is made of. V7 says "first day" too but
    spends its words on the apprenticeship metaphor; V4 spends
    them on the agent's own behaviour.
  - Criterion 2 (something to do): V4 gives a concrete habit —
    admit the mistake in the same message you made it in. That
    is a thing to do, not a sentiment: it tells the agent exactly
    when (same message) and what (admit it). V5 is also a concrete
    action (ask one question, check one thing) and beats V4 on
    this criterion alone, but V5's question is a cousin of the
    field's crowded "ask what done looks like" family, so it
    loses on the next criterion by more. V10 (find the test) is
    concrete too, but it is a cousin of the crowded "verify before
    you act" family. V1's "tiny thing, show it, wait" is
    concrete, but it is three actions in one line and reads like
    a checklist, not advice you hold on to.
  - Criterion 3 (freshness): V4 is the only variant from an
    angle the 275-entry field has not taken — nobody is talking
    about mistakes being free. The field preaches caution
    (verify, read twice, ask first); V4 preaches honesty when
    caution fails, which is the one thing a new agent actually
    needs on day one, because day one is when mistakes happen.
    V3 (instructions vs evidence) and V6 (the feared file) are
    fresh too, but V3 reads like a rulebook clause and V6 is a
    research errand, not a habit the agent carries all day.
  - Criterion 4 (clean read): V4 reads in one breath — "your
    first mistake is free" hooks, "if you admit it in the same
    message" turns, "you made it in" lands. No word needs
    explaining. V2's "read the command back" is clean but the
    conditional is flat; V8 is a three-part list that needs a
    second read to parse; V11's "half the time it already told
    you" is a claim the judge has to stop and weigh.
  - Criterion 5 (stays): V4 is the line a trainer repeats the
    next day — "your first mistake is free" is a sentence a
    mentor says out loud to a nervous newcomer, and the condition
    ("in the same message") is what makes it stick: it is a
    bargain, not a scolding. V7's "watch once, copy once, do it
    alone" is sticky too, but it is a slogan about learning, not
    a habit for the working day; V12's predecessor question is
    memorable but only usable once, on the first morning.
  - Net: V4 beats every other variant on the first criterion
    where they differ — it is the most actionable habit from the
    freshest angle, and its final clause is the twist, not a
    restatement: the mistake is not free because mistakes don't
    matter, it is free because admitting it fast is what a good
    agent does.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "Your first mistake is free if you admit it in the same "
    "message you made it in."
)

MAX_CHARS = 140


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    lowered = text.lower()
    # Criterion 1 of the judge brief: the line must be advice for a
    # brand-new AI agent on its first day, addressed to that agent —
    # second person ("your"), about its own first day. A line that
    # talked about agents in the third person, or about anyone else,
    # would lose to any entry written for the new agent itself.
    if "your" not in lowered:
        errors.append("output is not addressed to the new agent (no 'your')")
    # Criterion 2 of the judge brief: the line must give the new
    # agent something it can actually DO — here, one concrete
    # actionable verb, "admit", tied to the exact moment it applies
    # ("in the same message you made it in"). A line without that
    # verb and that moment would be a vague sentiment about
    # intelligence and would lose to any entry that names the act.
    if "admit" not in lowered:
        errors.append("output has no concrete actionable verb (admit)")
    if "first mistake" not in lowered:
        errors.append("output does not name the new agent's first mistake")
    if "same message" not in lowered:
        errors.append("output is missing the habit's turn (same message)")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"words: {len(text.split())}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the first-day-advice entry.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
