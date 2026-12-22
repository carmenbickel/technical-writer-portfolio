---
title: AI in my workflow
description: How I would use AI tools to research, draft, review and maintain documentation, and where I would not.
doc_type: concept
tags: [ai, prompt-engineering, workflow]
---

# AI in my workflow

Since 2021 I have built LLM-powered pipelines for document processing and content generation, plus
AI-assisted tools for documentation and epic planning. My rule: **AI speeds up the work, but a person
owns every sentence that gets published.**

## Where AI helps, and where it doesn't

```mermaid
flowchart LR
    subgraph AI["AI assists"]
        A1["Summarise source material<br/>(tickets, PRs, specs)"]
        A2["Draft first versions<br/>from templates"]
        A3["Check style and terms"]
        A4["Find docs that are stale<br/>after code changes"]
    end
    subgraph ME["I own"]
        B1["Interview engineers"]
        B2["Check technical accuracy"]
        B3["Information architecture"]
        B4["Safety-critical content"]
    end
    A1 --> B1 --> A2 --> B2 --> A3 --> B3
```

## The process I'd bring to your team

1. **Gather.** Engineer interviews, tickets, code and the API spec. AI summarises long threads so I come with better questions.
2. **Draft.** A [template](../standards/templates.md) plus a reusable prompt that includes the style guide and terminology produces a first draft.
3. **Verify.** Every claim is checked against the system or with an engineer. Commands get run. Safety warnings need sign-off from the responsible expert.
4. **Review.** AI checks style and terminology before the human pull request review.
5. **Maintain.** When code changes, AI flags pages that are probably outdated.

## Reusable prompt architecture

I have designed reusable prompt architectures. For documentation, I'd version prompts in Git like code. An example:

```yaml title="prompts/draft-howto.yaml"
role: Technical writer for {product}, audience {audience}
inputs: [source_notes, template, style_guide, glossary]
rules:
  - Follow the how-to template exactly
  - Use glossary terms only; flag unknown terms as TODO
  - Never invent commands, values or UI labels; mark gaps as TODO
output: Markdown with front matter
```

## Evaluate

You can't improve output quality without measuring it. I have designed evaluation
frameworks for LLM output. For documentation prompts, I'd set up a small test set (inputs plus expected
properties), for example "no invented UI labels", "uses the glossary terms",
"steps start with a verb", and run it again whenever the prompt or the model changes.
