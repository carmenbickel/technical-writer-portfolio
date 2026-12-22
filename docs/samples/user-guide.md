---
title: Acknowledge a machine alarm
description: How line operators acknowledge and resolve a machine alarm in the LineWatch dashboard.
audience: line-operator
doc_type: how-to
product: LineWatch
version: "2.4"
tags: [how-to, alarms, operator]
---

# Acknowledge a machine alarm

When a machine on your line reports a fault, LineWatch shows an alarm. Acknowledge it so your team
knows someone is handling it.

**You need:** a LineWatch operator account for your line. · **Time:** about 1 minute.

!!! warning "Safety first"
    Acknowledging an alarm in LineWatch does **not** make the machine safe.
    Always follow your site's lockout/tagout procedure before you touch the machine.

## Steps

1. Open the **Line overview** dashboard.
   Machines with an active alarm have a **red** tile.
2. Select the red tile.
   The **Alarm details** panel opens and shows the alarm code, start time and severity.
3. Select **Acknowledge**.
   The tile turns **amber** and your name appears under *Acknowledged by*.
4. Fix the cause, or ask maintenance to fix it.
5. When the machine is running again, select **Resolve** and choose a reason from the list.
   The tile turns **green**.

??? question "The Acknowledge button is greyed out"
    Another operator has already acknowledged the alarm. Their name appears under *Acknowledged by*.
    Talk to them before you take over.

??? question "The alarm comes back after I resolve it"
    The fault is still there. Do not resolve it again. Raise a maintenance ticket and mention the alarm code.

## Alarm severity

| Colour | Severity | What to do |
|---|---|---|
| :red_circle: Red | Critical: machine stopped | Acknowledge within **2 minutes** |
| :orange_circle: Amber | Acknowledged | Work on the fix |
| :yellow_circle: Yellow | Warning: machine running | Check at the next break |
| :green_circle: Green | Normal | Nothing to do |

## Related

- [Runbook: gateway offline](runbook.md) (for engineers)
- [Release notes 2.4](release-notes.md)

---
<small>**Why it's written this way:** one task per page, steps start with a verb, each step says what you
should see next, the safety warning comes before the steps, and the FAQs are collapsed so the main path stays short.
Front matter (`audience`, `doc_type`, `product`, `version`) feeds search filters and AI retrieval.</small>
