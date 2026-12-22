---
title: Style guide
description: A compact documentation style guide for a software and manufacturing team.
doc_type: standard
tags: [style-guide, standards]
---

# Documentation style guide

A short, enforceable style guide. Clear-cut terminology rules are checked in CI by
[Vale](https://vale.sh). Rules that need judgement belong in pull request review.

## Voice and tone

| Do | Don't |
|---|---|
| Write in the second person: "Select **Save**." | "The user should select Save." |
| Use active voice: "The gateway sends data every 5 s." | "Data is sent by the gateway…" |
| Put the result before the details | Bury the answer in paragraph three |
| Use plain English (B2 level); many readers are not native speakers | Idioms, jokes, culture-specific references |

## Structure

- **One page, one purpose.** A page is a *how-to*, *concept*, *reference* or *runbook* (based on [Diátaxis](https://diataxis.fr)). Don't mix types.
- **Headings are questions or tasks** ("Restart the gateway"), not labels ("Gateway").
- **Steps:** numbered, one action each, start with a verb, say what the reader should see next.
- **Warnings come before the step they apply to**, never after it.

## Terminology

| Use | Avoid | Note |
|---|---|---|
| alarm | alert, error, fault message | *Alert* is reserved for monitoring alerts to engineers |
| acknowledge | ack, confirm | Spell it out in the UI and in docs |
| line | production line, cell | Unless the plant uses *cell* officially |
| select | click, tap, press | Works for mouse, touch and keyboard |

CI rejects the unambiguous ones (*ack*, *click*, *tap*, *production line*) through a Vale rule.
The others depend on context, so a reviewer checks them.

## Formatting

- **Bold** for UI labels, `code` for anything a user types or reads from a screen or log.
- Admonitions: `danger` for safety and data loss, `warning` for breaking or irreversible changes, `tip` for optional shortcuts. No more than two per page.
- Every page has front matter: `title`, `description`, `doc_type`, `audience`, `tags`.
  This drives navigation, search and [AI retrieval](../how-i-work/ai-ready-docs.md).

## Diagrams

Diagrams are **Mermaid in Markdown**, not images, so they are versioned, reviewable and readable by AI tools.
