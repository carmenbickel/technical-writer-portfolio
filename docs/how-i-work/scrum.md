---
title: Scrum & docs
description: How documentation fits into Scrum ceremonies, and how I can support a small product team's Scrum process.
doc_type: concept
tags: [scrum, agile, process]
---

# Scrum & documentation

For years I worked as a Technical Product Owner, running backlogs, sprint planning and release
coordination. The role asks for help organising Scrum in a small product team. This is how I'd
make docs part of the sprint instead of an afterthought.

## Docs in every ceremony

| Ceremony | Docs activity |
|---|---|
| **Backlog refinement** | Mark each story `docs: none / update / new`. Add acceptance criteria for docs. |
| **Sprint planning** | Size the docs work into the story, not as a separate "docs sprint". |
| **Daily** | Flag blockers, for example "need 15 minutes with an engineer for the runbook". |
| **Sprint review** | Show the docs with the feature. Stakeholders review the user-facing text. |
| **Retrospective** | Look at docs pain points: support tickets, outdated pages, review delays. |

## Definition of done (docs part)

- [ ] User-facing change documented, or marked `docs: none` with a reason
- [ ] Release-notes entry written
- [ ] Docs pull request reviewed and merged with the code
- [ ] `mkdocs build --strict` passes

## Docs flow on the board

```mermaid
flowchart LR
    R[Refined<br/>docs impact known] --> IP[In progress<br/>code + docs on same branch]
    IP --> REV[Review<br/>engineer + writer]
    REV --> DONE[Done<br/>published by CI]
```

## For a small team

Small teams don't need heavy process. I'd start with three things: a refined backlog, a two-week cadence
with a 30-minute review, and a definition of done everyone agrees on. Then add only what the team misses.
