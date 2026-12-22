---
title: First 30 days
description: A proposed plan for the first 30 days of the engagement.
doc_type: plan
tags: [onboarding, plan]
---

# My first 30 days

A proposal. I'll adjust it after the first conversations with the team.

```mermaid
gantt
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b
    section Listen
    Meet engineers and leads, docs inventory  :a1, 2027-01-11, 7d
    Top user questions and support tickets     :a2, 2027-01-11, 7d
    section Structure
    Information architecture proposal          :b1, after a1, 5d
    Style guide and templates v1               :b2, after a1, 5d
    section Build
    MkDocs repo, CI pipeline, review workflow  :c1, after b1, 5d
    First high-impact pages                    :c2, after b1, 8d
    section AI-ready
    Metadata schema, llms.txt, retrieval test  :d1, after c1, 5d
```

| Week | Outcome you can see |
|---|---|
| **1 — Listen** | A docs inventory: what exists, where, how current. A list of the top 20 questions users and engineers ask. |
| **2 — Structure** | An information-architecture proposal and style guide v1, agreed with the team. |
| **3 — Build** | MkDocs site live via CI. The docs workflow added to the definition of done. |
| **4 — Deliver** | The highest-impact pages published (runbooks first). Metadata in place for AI search. A first retrieval test. |
