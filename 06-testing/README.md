# 06 · Testing & Traceability

## Traceability matrix (extract)

| Test | Requirement | Scenario | Expected result |
|---|---|---|---|
| IT-TC01 | FR01 | Submit valid request twice with same token | One ticket; stable reference |
| IT-TC02 | FR02 | Known and unknown categories | Correct team or triage queue |
| IT-TC03 | FR03, FR05 | Rejected approval / API failure | No access granted; exception recorded |
| IT-TC04 | FR04 | SLA threshold reached | Escalation emitted once |
| IT-TC05 | NFR03 | Unauthorised role accesses request | Denied and audited |

## UAT focus areas

1. Catalogue completeness for pilot categories  
2. Approval path clarity for managers  
3. Notification usefulness for requesters  
4. Dashboard trust (SLA clocks match operational reality)  

## Exit criteria (proposed)

- Critical requirements pass UAT  
- No unresolved critical defects  
- Support and rollback plans approved by accountable owners  

> Actual sign-off remains **pending** in this simulation.
