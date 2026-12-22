---
title: Release notes 2.4
description: What's new in LineWatch 2.4 — alarm notes, faster dashboard, API changes.
audience: [line-operator, admin, integration-developer]
doc_type: release-notes
product: LineWatch
version: "2.4"
tags: [release-notes]
---

# LineWatch 2.4 — 11 January 2027

## Highlights

- **Add notes to alarms.** Operators can leave a short note when they acknowledge an alarm, so the next shift knows what was done.
- **Dashboard loads in under 1 second** on lines with up to 200 machines (previously about 4 seconds).

## Changes by audience

=== "Operators"

    - New **Note** field when you acknowledge an alarm. See [Acknowledge a machine alarm](user-guide.md).
    - Resolved alarms now stay visible for 8 hours (previously 1 hour).

=== "Admins"

    - New permission `alarms.resolve`. Operators **without** it can acknowledge but not resolve alarms.
      Existing operators keep both permissions after the upgrade.

=== "Developers"

    - `POST /alarms/{alarmId}/acknowledge` accepts an optional `note` field (max. 500 characters).
    - `GET /lines/{lineId}/machines` supports the `state` filter.

## :warning: Breaking changes

!!! warning "Action needed before 1 March 2027"
    The `v1` API will be switched off on **1 March 2027**. Move your integrations to `v2`.
    See the [API reference](api-reference.md).

## Fixed

- Alarm tiles sometimes stayed red after an alarm was resolved on another screen.
- CSV export used the wrong time zone for timestamps.

## Known issues

- On tablets in portrait mode, the alarm panel covers the line selector. Workaround: rotate to landscape.
