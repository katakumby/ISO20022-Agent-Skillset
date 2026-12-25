---
template: false
document_kind: "business-model-view"
title: "CorporateAction / ProceedsDefinition"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "ProceedsDefinition"
view_id: "src-000387/05-proceeds-definition"
component_names: ["CashProceedsDefinition", "CorporateActionOption", "Dividend", "Interest", "ProceedsDefinition", "SecuritiesProceedsDefinition"]
source_locations: [{"worksheet": "ProceedsDefinition", "cells": ["A25"], "pictures": [{"shape_id": 19489, "store_index": 8, "order": 1, "anchor": "A1:C24", "client_anchor": [2, 0, 0, 0, 0, 2, 560, 23, 0], "sha256": "992c6f218e879928dd51ccbb3dd30af1e073abe3e12c592740bde83b3720695b"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "992c6f218e879928dd51ccbb3dd30af1e073abe3e12c592740bde83b3720695b", "transcription_sha256": "aae64f2604ed9c2177fd34026e9928babea35978629463c0025361029ee009ce", "mermaid_sha256": "0be3aad73be22cd39ba098595397e5bfbd02d86bfb4bbc1aa0d000796daf2c5c", "nodes": 6, "edges": 5, "svg_sha256": "cdf26d97848f49cf09a9c7ad0fd7ad149a5732ea3c8ef4d804879a831e0faf77", "observation": "Verified both arrows into ProceedsDefinition. A2 and A3 link Dividend and Interest to CashProceedsDefinition only, with a star at each end."}]
search_terms: "Corporate Action / Proceeds Definition"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / ProceedsDefinition

**src-000387** · `CorporateAction.xls` · worksheet `ProceedsDefinition` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A25` — At the issuer level, the information is still generic and not linked to an actual balance owned by a shareholder.

## Picture 1 — shape 19489 at A1:C24

Worksheet drawing order 1. PNG SHA-256 `992c6f218e879928dd51ccbb3dd30af1e073abe3e12c592740bde83b3720695b`.

Components shown in the picture include CorporateActionOption, ProceedsDefinition, CashProceedsDefinition, SecuritiesProceedsDefinition, Dividend, Interest.

### Specializations

- **CashProceedsDefinition** specializes **ProceedsDefinition**.
- **SecuritiesProceedsDefinition** specializes **ProceedsDefinition**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionOption` | `0..1` | `Option` | `ProceedsDefinition` | `*` | `ProceedsDefinition` |
| A2 | `CashProceedsDefinition` | `*` | `CashProceeds` | `Dividend` | `*` | `Dividend` |
| A3 | `CashProceedsDefinition` | `*` | `-` | `Interest` | `*` | `Interest` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionOption"]
class C1["ProceedsDefinition"]
class C2["CashProceedsDefinition"]
class C3["SecuritiesProceedsDefinition"]
class C4["Dividend"]
class C5["Interest"]
C1 <|-- C2
C1 <|-- C3
C0 "0..1" -- "*" C1 : A1
C2 "*" -- "*" C4 : A2
C2 "*" -- "*" C5 : A3
```

### Render comparison

Verified both arrows into ProceedsDefinition. A2 and A3 link Dividend and Interest to CashProceedsDefinition only, with a star at each end.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashProceedsDefinition | Cash Proceeds Definition | [bc-0a6e8be19fae37c91a2a](../../../business-components/bc-0a6e8be19fae37c91a2a.md), [bc-bef07f7098f6336a9a88](../../../business-components/bc-bef07f7098f6336a9a88.md) |
| CorporateActionOption | Corporate Action Option | [bc-7e0e3887362514d352fa](../../../business-components/bc-7e0e3887362514d352fa.md), [bc-8e1bf225c7608bf4fb65](../../../business-components/bc-8e1bf225c7608bf4fb65.md) |
| Dividend | Dividend | [bc-8b9f113a5fc8f5f4111d](../../../business-components/bc-8b9f113a5fc8f5f4111d.md) |
| Interest | Interest | [bc-5a1033f0a369596d5a63](../../../business-components/bc-5a1033f0a369596d5a63.md) |
| ProceedsDefinition | Proceeds Definition | [bc-0d37063b05a28beafae9](../../../business-components/bc-0d37063b05a28beafae9.md) |
| SecuritiesProceedsDefinition | Securities Proceeds Definition | [bc-1f9faee2c115bc82feb8](../../../business-components/bc-1f9faee2c115bc82feb8.md) |
