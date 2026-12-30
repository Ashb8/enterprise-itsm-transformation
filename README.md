# Enterprise ITSM Transformation

![ITSM Hero](assets/images/hero.jpg)

> **Independent simulated case study** · Mid-level / Technical Business Analyst · Australian enterprise context  
> Proposed delivery: **16 weeks** · Organisation size: **~2,500 employees**

Centralise IT service delivery, automate request routing and approvals, improve SLA visibility, and integrate enterprise identity — replacing email, spreadsheets, and fragmented service-desk tools.

---

## Snapshot KPIs (proposed targets)

| Metric | Assumed baseline | Proposed target |
|---|---|---|
| Mean resolution time | 24 hours | **6 hours (−75%)** |
| SLA compliance | 65% | **95%** |
| Automated eligible requests | 10% | **60%** |
| Operating cost / resolved ticket | Baseline to establish | **30% relative reduction** |

![Operations dashboard concept](assets/images/dashboard.jpg)

<p align="center"><em>Concept dashboard — synthetic metrics for portfolio presentation only.</em></p>

---

## Why this case study

Hiring managers often ask: *Can you connect messy operational pain to measurable outcomes, clear requirements, and testable designs?*

This repository shows that end-to-end BA craft:

1. Business case & quantified benefits  
2. Stakeholder engagement & process redesign  
3. Functional / non-functional requirements with priorities  
4. Solution options, architecture & acceptance criteria  
5. Traceability, UAT, RAID and a staged roadmap  

---

## Process at a glance

![TO-BE journey](assets/diagrams/to-be-journey.svg)

```mermaid
flowchart LR
  A[Employee portal] --> B[ITSM rules engine]
  B --> C[Identity / fulfilment APIs]
  C --> D[Audit & reporting store]
  D --> E[Power BI]
```

**AS-IS pain:** email intake → manual triage → inconsistent approvals → late SLA visibility.  
**TO-BE design:** validated portal → rule-based routing → policy approvals → live SLA clocks → BI reporting.

---

## Reviewer path

For a technical BA walkthrough, start with the [requirements](03-requirements/README.md), trace to the [solution and interface design](05-solution-design/README.md), then review the [acceptance and release gates](06-testing/README.md).

For a reproducible analytics demonstration, follow the [analytics guide](08-analytics/README.md) or run `python 08-analytics/run_analysis.py` from the repository root (Python 3; no third-party packages).

## Repository map

| Folder | What you'll find |
|---|---|
| [01-business-case](01-business-case/) | Charter, scope, options appraisal, benefits model |
| [02-discovery](02-discovery/) | Stakeholder register, RACI, elicitation plan |
| [03-requirements](03-requirements/) | BRD/FRD extracts, MoSCoW backlog, NFRs |
| [04-process-modelling](04-process-modelling/) | AS-IS / TO-BE, exceptions, gap analysis |
| [05-solution-design](05-solution-design/) | Architecture, data model, API notes, design decisions |
| [06-testing](06-testing/) | Traceability matrix, UAT scenarios, exit criteria |
| [07-governance](07-governance/) | RAID, decision log, change control |
| [08-analytics](08-analytics/) | Synthetic ticket data, SQL insights, metric definitions |
| [09-delivery](09-delivery/) | 16-week roadmap, training, release checklist |

---

## Design decision highlight

Prefer **deterministic routing rules** for release 1. Keep AI classification as an optional, human-reviewed enhancement (`IT-FR08` — Could). This protects explainability and operational certainty during pilot.

**Recommended solution option:** configure an ITSM SaaS platform (e.g. ServiceNow / Jira Service Management as *candidates*, not selected vendors) rather than extending fragmented tools or building a custom platform.

---

## Simulation disclosure

All organisations, baselines, targets, timelines and solution designs are **illustrative**. No real customer data, employer information, implementation results, or stakeholder approvals are claimed. Approval fields remain *proposed / pending*.

---

## Author

**Ashutosh Ramesh Bhosale** · ICT Business Analyst / Data Engineering adjacent  
[LinkedIn](https://www.linkedin.com/in/ashutosh-bhosalee/) · [GitHub](https://github.com/Ashb8)

Sibling case study: [digital-banking-kyc-transformation](https://github.com/Ashb8/digital-banking-kyc-transformation)
