---
title: Docs-as-code
description: How this site is built — Markdown, Material for MkDocs, Git, pull requests and GitHub Actions.
doc_type: concept
tags: [docs-as-code, git, ci-cd, mkdocs]
---

# Docs-as-code: how this site is built

This site is a small working version of the workflow I would set up for your team. Pages change
through pull requests, pass automatic checks and are published by CI.

## Pipeline

```mermaid
flowchart LR
    W["Write in Markdown<br/>(branch)"] --> PR["Pull request"]
    PR --> V["Terminology lint<br/>(Vale)"]
    V --> B["Strict build<br/>(fails on broken internal links)"]
    B --> M["Merge to main"]
    M --> D["GitHub Actions<br/>build + deploy"]
    D --> P["GitHub Pages"]
    D --> L["chunks.jsonl<br/>for AI retrieval"]
```

## Repository layout

```text
technical-writer-portfolio/
├── mkdocs.yml               # site config, navigation, Markdown extensions
├── pyproject.toml           # pinned Python dependencies (uv)
├── docs/
│   ├── index.md
│   ├── samples/             # user guide, runbook, OpenAPI, release notes
│   ├── standards/           # style guide, templates
│   ├── how-i-work/
│   └── llms.txt             # AI-readable index of the site
├── scripts/
│   └── build_chunks.py      # splits pages into retrieval chunks
├── .vale.ini                # prose linting config
├── styles/Site/Terms.yml    # terms the linter rejects
└── .github/workflows/
    └── publish.yml          # build, check, deploy
```

## The CI workflow

```yaml title=".github/workflows/publish.yml"
--8<-- ".github/workflows/publish.yml"
```

## Review rules I'd propose for a team

1. **Docs change in the same pull request as the code.** "Docs updated" is part of the definition of done.
2. **Two kinds of review:** an engineer checks accuracy; the writer checks clarity and style.
3. **`mkdocs build --strict` must pass.** Broken links and missing pages fail the build.
4. **Small pull requests.** One page or one topic per PR, so reviews take minutes, not days.

!!! note "Planning ahead: Material for MkDocs end of life"
    Material for MkDocs reaches end of life on **5 May 2027**, during this engagement. Its maintained
    successor, **Zensical**, comes from the same team and reads existing `mkdocs.yml` files. I'd check
    compatibility early and plan the migration as a backlog item, so the docs platform doesn't block the team.
