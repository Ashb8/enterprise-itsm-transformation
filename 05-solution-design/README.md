# 05 · Solution Design

## Logical architecture

```mermaid
flowchart LR
  P[Employee portal] --> W[ITSM workflow & rules]
  W --> I[Identity platform / Entra ID]
  W --> F[Fulfilment APIs]
  W --> A[Audit & reporting store]
  A --> B[Power BI]
```

Candidate platforms (not selected): ServiceNow or Jira Service Management.

## Interface requirements

| Interface | Data / control requirements |
|---|---|
| Identity / Entra ID | SSO, group membership, approved provisioning; scoped service identity |
| Fulfilment API | Request ID, category, approved action, status, correlation ID; timeouts & bounded retries |
| Reporting data | Ticket events, assigned group, SLA due time, closure status; restricted access |

## Key data entities

- **Request** — `request_id`, category, status  
- **SLA event** — `request_id`, due_at, event_at  
- **Approval** — `approval_id`, request_id, decision, actor  
- **User** — `user_id`, role  
- **Audit event** — `correlation_id`, event_type, timestamp  

## User stories & acceptance criteria

| Story | Acceptance (Given / When / Then) |
|---|---|
| IT-US01 / FR01 | Given valid required fields, when submitted, then create one ticket and return its reference |
| IT-US02 / FR02 | Given a recognised category, when submitted, then assign to mapped team and start SLA; unmapped → triage |
| IT-US03 / FR03,05 | Given an access request, when approval missing/rejected, then do not provision; on approval log actor & outcome |
| IT-US04 / FR04 | Given an open ticket nearing SLA threshold, when threshold reached, then alert assigned team once |

## Design decision

Prefer deterministic routing for first release; AI suggestions only as optional human-reviewed enhancement.
