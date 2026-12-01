# 07 · Governance

## RAID log (extract)

| Type | Item | Impact | Mitigation / owner |
|---|---|---|---|
| Risk | Low adoption | High | Pilot, training, champions / Ops |
| Risk | Integration failures | High | Contract tests, fallback queue / Architect |
| Risk | Migration errors | High | Reconcile counts, sample records / Data lead |
| Risk | Scope creep | Medium | Prioritised backlog & change control / PO |
| Assumption | Eligible automation categories agreed in discovery | Medium | Confirm in week 1–2 workshops |
| Issue | Historical tickets lack reliable timestamps | Medium | Establish fresh 4-week baseline |
| Dependency | Identity group mapping available | High | Security design sessions |

## Decision log

| ID | Decision | Rationale | Status |
|---|---|---|---|
| D-01 | Recommend ITSM SaaS configuration | Faster standardisation vs custom build | Proposed |
| D-02 | Deterministic routing first; AI later | Explainability & operational certainty | Proposed |
| D-03 | Single pre-breach escalation alert | Avoid alert fatigue | Proposed |

## Change control

All scope changes require: impact on KPI targets, sprint capacity, and risk register update before PO acceptance.
