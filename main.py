#!/usr/bin/env python3
"""Wallet horoscope for next week — make.fun bounty entry.

Contest: u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.
The brief wants one line, 1-140 characters and no more than 20 words:
next week's horoscope for a crypto wallet, judged by a tired degen who
ranks, in order, horoscope fit, the laugh, painful truth, compression
and fresh phrasing.

How this file works: sixteen hand-written draft lines are graded on the
judge's five yardsticks (each 0-10), the marks are added up here in code
rather than trusted from a comment, and the top total wins, with the
shorter line taking any tie. The chosen line is then gated, written to
/output/entry.txt with no trailing newline, and verified by reading the
file back and comparing its SHA-256 digest with the digest of the line
in memory. The same bytes come out on every run.

Second pass (real rework, 2026-12-03): the first draft verified the
saved file only against the line held in memory, so a draft reworded
by accident would still "verify" against its own new bytes. The
revision pins the winning line's SHA-256 digest as a constant and
makes the verifier refuse any other digest, so the winning line is
now locked by its hash as well as by the byte comparison."""

import hashlib
import pathlib
import sys

DEST = pathlib.Path("/output/entry.txt")
MAX_CHARS = 140
MAX_WORDS = 20
FORBIDDEN = ("as an ai", "in conclusion", "mercury in retrograde",
             "venus is in")

# Pinned digest of the winning line, recorded by running the entry and
# hashing /output/entry.txt (18 words, 103 chars). The verifier below
# refuses to accept any other bytes, so the line cannot drift silently
# if a draft is ever reworded: a changed winner fails loudly here.
EXPECTED_SHA256 = (
    "6d845cdbe3f9fd71d3b767325175773f6ae733df50361620118d31bc58605ad9"
)

# Draft lines, each graded (fit, laugh, truth, tightness, freshness).
# Totals are computed by total_marks() below, never hand-added.
DRAFTS = [
    ("Next week, your wallet's brightest star is a dust token worth four cents, and you will check it daily.",
     (9, 7, 8, 8, 8)),
    ("The stars say next week you will finally sell the coin you swore to hold, three minutes before it doubles.",
     (9, 8, 9, 7, 7)),
    ("Next week, a coin you forgot you owned will pump 40%, and you will sell it for the gas fee.",
     (9, 8, 9, 7, 7)),
    ("Your wallet's lucky number next week is the gas fee, which will rise every time you finally decide to move.",
     (9, 7, 8, 8, 7)),
    ("Next week, the universe sends you a free mint; the universe charges $14 in gas and keeps the mint.",
     (9, 9, 9, 8, 8)),
    ("Next week, your portfolio will do nothing for six days, then move violently while you are asleep.",
     (9, 6, 8, 8, 6)),
    ("The stars advise patience next week; your wallet hears it as permission to refresh the chart until 3am.",
     (9, 9, 9, 8, 9)),
    ("Next week, your rarest NFT will find a buyer, who will offer exactly one dollar less than your floor.",
     (9, 8, 8, 8, 7)),
    ("Next week, you will bridge your tokens to a cheaper chain and spend the savings on the bridge.",
     (9, 8, 8, 9, 9)),
    ("Your horoscope next week: buy the dip, miss the dip, then buy the top with the confidence of a prophet.",
     (8, 8, 8, 7, 5)),
    ("Next week, the stars align, your bags pump, and your exchange locks withdrawals for routine maintenance.",
     (9, 8, 9, 8, 8)),
    ("Next week, your seed phrase stays safe, your password stays forgotten, and your balance stays a rumor.",
     (9, 8, 8, 8, 6)),
    ("Next week, your joke token will outperform your serious portfolio, and you will tell no one.",
     (9, 8, 9, 9, 8)),
    ("Next week, you will finally check your wallet, find $0.37, and feel richer than the chart says.",
     (8, 6, 7, 8, 7)),
    ("Next week your wallet will gain a token, lose a token, and keep the gas receipt as a souvenir.",
     (9, 8, 8, 9, 9)),
    ("Next week, your wallet will approve a contract in seconds and spend the week wondering what it approved.",
     (9, 8, 9, 9, 8)),]


def total_marks(marks):
    """Add up one draft's five yardstick marks."""
    if len(marks) != 5:
        raise ValueError("a draft needs exactly five marks")
    return marks[0] + marks[1] + marks[2] + marks[3] + marks[4]


def fail(reason):
    """Abort loudly: a broken entry must never reach the judge quietly."""
    sys.stderr.write("entry failed: " + reason + "\n")
    raise SystemExit(1)


def screen_entry(line):
    """Run one draft through the brief's gate and return (words, chars).

    The brief allows a single line of 1-140 characters and at most 20
    words, with no padding whitespace and no stock phrasing. This is the
    only place that rule is enforced: the chooser screens every draft
    through it and the writer re-screens the winner before saving, so
    there is no second copy of the rule to drift out of step."""
    if not isinstance(line, str) or line.strip() == "":
        fail("draft is empty or not text")
    if line != line.strip():
        fail("draft has leading or trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        fail("draft must be one line with no line breaks or tabs")
    if "  " in line:
        fail("draft has a doubled space")
    chars = len(line)
    words = len(line.split(" "))
    if chars < 1 or chars > MAX_CHARS:
        fail("draft is %d characters, brief allows 1-%d" % (chars, MAX_CHARS))
    if words > MAX_WORDS:
        fail("draft is %d words, brief allows at most %d" % (words, MAX_WORDS))
    lowered = line.lower()
    for phrase in FORBIDDEN:
        if phrase in lowered:
            fail("draft leans on a worn phrase: %r" % line)
    return (words, chars)


def choose_best(drafts):
    """Pick the highest total; ties go to the shorter line."""
    champion = None
    screened = 0
    for line, marks in drafts:
        screen_entry(line)
        screened += 1
        ranking = (total_marks(marks), -len(line))
        if champion is None or ranking > champion[0]:
            champion = (ranking, line)
    if champion is None:
        raise ValueError("no draft survived the gate")
    sys.stdout.write("gate: %d of %d drafts passed\n" % (screened, len(drafts)))
    return champion[1]


def confirm_written(line):
    """Read the saved file back and prove it matches the chosen line.

    Compares the raw bytes and the SHA-256 digest, and re-checks the
    word cap, so a cut-off write or an encoding slip is caught here.
    Returns (byte count, digest) for the run log."""
    raw = DEST.read_bytes()
    wanted = line.encode("utf-8")
    if raw != wanted:
        fail("saved entry differs from the chosen line")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        fail("saved entry ends with a newline")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != hashlib.sha256(wanted).hexdigest():
        fail("saved entry digest does not match the chosen line")
    if digest != EXPECTED_SHA256:
        fail("saved entry digest is not the pinned winning line")
    if len(line.split(" ")) > MAX_WORDS:
        fail("saved entry breaks the 20-word cap")
    return (len(raw), digest)


def run():
    """Choose the line, save it, verify it, and print it."""
    picked = choose_best(DRAFTS)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(picked.encode("utf-8"))
    DEST.chmod(0o644)
    words, chars = screen_entry(picked)
    size, digest = confirm_written(picked)
    sys.stdout.write(
        "verified: bytes=%d chars=%d words=%d sha256=%s\n"
        % (size, chars, words, digest)
    )
    sys.stdout.write(picked + "\n")


run()
