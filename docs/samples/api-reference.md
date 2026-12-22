---
title: API reference
description: Interactive OpenAPI 3.1 reference for the fictional LineWatch API.
audience: integration-developer
doc_type: reference
product: LineWatch
tags: [api, openapi, reference]
---

# LineWatch API reference

The reference below is rendered from [`openapi.yaml`](openapi.yaml), which is the single source of truth.
It lives in the same repository as the docs, so API changes and doc changes go through the same pull request.

!!! info "Quick start"
    ```bash
    curl -H "Authorization: Bearer $LW_TOKEN" \
      https://api.linewatch.example.com/v2/lines/line-04/machines?state=alarm
    ```

<swagger-ui src="openapi.yaml"/>

---
<small>**What I focused on:** each operation has a summary, a description that covers behaviour
(for example idempotency and what "acknowledge" does *not* do), realistic examples, and one shared
error model. This draws on my work with Swagger and on integrating partners with billing and payment APIs.</small>
