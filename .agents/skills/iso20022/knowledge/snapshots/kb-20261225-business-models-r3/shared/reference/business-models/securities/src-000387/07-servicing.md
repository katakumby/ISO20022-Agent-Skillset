---
template: false
document_kind: "business-model-view"
title: "CorporateAction / Servicing"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Servicing"
view_id: "src-000387/07-servicing"
component_names: ["CashProceedsDefinition", "ChoiceCorporateAction", "CorporateActionCashEntitlement", "CorporateActionDistribution", "CorporateActionElection", "CorporateActionEntitlement", "CorporateActionEvent", "CorporateActionNotification", "CorporateActionOption", "CorporateActionOptionServicing", "CorporateActionProceedsDeliveryInstruction", "CorporateActionServicing", "MandatoryCorporateAction", "PaymentObligation", "ProceedsDefinition", "SecuritiesAccount", "SecuritiesDeliveryObligation", "SecuritiesModification", "SecuritiesProceedsDefinition", "VoluntaryCorporateAction"]
source_locations: [{"worksheet": "Servicing", "cells": ["A39", "B39", "B40", "B41", "B42"], "pictures": [{"shape_id": 21569, "store_index": 10, "order": 1, "anchor": "A1:Z39", "client_anchor": [2, 0, 0, 0, 0, 25, 880, 38, 0], "sha256": "87a0f6181827bb4efecee97ea2254a855a731933660ff4c400e9403a50bedfa9"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "87a0f6181827bb4efecee97ea2254a855a731933660ff4c400e9403a50bedfa9", "transcription_sha256": "08c23c308903d36c12c98406bd3404a2bb3c3eb41c041ff4403e33f2d46e266e", "mermaid_sha256": "adb4a006381d8176fa2b717b07ec28661addcaec2a60ed6c9162b65e90959061", "nodes": 20, "edges": 21, "svg_sha256": "2a3199137a76d32f167ab9bb6a7c1b1e99c21e8caafb8cf4f6d854f37b712600", "observation": "Compared event and proceeds branches, A4 option servicing and A13–A15 delivery links. The source truncates its second entitlement subtype. Only the cash subtype is drawn here, and the note preserves the unresolved branch."}]
search_terms: "Corporate Action / Servicing"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / Servicing

**src-000387** · `CorporateAction.xls` · worksheet `Servicing` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A39` — Servicing may consist in
- `B39` — Notifying the next party in the chain of the Corporate event
- `B40` — Calculating the entitlement of the account owner.
- `B41` — Validating and transmitting the election done by the shareholder
- `B42` — Validating and transmitting the distribution of proceeds

## Picture 1 — shape 21569 at A1:Z39

Worksheet drawing order 1. PNG SHA-256 `87a0f6181827bb4efecee97ea2254a855a731933660ff4c400e9403a50bedfa9`.

Components shown in the picture include SecuritiesModification, CorporateActionEvent, CorporateActionServicing, SecuritiesAccount, MandatoryCorporateAction, VoluntaryCorporateAction, ChoiceCorporateAction, CorporateActionOptionServicing, CorporateActionOption, ProceedsDefinition, CashProceedsDefinition, SecuritiesProceedsDefinition, CorporateActionNotification, CorporateActionElection, CorporateActionEntitlement, CorporateActionCashEntitlement, CorporateActionDistribution, CorporateActionProceedsDeliveryInstruction, PaymentObligation, SecuritiesDeliveryObligation.

### Specializations

- **MandatoryCorporateAction** specializes **CorporateActionEvent**.
- **VoluntaryCorporateAction** specializes **CorporateActionEvent**.
- **ChoiceCorporateAction** specializes **MandatoryCorporateAction**.
- **CashProceedsDefinition** specializes **ProceedsDefinition**.
- **SecuritiesProceedsDefinition** specializes **ProceedsDefinition**.
- **CorporateActionCashEntitlement** specializes **CorporateActionEntitlement**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `SecuritiesModification` | `*` | `SecuritiesModification` | `CorporateActionEvent` | `1` | `RelatedCorporateEvent` |
| A2 | `CorporateActionEvent` | `*` | `Event` | `CorporateActionServicing` | `*` | `Services` |
| A3 | `CorporateActionServicing` | `*` | `CorporateActionServicing` | `SecuritiesAccount` | `*` | `SecuritiesAccount` |
| A4 | `CorporateActionServicing` | `0..1` | `-` | `CorporateActionOptionServicing` | `*` | `CorporateActionOptionServicing` |
| A5 | `CorporateActionServicing` | `0..1` | `-` | `CorporateActionNotification` | `*` | `CorporateActionEventNotification` |
| A6 | `CorporateActionServicing` | `0..1` | `-` | `CorporateActionEntitlement` | `*` | `CorporateActionEntitlement` |
| A7 | `CorporateActionServicing` | `0..1` | `-` | `CorporateActionElection` | `-` | `CorporateActionElection` |
| A8 | `CorporateActionServicing` | `0..1` | `-` | `CorporateActionDistribution` | `*` | `CorporateActionDistribution` |
| A9 | `ChoiceCorporateAction` | `0..1` | `RelatedChoiceCorporateAction` | `CorporateActionOption` | `-` | `CorporateActionOptionDefinition` |
| A10 | `CorporateActionOptionServicing` | `*` | `CorporateActionOptionServicing` | `CorporateActionOption` | `0..1` | `RelatedOption` |
| A11 | `CorporateActionOption` | `0..1` | `Option` | `ProceedsDefinition` | `*` | `ProceedsDefinition` |
| A12 | `CorporateActionOption` | `*` | `Option` | `CorporateActionDistribution` | `*` | `Distribution` |
| A13 | `CorporateActionDistribution` | `1` | `RelatedDistribution` | `CorporateActionProceedsDeliveryInstruction` | `*` | `CorporateActionProceedsDeliveryInstruction` |
| A14 | `CorporateActionProceedsDeliveryInstruction` | `1` | `RelatedCorporateAction` | `PaymentObligation` | `*` | `CashProceedsMovement` |
| A15 | `CorporateActionProceedsDeliveryInstruction` | `0..1` | `RelatedCorporateAction` | `SecuritiesDeliveryObligation` | `*` | `SecuritiesProceedsMovement` |

### Picture observations and limitations

- The second subtype of CorporateActionEntitlement is truncated as CorporateActionSecuritiesEntitle... in this image. The separate Entitlement view spells out CorporateActionSecuritiesEntitlement.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["SecuritiesModification"]
class C1["CorporateActionEvent"]
class C2["CorporateActionServicing"]
class C3["SecuritiesAccount"]
class C4["MandatoryCorporateAction"]
class C5["VoluntaryCorporateAction"]
class C6["ChoiceCorporateAction"]
class C7["CorporateActionOptionServicing"]
class C8["CorporateActionOption"]
class C9["ProceedsDefinition"]
class C10["CashProceedsDefinition"]
class C11["SecuritiesProceedsDefinition"]
class C12["CorporateActionNotification"]
class C13["CorporateActionElection"]
class C14["CorporateActionEntitlement"]
class C15["CorporateActionCashEntitlement"]
class C16["CorporateActionDistribution"]
class C17["CorporateActionProceedsDeliveryInstruction"]
class C18["PaymentObligation"]
class C19["SecuritiesDeliveryObligation"]
C1 <|-- C4
C1 <|-- C5
C4 <|-- C6
C9 <|-- C10
C9 <|-- C11
C14 <|-- C15
C0 "*" -- "1" C1 : A1
C1 "*" -- "*" C2 : A2
C2 "*" -- "*" C3 : A3
C2 "0..1" -- "*" C7 : A4
C2 "0..1" -- "*" C12 : A5
C2 "0..1" -- "*" C14 : A6
C2 "0..1" -- C13 : A7
C2 "0..1" -- "*" C16 : A8
C6 "0..1" -- C8 : A9
C7 "*" -- "0..1" C8 : A10
C8 "0..1" -- "*" C9 : A11
C8 "*" -- "*" C16 : A12
C16 "1" -- "*" C17 : A13
C17 "1" -- "*" C18 : A14
C17 "0..1" -- "*" C19 : A15
```

### Render comparison

Compared event and proceeds branches, A4 option servicing and A13–A15 delivery links. The source truncates its second entitlement subtype. Only the cash subtype is drawn here, and the note preserves the unresolved branch.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashProceedsDefinition | Cash Proceeds Definition | [bc-0a6e8be19fae37c91a2a](../../../business-components/bc-0a6e8be19fae37c91a2a.md), [bc-bef07f7098f6336a9a88](../../../business-components/bc-bef07f7098f6336a9a88.md) |
| ChoiceCorporateAction | Choice Corporate Action | [bc-87d32835f3d3f0c24130](../../../business-components/bc-87d32835f3d3f0c24130.md) |
| CorporateActionCashEntitlement | Corporate Action Cash Entitlement | [bc-50a3d09a048aa401d047](../../../business-components/bc-50a3d09a048aa401d047.md) |
| CorporateActionDistribution | Corporate Action Distribution | [bc-f371fbd458438de6240f](../../../business-components/bc-f371fbd458438de6240f.md) |
| CorporateActionElection | Corporate Action Election | [bc-214db61e201fbc40644b](../../../business-components/bc-214db61e201fbc40644b.md) |
| CorporateActionEntitlement | Corporate Action Entitlement | [bc-0bc0234d0219c7cbd309](../../../business-components/bc-0bc0234d0219c7cbd309.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionNotification | Corporate Action Notification | [bc-e39982da70a921e020e6](../../../business-components/bc-e39982da70a921e020e6.md) |
| CorporateActionOption | Corporate Action Option | [bc-7e0e3887362514d352fa](../../../business-components/bc-7e0e3887362514d352fa.md), [bc-8e1bf225c7608bf4fb65](../../../business-components/bc-8e1bf225c7608bf4fb65.md) |
| CorporateActionOptionServicing | Corporate Action Option Servicing | [bc-45f1736fa5c99996833e](../../../business-components/bc-45f1736fa5c99996833e.md) |
| CorporateActionProceedsDeliveryInstruction | Corporate Action Proceeds Delivery Instruction | [bc-891d3baa18dc03757d71](../../../business-components/bc-891d3baa18dc03757d71.md) |
| CorporateActionServicing | Corporate Action Servicing | [bc-92131eba5c74bd43c091](../../../business-components/bc-92131eba5c74bd43c091.md) |
| MandatoryCorporateAction | Mandatory Corporate Action | [bc-73acdc1add436402eaca](../../../business-components/bc-73acdc1add436402eaca.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| ProceedsDefinition | Proceeds Definition | [bc-0d37063b05a28beafae9](../../../business-components/bc-0d37063b05a28beafae9.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SecuritiesDeliveryObligation | Securities Delivery Obligation | [bc-4cc4908fe927e458115a](../../../business-components/bc-4cc4908fe927e458115a.md) |
| SecuritiesModification | Securities Modification | [bc-67775b4e3d947006315d](../../../business-components/bc-67775b4e3d947006315d.md) |
| SecuritiesProceedsDefinition | Securities Proceeds Definition | [bc-1f9faee2c115bc82feb8](../../../business-components/bc-1f9faee2c115bc82feb8.md) |
| VoluntaryCorporateAction | Voluntary Corporate Action | [bc-c9cbc6f271224aeca8e0](../../../business-components/bc-c9cbc6f271224aeca8e0.md) |
