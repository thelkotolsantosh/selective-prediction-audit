"""Evaluate confidence-based triage against labeled predictions."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from itertools import groupby
from pathlib import Path


def audit(stream, budget):
    if type(budget) is not int or budget < 0:
        raise ValueError("budget must be a nonnegative integer")
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["id", "actual", "predicted", "confidence"]:
        raise ValueError("expected id,actual,predicted,confidence")
    seen = set()
    rows = []
    for number, row in enumerate(reader, 2):
        if len(row) != 4 or not all(field.strip() for field in row):
            raise ValueError(f"record {number} needs four nonempty fields")
        key, actual, predicted, raw = map(str.strip, row)
        if key in seen:
            raise ValueError(f"duplicate ID at record {number}")
        seen.add(key)
        try:
            score = Decimal(raw)
        except InvalidOperation as error:
            raise ValueError(f"invalid confidence at record {number}") from error
        if not score.is_finite() or not 0 <= score <= 1:
            raise ValueError(f"confidence outside [0,1] at record {number}")
        rows.append((score, key, actual != predicted))
    if not rows:
        raise ValueError("no predictions")
    errors = sum(row[2] for row in rows)
    review = []
    captured = 0
    for score, group in groupby(sorted(rows), key=lambda row: row[0]):
        batch = list(group)
        if len(review) + len(batch) > budget:
            break
        review.extend(key for _, key, _ in batch)
        captured += sum(wrong for _, _, wrong in batch)
    retained = len(rows) - len(review)
    return {
        "review_ids": review,
        "unused_budget": budget - len(review),
        "errors_total": errors,
        "errors_in_review": captured,
        "error_capture": captured / errors if errors else None,
        "coverage": retained / len(rows),
        "retained_error_rate": (errors - captured) / retained if retained else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--budget", required=True, type=int)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(audit(stream, args.budget), indent=2))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
