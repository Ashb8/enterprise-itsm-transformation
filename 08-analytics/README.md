# 08 · Analytics (Synthetic)

Synthetic ticket data supports portfolio demonstration of BA + SQL storytelling. **Not real operational data.**

## Metric definitions

| Metric | Definition |
|---|---|
| Mean resolution time | `resolved_at - created_at` (hours) for valid resolved tickets |
| SLA compliance | % valid resolved tickets with a known SLA due time where `resolved_at <= sla_due_at` |
| Automation rate | % eligible tickets with `fulfilment_mode = 'auto'` and success |

## Files

- [`synthetic_tickets.csv`](synthetic_tickets.csv) — sample ticket events  
- [`insights.sql`](insights.sql) — analysis queries  

## Reproduce the analysis

From the repository root, run:

```bash
python 08-analytics/run_analysis.py
```

The Python standard library imports the supplied CSV into an in-memory SQLite database and runs each statement in `insights.sql`; no packages, external database or credentials are required.

## Data quality and interpretation

The supplied 120-row synthetic dataset contains 18 resolved records where the resolution timestamp is earlier than the creation timestamp. The first query lists these records; the duration and SLA metrics exclude them rather than silently treating impossible timestamps as valid. The original data is preserved. The results are illustrative, not operational measurements or evidence of achieved KPI targets.


## Example output from the supplied data

Validated by running the SQL against the 120 supplied synthetic records in SQLite:

- 18 invalid resolved timestamps flagged.
- SLA compliance among valid resolved records with known due times: **11.8%**.
- Successful automation among eligible requests: **56.0%**.

These are reproducible sample outputs, not actual service-desk performance or evidence of delivery.
