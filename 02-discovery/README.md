# 02 · Discovery & Stakeholder Engagement

## Stakeholder register

| Stakeholder | Interest / decision authority | Engagement cadence |
|---|---|---|
| Sponsor / product owner | Funding, outcomes, scope, backlog | Fortnightly steering |
| Service desk manager | Routing, SLAs, workload | Weekly workshops |
| Employees / requesters | Usability & request visibility | Interviews + pilot |
| Security / identity team | Access, segregation, approval | Control reviews |
| Architect / integration | Interfaces, feasibility, constraints | Design sessions |
| QA & operations | Test coverage & support readiness | Sprint reviews / UAT |

## RACI (core artefacts)

| Artefact | Sponsor | Service desk mgr | Security | Architect | BA |
|---|---|---|---|---|---|
| Business case / charter | A | C | C | C | R |
| Process models | C | A | C | C | R |
| Requirements (FR/NFR) | A | C | C | C | R |
| Interface contracts | C | I | C | A | R |
| UAT pack | A | R | C | C | C |
| Release readiness | A | R | C | C | C |

*R = Responsible, A = Accountable, C = Consulted, I = Informed*

## Elicitation plan

1. Review ticket samples (volume, categories, rework, SLA misses)  
2. Shadow service desk staff during peak hours  
3. Map handoffs in a cross-functional workshop  
4. Validate SLA definitions with operations & sponsor  
5. Run a prototype walkthrough with requesters  
6. Record conflicts, assumptions and decisions with named owners  

## Workshop notes (simulated)

**Theme:** “Where does waiting time hide?”  
**Finding:** ~40% of elapsed time sits in approval queues without reminder/escalation.  
**Decision proposed:** policy-based approvals with single escalation path before breach.  
**Open question:** which request types are automation-eligible in pilot?
