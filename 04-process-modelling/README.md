# 04 · Process Modelling

## AS-IS

```mermaid
flowchart TD
  A[Employee emails service desk] --> B[Analyst creates ticket]
  B --> C[Manual triage & classification]
  C --> D{Approval required?}
  D -->|Yes| E[Approval requested ad hoc]
  D -->|No| F[Engineer assigned manually]
  E --> F
  F --> G[Resolution]
  G --> H[Manual reporting]
```

## TO-BE

```mermaid
flowchart TD
  A[Employee uses service portal] --> B[Ticket validated & created]
  B --> C[Rules classify & route]
  C --> D{Approval policy?}
  D -->|Required| E[Policy-based approval]
  D -->|Not required| F[Fulfilment / automation]
  E -->|Approved| F
  E -->|Rejected| X[Close with reason]
  F --> G[SLA timer & escalation active]
  G --> H[Closure, notification & BI]
```

## Exception paths

| Exception | Handling |
|---|---|
| Missing required fields | Return to requester |
| Unknown category | Manual triage queue |
| Rejected approval | Close with reason |
| Failed provisioning | Hold & investigate — do not mark complete |

## Gap analysis (summary)

| Gap | Impact | Design response |
|---|---|---|
| No single intake channel | Duplicates / lost requests | Portal + catalogue |
| Manual routing | Slow assignment | Configurable rules |
| Weak approval evidence | Audit & delay risk | Role-based workflow + logging |
| After-the-fact SLA view | Breaches discovered late | Live timers + pre-breach alerts |
