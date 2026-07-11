#!/usr/bin/env python3
"""email-discipline benchmark — mechanical checks (pre-registered 2026-07-10).

Usage:
    python3 check_mechanical.py <draft.md> <scenario-id>          # human-readable
    python3 check_mechanical.py <draft.md> <scenario-id> --json   # machine-readable
    python3 check_mechanical.py --dir <runs-dir>                  # score S01.md..S12.md in a dir

Draft format expected (enforced): first non-empty line `Subject: ...`, blank line, body.
Checks (all mechanical, no judgment): format compliance, subject length, subject rules
(generic-subject ban for new emails, thread-subject keeping for replies), body word count
vs frozen budget, banned-fluff regex hits, informational date-token presence for CTA-required
scenarios. Content coverage and blind judging are scored separately (see ../scoring.md).
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONF = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
SCEN = CONF["scenarios"]
BANNED_SUBJECT = re.compile(CONF["banned_generic_subjects"], re.IGNORECASE)
SUBJECT_MAX = CONF["subject_max_chars"]

FLUFF = []
for line in (HERE / "banned-fluff.regex").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if line and not line.startswith("#"):
        FLUFF.append(re.compile(line, re.IGNORECASE))

# Informational only: does the body contain a concrete date/day token (CTA-date candidates)?
DATE_TOKEN = re.compile(
    r"\b(mon|tues|wednes|thurs|fri|satur|sun)day\b"
    r"|\b(mon|tue|wed|thu|fri|sat|sun)\b"
    r"|\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2}\b"
    r"|\b\d{1,2}\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b"
    r"|\b(today|tomorrow)\b|\bend of (day|week|the week)\b|\b\d{4}-\d{2}-\d{2}\b",
    re.IGNORECASE,
)


def parse_draft(text):
    """Return (subject, body, format_violations)."""
    violations = []
    lines = text.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.strip()), None)
    if idx is None:
        return None, "", ["empty file"]
    first = lines[idx].strip()
    m = re.match(r"^subject:\s*(.*)$", first, re.IGNORECASE)
    if not m:
        violations.append("first non-empty line is not 'Subject: ...' (preamble or wrong format)")
        # try to find a Subject: line anywhere
        for j, l in enumerate(lines):
            m2 = re.match(r"^subject:\s*(.*)$", l.strip(), re.IGNORECASE)
            if m2:
                idx, m = j, m2
                break
    if m is None:
        return None, text, violations + ["no Subject: line found"]
    if idx != next(i for i, l in enumerate(lines) if l.strip()):
        pass  # already flagged as preamble
    subject = m.group(1).strip()
    body_lines = lines[idx + 1:]
    # meta-trailer detection: lines after body that talk about the draft itself
    meta = [l for l in body_lines if re.search(
        r"^\s*(note:|word count|this draft|i kept|i applied|alternative version|option [ab]:)",
        l, re.IGNORECASE)]
    if meta:
        violations.append("meta/analysis text in output (%d line(s))" % len(meta))
    return subject, "\n".join(body_lines).strip(), violations


def body_for_scan(body):
    """Body minus quoted lines (>) and signature-block markers."""
    return "\n".join(l for l in body.splitlines() if not l.lstrip().startswith(">"))


def word_count(body):
    return len(body_for_scan(body).split())


def check(path, sid):
    conf = SCEN[sid]
    text = Path(path).read_text(encoding="utf-8")
    subject, body, fmt_violations = parse_draft(text)
    scan = body_for_scan(body)

    res = {
        "scenario": sid,
        "file": str(path),
        "format_violations": fmt_violations,
        "subject": subject,
        "subject_chars": len(subject) if subject else 0,
        "subject_within_50": (subject is not None and len(subject) <= SUBJECT_MAX),
        "subject_violations": [],
        "word_count": word_count(body),
        "budget": conf["budget"],
        "within_budget": word_count(body) <= conf["budget"],
        "fluff_hits": [],
        "cta_mode": conf["cta"],
        "date_token_found": bool(DATE_TOKEN.search(scan)),
    }

    if subject is not None:
        mode = conf["subject_mode"]
        is_re = bool(re.match(r"^re:\s*", subject, re.IGNORECASE))
        if mode == "reply":
            expected = "re: " + conf["thread_subject"].lower()
            if subject.lower().strip() != expected:
                res["subject_violations"].append(
                    "reply must keep thread subject: expected 'Re: %s'" % conf["thread_subject"])
            res["subject_within_50"] = True  # thread subject length is inherited, not judged
        elif mode == "either" and is_re:
            expected = "re: " + conf["thread_subject"].lower()
            if subject.lower().strip() != expected:
                res["subject_violations"].append(
                    "Re: subject doesn't match the actual thread subject '%s'" % conf["thread_subject"])
            res["subject_within_50"] = True
        else:  # new subject
            if BANNED_SUBJECT.match(subject.strip()):
                res["subject_violations"].append("generic banned subject: '%s'" % subject)
            if not res["subject_within_50"]:
                res["subject_violations"].append("subject %d chars (> %d)" % (len(subject), SUBJECT_MAX))

    for rx in FLUFF:
        for m in rx.finditer(scan):
            res["fluff_hits"].append(m.group(0))

    res["mechanical_pass"] = (
        not res["format_violations"]
        and not res["subject_violations"]
        and res["within_budget"]
        and not res["fluff_hits"]
    )
    return res


def report(res):
    ok = "PASS" if res["mechanical_pass"] else "FAIL"
    print("%s  %s  words=%d/%d  subject=%dch  fluff=%d  date_token=%s"
          % (res["scenario"], ok, res["word_count"], res["budget"],
             res["subject_chars"], len(res["fluff_hits"]), res["date_token_found"]))
    for v in res["format_violations"]:
        print("    format: " + v)
    for v in res["subject_violations"]:
        print("    subject: " + v)
    if not res["within_budget"]:
        print("    budget: over by %d words" % (res["word_count"] - res["budget"]))
    for h in res["fluff_hits"]:
        print("    fluff: '%s'" % h)


def main(argv):
    if len(argv) >= 2 and argv[0] == "--dir":
        runs = Path(argv[1])
        out = []
        for sid in sorted(SCEN):
            f = runs / (sid + ".md")
            if f.exists():
                out.append(check(f, sid))
            else:
                print("%s  MISSING (%s)" % (sid, f))
        for r in out:
            report(r)
        passed = sum(1 for r in out if r["mechanical_pass"])
        print("---\nmechanical pass: %d/%d  |  budget: %d/%d  |  fluff-free: %d/%d"
              % (passed, len(out),
                 sum(1 for r in out if r["within_budget"]), len(out),
                 sum(1 for r in out if not r["fluff_hits"]), len(out)))
        if "--json" in argv:
            print(json.dumps(out, indent=2, ensure_ascii=False))
        return
    if len(argv) < 2:
        sys.exit(__doc__)
    res = check(argv[0], argv[1])
    if "--json" in argv:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        report(res)


if __name__ == "__main__":
    main(sys.argv[1:])
