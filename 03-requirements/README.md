# 03 · Requirements

## Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| IT-FR01 | Create a validated request through a single service portal | Must |
| IT-FR02 | Categorise requests and assign using configurable routing rules | Must |
| IT-FR03 | Enforce role-based access and approval authority | Must |
| IT-FR04 | Start SLA clocks and escalate before breach | Must |
| IT-FR05 | Automate approved low-risk requests; route failures to support | Must |
| IT-FR06 | Expose request status and send notifications | Should |
| IT-FR07 | Provide operational dashboard and audit export | Should |
| IT-FR08 | Suggest knowledge articles or AI-assisted classification | Could |

## Non-functional requirements

| ID | Proposed acceptance target |
|---|---|
| IT-NFR01 | 99.9% monthly availability, excluding agreed maintenance |
| IT-NFR02 | 95% of normal portal responses within 2 seconds under agreed load |
| IT-NFR03 | SSO, MFA, least privilege, and logging of privileged actions |
| IT-NFR04 | Support 10,000 registered users; validate expected concurrent load |
| IT-NFR05 | Recovery time objective: 4 hours; recovery point to be agreed |

## Backlog slice (MoSCoW)

**Must (pilot):** portal intake, routing rules, approvals, SLA escalation, identity integration for provisioning.  
**Should:** status notifications, BI dashboard, audit export.  
**Could:** AI classification suggestions (human-reviewed).  
**Won't (this release):** full asset lifecycle, autonomous remediation.

## BRD / FRD extract

Business need → centralised, measurable service fulfilment.  
Business rules → approval authority by role; automation only for approved low-risk categories; failed provisioning never marked complete.  
Dependencies → Entra ID / identity groups, fulfilment APIs, reporting store.
