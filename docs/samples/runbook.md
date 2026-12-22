---
title: "Runbook: LineWatch gateway offline"
description: Diagnose and fix a LineWatch gateway that stopped sending machine data.
audience: on-call-engineer
doc_type: runbook
product: LineWatch
alert: LW-GW-001
severity: P2
tags: [runbook, incident, gateway]
---

# Runbook: LineWatch gateway offline

| | |
|---|---|
| **Alert** | `LW-GW-001 GatewayHeartbeatMissing` |
| **Severity** | P2: one line has no live data; production continues |
| **Owner** | Platform team · escalate to `#linewatch-oncall` |
| **Time to resolve (target)** | 30 minutes |

## Impact

The operator dashboard for the affected line shows stale data (grey tiles). Alarms from that line are
**not** delivered. Operators must fall back to the machine panels.

!!! danger "First, tell the shift lead"
    Machine alarms are not reaching the dashboard. Call the shift lead before you start troubleshooting.

## Diagnose

```mermaid
flowchart TD
    A[Alert LW-GW-001] --> B{Gateway host reachable?}
    B -- No --> C[Network / power issue<br/>→ Step 1]
    B -- Yes --> D{gateway service running?}
    D -- No --> E[Restart service<br/>→ Step 2]
    D -- Yes --> F{OPC UA connection OK?}
    F -- No --> G[Check PLC certificate<br/>→ Step 3]
    F -- Yes --> H[Escalate to platform team]
```

## Fix

### Step 1 — Check the host is reachable

```bash
ping -c 3 lw-gw-line04.plant.local
```

If there is no reply, check the switch port and the power to the gateway cabinet. If the hardware looks fine, escalate to site IT.

### Step 2 — Restart the gateway service

```bash
ssh ops@lw-gw-line04.plant.local
sudo systemctl status linewatch-gateway
sudo systemctl restart linewatch-gateway
```

**Expected result:** `active (running)`, and the dashboard tiles return to colour within 60 seconds.

### Step 3 — Check the OPC UA connection

```bash
sudo journalctl -u linewatch-gateway --since "15 min ago" | grep -i opcua
```

| Log message | Cause | Action |
|---|---|---|
| `BadCertificateTimeInvalid` | PLC certificate expired | Renew the certificate, then restart the gateway (Step 2) |
| `BadTimeout` | PLC busy or unreachable | Check the PLC network; retry |
| `BadIdentityTokenRejected` | Credentials changed | Update the secret in the vault |

## Verify

- [ ] Dashboard tiles for the line are live (not grey)
- [ ] A test alarm reaches the dashboard
- [ ] The alert has cleared in monitoring

## After the incident

Add a note to the incident ticket: the cause, the step that fixed it, and the downtime.
If this runbook was wrong or unclear, **open a pull request** to fix it.

---
<small>**Why it's written this way:** impact and escalation come first; a decision tree points to the right
step; commands are ready to copy; each step ends with its expected result. The front matter links the
page to its alert ID, so an AI assistant can answer "what do I do about LW-GW-001?" with this page.</small>
