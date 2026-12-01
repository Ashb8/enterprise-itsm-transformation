# 08 · Analytics (Synthetic)

Synthetic ticket data supports portfolio demonstration of BA + SQL storytelling. **Not real operational data.**

## Metric definitions

| Metric | Definition |
|---|---|
| Mean resolution time | `closed_at - created_at` for resolved tickets |
| SLA compliance | % tickets where `resolved_at <= sla_due_at` |
| Automation rate | % eligible tickets with `fulfilment_mode = 'auto'` and success |

## Files

- [`synthetic_tickets.csv`](synthetic_tickets.csv) — sample ticket events  
- [`insights.sql`](insights.sql) — analysis queries  

## Example insight narrative

Baseline synthetic set shows long tails in approval wait and lower SLA hit rates for access-request categories — supporting the case for policy workflows and live escalation.
