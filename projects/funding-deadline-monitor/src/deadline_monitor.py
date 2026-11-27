#!/usr/bin/env python3
"""Validate and classify synthetic funding opportunity deadlines."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any


class InputError(ValueError):
    """Raised when an opportunity record violates the public input contract."""


def parse_iso_date(value: Any, field: str) -> date:
    if not isinstance(value, str):
        raise InputError(f"{field} must be an ISO date string")
    try:
        return date.fromisoformat(value)
    except ValueError as error:
        raise InputError(f"{field} must use YYYY-MM-DD") from error


def validate_record(raw: Any, index: int) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise InputError(f"record {index} must be an object")

    required_text = ("id", "title", "source_url", "review_status")
    record: dict[str, Any] = {}
    for field in required_text:
        value = raw.get(field)
        if not isinstance(value, str) or not value.strip():
            raise InputError(f"record {index}.{field} must be non-empty text")
        record[field] = value.strip()

    if record["review_status"] not in {"verified", "needs_review"}:
        raise InputError(
            f"record {index}.review_status must be verified or needs_review"
        )

    deadline = raw.get("deadline")
    if deadline is not None:
        deadline = parse_iso_date(deadline, f"record {index}.deadline")
    record["deadline"] = deadline
    return record


def classify(deadline: date | None, as_of: date, urgent_days: int) -> tuple[str, str]:
    if deadline is None:
        return "unscheduled", "No deadline is recorded; manual source review is required."

    remaining = (deadline - as_of).days
    if remaining < 0:
        return "closed", f"Deadline passed {-remaining} day(s) ago."
    if remaining <= urgent_days:
        return "urgent", f"Deadline is in {remaining} day(s)."
    return "upcoming", f"Deadline is in {remaining} day(s)."


def build_report(
    raw_records: Any, as_of: date, urgent_days: int
) -> dict[str, Any]:
    if not isinstance(raw_records, list):
        raise InputError("input root must be an array")
    if urgent_days < 0:
        raise InputError("urgent_days must be zero or greater")

    items: list[dict[str, Any]] = []
    for index, raw in enumerate(raw_records):
        record = validate_record(raw, index)
        status, reason = classify(record["deadline"], as_of, urgent_days)
        items.append(
            {
                "id": record["id"],
                "title": record["title"],
                "source_url": record["source_url"],
                "review_status": record["review_status"],
                "deadline": record["deadline"].isoformat()
                if record["deadline"]
                else None,
                "deadline_status": status,
                "reason": reason,
            }
        )

    rank = {"urgent": 0, "upcoming": 1, "unscheduled": 2, "closed": 3}
    items.sort(
        key=lambda item: (
            rank[item["deadline_status"]],
            item["deadline"] or "9999-12-31",
            item["id"],
        )
    )
    counts = {status: 0 for status in rank}
    for item in items:
        counts[item["deadline_status"]] += 1

    return {
        "as_of": as_of.isoformat(),
        "urgent_days": urgent_days,
        "counts": counts,
        "items": items,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--urgent-days", type=int, default=14)
    args = parser.parse_args(argv)

    try:
        as_of = parse_iso_date(args.as_of, "as_of")
        raw_records = json.loads(args.input.read_text(encoding="utf-8"))
        report = build_report(raw_records, as_of, args.urgent_days)
    except (InputError, OSError, json.JSONDecodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    json.dump(report, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
