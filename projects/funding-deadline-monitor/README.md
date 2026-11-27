# Funding Deadline Monitor

A small, dependency-free portfolio sample that turns synthetic funding-opportunity records into a deterministic deadline report.

This is an original clean-room example. It does not contain or reproduce production application source, official programme data, customer data, or eligibility decisions.

## What it demonstrates

- strict JSON input validation;
- explicit date handling with a caller-supplied reference date;
- explainable classifications: `closed`, `urgent`, `upcoming`, and `unscheduled`;
- deterministic ordering and machine-readable output;
- targeted tests covering boundaries and invalid input.

## Run

```bash
python3 src/deadline_monitor.py \
  --input examples/opportunities.json \
  --as-of 2026-11-27 \
  --urgent-days 14
```

## Test

```bash
python3 -m unittest discover -s tests -v
```

## Scope

The classifier prioritizes review; it does not determine legal or financial eligibility. Real opportunity data must retain its official source, capture date, and review status in the system that consumes this output.
