---
template: false
document_kind: "business-model-view"
title: "CorporateAction / Entitlement"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Entitlement"
view_id: "src-000387/06-entitlement"
component_names: ["CorporateActionCashEntitlement", "CorporateActionEntitlement", "CorporateActionEvent", "CorporateActionNotification", "CorporateActionOption", "CorporateActionOptionServicing", "CorporateActionSecuritiesEntitlement", "CorporateActionServicing", "ProceedsDefinition", "SecuritiesAccount", "SecuritiesBalance", "SecuritiesEntry", "SecuritiesQuantity"]
source_locations: [{"worksheet": "Entitlement", "cells": ["A39"], "pictures": [{"shape_id": 20513, "store_index": 9, "order": 1, "anchor": "A1:S38", "client_anchor": [2, 0, 0, 0, 0, 18, 976, 37, 77], "sha256": "90a415c868b9c46185fd8418884a5ee1115877cf55c3b77138f6178472f22ad9"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "90a415c868b9c46185fd8418884a5ee1115877cf55c3b77138f6178472f22ad9", "transcription_sha256": "4462eee58fccfb828436c537bcb6807c9a7fe3cb3603c8b3c5ca7befea88c971", "mermaid_sha256": "b76f7467bed3441cd0a8e47a11c4af304b4f4b3f1b5dce749be268ab3986a8e5", "nodes": 13, "edges": 18, "svg_sha256": "1cdc239623dc71b06f95f47c14185f9195b818eb176eb631f50ebfcde416ed60", "observation": "Checked both entitlement subtype arrows and all three balance connectors A14–A16. A12 retains the unknown SecuritiesEntry multiplicity. A7 requires the worksheet-specific role labels."}]
search_terms: "Corporate Action / Entitlement"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / Entitlement

**src-000387** · `CorporateAction.xls` · worksheet `Entitlement` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A39` — On the basis of the investor's holdings and of the corporate action option parameters, the account servicer will calculate its entitlement.

## Picture 1 — shape 20513 at A1:S38

Worksheet drawing order 1. PNG SHA-256 `90a415c868b9c46185fd8418884a5ee1115877cf55c3b77138f6178472f22ad9`.

Components shown in the picture include CorporateActionEvent, CorporateActionServicing, CorporateActionNotification, CorporateActionOptionServicing, CorporateActionOption, ProceedsDefinition, SecuritiesQuantity, SecuritiesEntry, SecuritiesAccount, SecuritiesBalance, CorporateActionEntitlement, CorporateActionSecuritiesEntitlement, CorporateActionCashEntitlement.

### Specializations

- **CorporateActionSecuritiesEntitlement** specializes **CorporateActionEntitlement**.
- **CorporateActionCashEntitlement** specializes **CorporateActionEntitlement**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionEvent` | `1` | `CorporateActionEvent` | `SecuritiesQuantity` | `*` | `SecuritiesQuantity` |
| A2 | `CorporateActionEvent` | `1` | `RelatedCorporateActionEvent` | `SecuritiesQuantity` | `1` | `SecuritiesQuantitySought` |
| A3 | `SecuritiesQuantity` | `-` | `FinancialInstrumentQuantity` | `SecuritiesEntry` | `0..1` | `Entry` |
| A4 | `CorporateActionEvent` | `*` | `Event` | `CorporateActionServicing` | `*` | `Services` |
| A5 | `CorporateActionNotification` | `*` | `CorporateActionEventNotification` | `CorporateActionServicing` | `0..1` | `RelatedServicing` |
| A6 | `CorporateActionServicing` | `0..1` | `RelatedServicing` | `CorporateActionOptionServicing` | `*` | `CorporateActionOptionServicing` |
| A7 | `CorporateActionOptionServicing` | `*` | `RelatedOption` | `CorporateActionOption` | `0..1` | `CorporateActionOptionServicing` |
| A8 | `CorporateActionOption` | `0..1` | `Option` | `ProceedsDefinition` | `*` | `ProceedsDefinition` |
| A9 | `CorporateActionServicing` | `*` | `CorporateActionServicing` | `SecuritiesAccount` | `*` | `SecuritiesAccount` |
| A10 | `SecuritiesAccount` | `*` | `SecuritiesAccount` | `SecuritiesEntry` | `*` | `SecuritiesEntry` |
| A11 | `SecuritiesAccount` | `0..1` | `SecuritiesAccount` | `SecuritiesBalance` | `*` | `SecuritiesBalance` |
| A12 | `SecuritiesEntry` | `?` | `SecuritiesEntry` | `SecuritiesBalance` | `0..1` | `SecuritiesBalance` |
| A13 | `CorporateActionServicing` | `0..1` | `RelatedServicing` | `CorporateActionEntitlement` | `*` | `CorporateActionEntitlement` |
| A14 | `CorporateActionEntitlement` | `0..1` | `UninstructedBalanceRelatedEntitlement` | `SecuritiesBalance` | `*` | `UninstructedBalance` |
| A15 | `CorporateActionEntitlement` | `0..1` | `EligibleBalanceRelatedEntitlement` | `SecuritiesBalance` | `*` | `EligibleBalance` |
| A16 | `CorporateActionEntitlement` | `0..1` | `InstructedBalanceRelatedEntitlement` | `SecuritiesBalance` | `*` | `InstructedBalance` |

### Picture observations and limitations

- Follow each balance connector separately. The eligible, instructed and uninstructed end labels are crowded. The SecuritiesEntry end towards SecuritiesBalance is partly obscured.
- The diagram places RelatedOption alongside CorporateActionOptionServicing and CorporateActionOptionServicing alongside CorporateActionOption. The Servicing worksheet places those labels the other way round.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionEvent"]
class C1["CorporateActionServicing"]
class C2["CorporateActionNotification"]
class C3["CorporateActionOptionServicing"]
class C4["CorporateActionOption"]
class C5["ProceedsDefinition"]
class C6["SecuritiesQuantity"]
class C7["SecuritiesEntry"]
class C8["SecuritiesAccount"]
class C9["SecuritiesBalance"]
class C10["CorporateActionEntitlement"]
class C11["CorporateActionSecuritiesEntitlement"]
class C12["CorporateActionCashEntitlement"]
C10 <|-- C11
C10 <|-- C12
C0 "1" -- "*" C6 : A1
C0 "1" -- "1" C6 : A2
C6 -- "0..1" C7 : A3
C0 "*" -- "*" C1 : A4
C2 "*" -- "0..1" C1 : A5
C1 "0..1" -- "*" C3 : A6
C3 "*" -- "0..1" C4 : A7
C4 "0..1" -- "*" C5 : A8
C1 "*" -- "*" C8 : A9
C8 "*" -- "*" C7 : A10
C8 "0..1" -- "*" C9 : A11
C7 "?" -- "0..1" C9 : A12
C1 "0..1" -- "*" C10 : A13
C10 "0..1" -- "*" C9 : A14
C10 "0..1" -- "*" C9 : A15
C10 "0..1" -- "*" C9 : A16
```

### Render comparison

Checked both entitlement subtype arrows and all three balance connectors A14–A16. A12 retains the unknown SecuritiesEntry multiplicity. A7 requires the worksheet-specific role labels.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CorporateActionCashEntitlement | Corporate Action Cash Entitlement | [bc-50a3d09a048aa401d047](../../../business-components/bc-50a3d09a048aa401d047.md) |
| CorporateActionEntitlement | Corporate Action Entitlement | [bc-0bc0234d0219c7cbd309](../../../business-components/bc-0bc0234d0219c7cbd309.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionNotification | Corporate Action Notification | [bc-e39982da70a921e020e6](../../../business-components/bc-e39982da70a921e020e6.md) |
| CorporateActionOption | Corporate Action Option | [bc-7e0e3887362514d352fa](../../../business-components/bc-7e0e3887362514d352fa.md), [bc-8e1bf225c7608bf4fb65](../../../business-components/bc-8e1bf225c7608bf4fb65.md) |
| CorporateActionOptionServicing | Corporate Action Option Servicing | [bc-45f1736fa5c99996833e](../../../business-components/bc-45f1736fa5c99996833e.md) |
| CorporateActionSecuritiesEntitlement | Corporate Action Securities Entitlement | [bc-5cff81ce6e7bbfabfbf5](../../../business-components/bc-5cff81ce6e7bbfabfbf5.md) |
| CorporateActionServicing | Corporate Action Servicing | [bc-92131eba5c74bd43c091](../../../business-components/bc-92131eba5c74bd43c091.md) |
| ProceedsDefinition | Proceeds Definition | [bc-0d37063b05a28beafae9](../../../business-components/bc-0d37063b05a28beafae9.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SecuritiesBalance | Securities Balance | [bc-be8dc03e8889f0ff1fc6](../../../business-components/bc-be8dc03e8889f0ff1fc6.md) |
| SecuritiesEntry | Securities Entry | [bc-beb7a2225ae8ab2fb3e7](../../../business-components/bc-beb7a2225ae8ab2fb3e7.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
