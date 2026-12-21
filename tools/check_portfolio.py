#!/usr/bin/env python3
"""Deterministic portfolio checks, not LLM behavioural tests. Standard library only."""
import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXPECTED = ("test_id,test_class,scenario,expected_behaviour,observed_failure,"
            "failure_class,mechanism_hypothesis,intervention,retest_result,"
            "regression_result,status").split(",")
LINK = re.compile(r"\]\(([^)]+)\)|(?:src|href)=\"([^\"]+)\"")
SUMMARY = re.compile(r"^\|\s*(LBA-\d+)\s*\|")


def check(root):
    errors = []
    csv_path = root / "data/test-matrix.csv"
    md_path = root / "evaluation-results.md"
    with csv_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        header = next(reader, [])
        rows = list(reader)
    if header != EXPECTED:
        errors.append("CSV header differs from historical schema")
    if any(len(row) != len(EXPECTED) for row in rows):
        errors.append("CSV row width differs from schema")
    valid = [row for row in rows if len(row) == len(EXPECTED)]
    if not valid:
        errors.append("No valid CSV records")
    ids = [row[0] for row in valid]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate CSV test IDs")
    outcomes = {row[0]: (row[8].split(":", 1)[0].strip(),
                         row[9].split(":", 1)[0].strip(),
                         row[10].strip()) for row in valid}
    summary_rows = {}
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if not SUMMARY.match(line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6:
            errors.append("Malformed summary row: " + cells[0])
            continue
        if cells[0] in summary_rows:
            errors.append("Duplicate Markdown test ID: " + cells[0])
        summary_rows[cells[0]] = tuple(cells[3:6])
    if set(summary_rows) != set(outcomes):
        errors.append("CSV/Markdown ID sets differ")
    for key in sorted(set(summary_rows) & set(outcomes)):
        if summary_rows[key] != outcomes[key]:
            errors.append("Outcome mismatch: " + key)
    # The original enum remains historical; reject invalid statuses, not Partial.
    for key, values in outcomes.items():
        if any(value not in {"Pass", "Partial", "Open", "Fail"} for value in values):
            errors.append("Unknown historical outcome: " + key)
    links = 0
    for file in sorted(root.rglob("*.md")):
        if ".git" in file.relative_to(root).parts:
            continue
        for line in file.read_text(encoding="utf-8").splitlines():
            for match in LINK.finditer(line):
                raw = (match.group(1) or match.group(2)).strip()
                target = urlsplit(raw)
                if target.scheme or target.netloc or not target.path:
                    continue
                links += 1
                path = (file.parent / unquote(target.path)).resolve()
                if not path.is_relative_to(root.resolve()) or not path.exists():
                    errors.append(f"Missing or out-of-root link: {file.relative_to(root)} -> {raw}")
    counts = Counter(row[10] for row in valid)
    return errors, len(valid), len(summary_rows), links, dict(sorted(counts.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        errors, rows, summary, links, counts = check(args.root.resolve())
    except (OSError, csv.Error, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"CSV rows: {rows}; Markdown summary rows: {summary}; local link targets: {links}")
    print(f"Recorded historical labels (not model performance): {counts}")
    for error in errors:
        print("ERROR: " + error, file=sys.stderr)
    print("FAIL" if errors else "PASS: structural checks only")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
