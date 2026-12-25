---
template: false
document_kind: "business-model-view"
title: "CorporateAction / Deadlines"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Deadlines"
view_id: "src-000387/04-deadlines"
component_names: ["CorporateActionDeadline", "CorporateActionEvent", "Deadline", "MeetingDeadline", "SecuritiesBlockingDeadline", "SecuritiesRegistrationDeadline"]
source_locations: [{"worksheet": "Deadlines", "cells": ["A16"], "pictures": [{"shape_id": 18465, "store_index": 7, "order": 1, "anchor": "A1:R15", "client_anchor": [2, 0, 0, 0, 0, 17, 592, 14, 102], "sha256": "293fb8c9895f0fb2cc80bd96404a269bc252d3e11d5271cb0bffa5125ef5ce80"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "293fb8c9895f0fb2cc80bd96404a269bc252d3e11d5271cb0bffa5125ef5ce80", "transcription_sha256": "b629d8e22a33cd725dc8c5aed8fbc37dafb8914f1ab36a01900081857541ad61", "mermaid_sha256": "a000b19b4e4ad662aa3148d0e6c7478cc6fc8db2ee59b27041f2d183baa43163", "nodes": 6, "edges": 5, "svg_sha256": "12170d1523d62d1ada81107f2b0cd6c5efbdc6ac7a2b2dba627cfd52d648316e", "observation": "Checked all four subtype arrows into Deadline and the separate A1 association to CorporateActionEvent with 0..1 at each end."}]
search_terms: "Corporate Action / Deadlines"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / Deadlines

**src-000387** · `CorporateAction.xls` · worksheet `Deadlines` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A16` — Corporate Action Deadlines have been grouped as subtype of the generic component Deadline.

## Picture 1 — shape 18465 at A1:R15

Worksheet drawing order 1. PNG SHA-256 `293fb8c9895f0fb2cc80bd96404a269bc252d3e11d5271cb0bffa5125ef5ce80`.

Components shown in the picture include Deadline, CorporateActionEvent, SecuritiesBlockingDeadline, MeetingDeadline, SecuritiesRegistrationDeadline, CorporateActionDeadline.

### Specializations

- **SecuritiesBlockingDeadline** specializes **Deadline**.
- **MeetingDeadline** specializes **Deadline**.
- **SecuritiesRegistrationDeadline** specializes **Deadline**.
- **CorporateActionDeadline** specializes **Deadline**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Deadline` | `0..1` | `Deadline` | `CorporateActionEvent` | `0..1` | `RelatedCorporateActionEvent` |

### Picture observations and limitations

- The source adds a trailing period after the role label RelatedCorporateActionEvent.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Deadline"]
class C1["CorporateActionEvent"]
class C2["SecuritiesBlockingDeadline"]
class C3["MeetingDeadline"]
class C4["SecuritiesRegistrationDeadline"]
class C5["CorporateActionDeadline"]
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
C0 <|-- C5
C0 "0..1" -- "0..1" C1 : A1
```

### Render comparison

Checked all four subtype arrows into Deadline and the separate A1 association to CorporateActionEvent with 0..1 at each end.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CorporateActionDeadline | Corporate Action Deadline | [bc-717f0e3370bf61bf8ea9](../../../business-components/bc-717f0e3370bf61bf8ea9.md), [bc-956de2577755479262ee](../../../business-components/bc-956de2577755479262ee.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| Deadline | Deadline | [bc-b392ef37783bee6a19e9](../../../business-components/bc-b392ef37783bee6a19e9.md) |
| MeetingDeadline | Meeting Deadline | [bc-f8be5e12e7ff7abbb8dd](../../../business-components/bc-f8be5e12e7ff7abbb8dd.md) |
| SecuritiesBlockingDeadline | Securities Blocking Deadline | [bc-7983a3da03e3fa6b9d4d](../../../business-components/bc-7983a3da03e3fa6b9d4d.md), [bc-7cd815c63085492b621e](../../../business-components/bc-7cd815c63085492b621e.md) |
| SecuritiesRegistrationDeadline | Securities Registration Deadline | [bc-c2a9c097e236ecc5967c](../../../business-components/bc-c2a9c097e236ecc5967c.md) |
