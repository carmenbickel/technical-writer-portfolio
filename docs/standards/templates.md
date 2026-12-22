---
title: Page templates
description: Copy-ready Markdown templates for how-to, runbook and concept pages.
doc_type: standard
tags: [templates, standards]
---

# Page templates

Copy a template, fill in the placeholders and open a pull request. Each template matches one
document type in the [style guide](style-guide.md).

=== "How-to"

    ```markdown
    ---
    title: <Verb> <object>            # e.g. Acknowledge a machine alarm
    description: <One sentence: who does what, and why>
    doc_type: how-to
    audience: <line-operator | engineer | admin | developer>
    product: <product>
    version: "<x.y>"
    tags: []
    ---

    # <Verb> <object>

    <One or two sentences: when and why you do this.>

    **You need:** <permissions, tools> · **Time:** <estimate>

    ## Steps

    1. <Action>.
       <What you see next.>
    2. ...

    ## Troubleshooting
    ??? question "<Symptom>"
        <Cause and fix.>

    ## Related
    - <links>
    ```

=== "Runbook"

    ```markdown
    ---
    title: "Runbook: <symptom>"
    description: <Diagnose and fix …>
    doc_type: runbook
    audience: on-call-engineer
    alert: <ALERT-ID>
    severity: <P1-P4>
    tags: [runbook]
    ---

    # Runbook: <symptom>

    | Alert | Severity | Owner | Target time to resolve |
    |---|---|---|---|

    ## Impact
    ## Diagnose      <!-- Mermaid decision tree -->
    ## Fix           <!-- numbered steps, commands ready to copy, expected result -->
    ## Verify        <!-- checklist -->
    ## After the incident
    ```

=== "Concept"

    ```markdown
    ---
    title: <Noun phrase>              # e.g. How alarms flow through LineWatch
    description: <What the reader will understand>
    doc_type: concept
    audience: <...>
    tags: []
    ---

    # <Noun phrase>

    <Summary paragraph: the answer in 3 sentences.>

    ## How it works   <!-- diagram first, then text -->
    ## Key terms      <!-- definition list -->
    ## What this means for you
    ## Related
    ```
