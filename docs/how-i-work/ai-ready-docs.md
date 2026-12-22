---
title: AI-ready documentation
description: How to structure documentation for AI-assisted search, Q&A and RAG retrieval.
doc_type: concept
tags: [ai, rag, information-architecture, semantic-search]
---

# AI-ready documentation

An AI assistant answering questions from your docs is only as good as the chunks it retrieves.
I have built semantic-search prototypes with embeddings and structured metadata. These are the rules
I'd apply so documentation works for both people and retrieval.

## How retrieval sees your docs

```mermaid
flowchart LR
    MD["Markdown pages<br/>+ front matter"] --> CH["Chunk by heading"]
    CH --> EMB["Embed chunks"]
    EMB --> VDB[("Vector index<br/>+ metadata")]
    Q["Question:<br/>'What do I do about LW-GW-001?'"] --> RET["Retrieve top chunks<br/>filter: doc_type=runbook"]
    VDB --> RET
    RET --> LLM["LLM answers<br/>with source links"]
```

## Writing rules for retrieval

| Rule | Why it helps AI | Why it helps people |
|---|---|---|
| **Each section stands on its own**: name the subject, avoid "as mentioned above" | A chunk is retrieved without its neighbours | Readers land from search mid-page |
| **Descriptive headings** ("Restart the gateway service") | The heading is the chunk's strongest signal | Easy to scan |
| **Front matter metadata** (`doc_type`, `audience`, `product`, `version`, `alert`) | Lets the retriever filter, for example to runbooks only | Powers navigation and search facets |
| **One term per concept** (see [terminology](../standards/style-guide.md#terminology)) | Embeddings don't confuse *alarm* with *alert* | No ambiguity |
| **Tables for facts, prose for reasoning** | Tables chunk cleanly; facts stay together | Faster lookup |
| **IDs in text** (alarm codes, alert IDs, error messages) | Exact match for people pasting an error | Searchable |
| **Diagrams as Mermaid text** | Models can read them; images are invisible | Versioned with the docs |

## What this site does

- **[`llms.txt`](../llms.txt)**: a plain-text index of the site for LLM tools ([llmstxt.org](https://llmstxt.org) convention).
- **Front matter on every page**, with at least a title, a description and tags.
- **Chunking script** (below), run in CI, outputs [`chunks.jsonl`](https://carmenbickel.github.io/technical-writer-portfolio/chunks.jsonl), ready to embed.

### Chunking script

```python title="scripts/build_chunks.py"
--8<-- "scripts/build_chunks.py"
```

## Measuring quality

The [evaluation frameworks](ai-workflow.md#evaluate) I designed for LLM output apply here too: keep a set of
real user questions with expected source pages, and check after each docs change that retrieval still finds
the right page. When retrieval fails, the fix is usually in the writing, not the model.
