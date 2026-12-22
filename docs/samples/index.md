---
title: Writing samples
description: Overview of the documentation samples written for this application.
tags: [samples]
---

# Writing samples

All samples document **LineWatch**, a fictional shop-floor monitoring system, so they match the client's
manufacturing context. The product is made up. The writing approach is how I work.

| Sample | Document type | Reader | What it shows |
|---|---|---|---|
| [User guide](user-guide.md) | Task-based how-to | Line operator | Plain language, task focus, warnings |
| [Runbook](runbook.md) | Incident procedure | On-call engineer | Decision trees, copy-ready commands, escalation |
| [API reference](api-reference.md) | OpenAPI 3.1 spec | Integration developer | Interactive Swagger UI, examples, error model |
| [Release notes](release-notes.md) | Release notes | Users and admins | Impact first, breaking changes clearly flagged |

```mermaid
flowchart LR
    PLC["Machine PLCs"] -->|OPC UA| GW["LineWatch Gateway"]
    GW --> API["LineWatch API"]
    API --> UI["Operator dashboard"]
    API --> ALERT["Alerting"]
    ALERT --> ONCALL["On-call engineer"]
```
