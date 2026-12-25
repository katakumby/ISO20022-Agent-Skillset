---
template: false
document_kind: "business-model-view"
title: "Collateral / MarginCall"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "MarginCall"
view_id: "src-000386/07-margin-call"
component_names: ["CentralClearingCounterpartyRole", "ClearingMemberRole", "ClearingSystem", "Collateral", "CollateralBalance", "CollateralMovement", "DefaultFund", "DefaultFundContribution", "ExpectedCollateralType", "ExposureCalculation", "MarginCall", "Security", "System", "SystemPartyRole"]
source_locations: [{"worksheet": "MarginCall", "cells": ["A33", "A34"], "pictures": [{"shape_id": 21530, "store_index": 12, "order": 1, "anchor": "A1:W41", "client_anchor": [2, 0, 0, 0, 0, 22, 656, 40, 166], "sha256": "03ed54bc7449b05a5f89282ca200bb1d8729e62c25f3564647d10599d6f5dba0"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "03ed54bc7449b05a5f89282ca200bb1d8729e62c25f3564647d10599d6f5dba0", "transcription_sha256": "73f2ba1ce97fe1428372535e8b570022dc77734596bc89504784508953793e16", "mermaid_sha256": "7c436a703704cbf4a1f06faf8c3d579c220e363050968d3919bc2543813b9ea2", "nodes": 14, "edges": 14, "svg_sha256": "3de8246cc9f95bed3e065dffaab3bd5f00828e0b96fec4132b35dd99c25f8d38", "observation": "Checked A1 and A2 to ExpectedCollateralType, both clearing generalizations, and the separate balance network. Multiplicities cluster below MarginCall. The A6 contribution end remains unclear."}]
search_terms: "Collateral / Margin Call"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / MarginCall

**src-000386** · `Collateral.xls` · worksheet `MarginCall` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A33` — The MarginCall specifies the type of collateral which is expected, the amounts of the DefaultFundContribution and of VariationMargin.
- `A34` — It results in a CollateralMovement.

## Picture 1 — shape 21530 at A1:W41

Worksheet drawing order 1. PNG SHA-256 `03ed54bc7449b05a5f89282ca200bb1d8729e62c25f3564647d10599d6f5dba0`.

Components shown in the picture include MarginCall, ExpectedCollateralType, CollateralMovement, Security, DefaultFundContribution, DefaultFund, SystemPartyRole, ClearingMemberRole, System, ClearingSystem, CentralClearingCounterpartyRole, ExposureCalculation, CollateralBalance, Collateral.

### Specializations

- **ClearingMemberRole** specializes **SystemPartyRole**.
- **ClearingSystem** specializes **System**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `MarginCall` | `0..1` | `VariationMarginRelatedCall` | `ExpectedCollateralType` | `1` | `ExpectedVariationMarginType` |
| A2 | `MarginCall` | `0..1` | `SegregatedIndependentAmountRelatedCall` | `ExpectedCollateralType` | `1` | `ExpectedSegregatedIndependentAmountType` |
| A3 | `MarginCall` | `*` | `MarginCall` | `CollateralMovement` | `*` | `CollateralMovement` |
| A4 | `MarginCall` | `1` | `RelatedMarginCall` | `Security` | `*` | `Security` |
| A5 | `MarginCall` | `0..1` | `RelatedMarginCall` | `DefaultFundContribution` | `1` | `DefaultFundContribution` |
| A6 | `DefaultFundContribution` | `?` | `Contribution` | `DefaultFund` | `*` | `DefaultFund` |
| A7 | `ClearingSystem` | `1` | `ClearingSystem` | `DefaultFund` | `*` | `DefaultFund` |
| A8 | `ClearingSystem` | `*` | `System` | `CentralClearingCounterpartyRole` | `0..1` | `CentralClearingCounterparty` |
| A9 | `SystemPartyRole` | `*` | `PartyRole` | `System` | `1..*` | `RelatedSystem` |
| A10 | `ExposureCalculation` | `0..1` | `VariationMarginRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentVariationMargin` |
| A11 | `ExposureCalculation` | `0..1` | `SegregatedIndependentAmountRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentSegregatedIndependentAmount` |
| A12 | `CollateralBalance` | `0..1` | `CollateralBalance` | `Collateral` | `*` | `CollateralDescription` |

### Picture observations and limitations

- The Contribution label overlaps a multiplicity. The ExposureCalculation, CollateralBalance and Collateral group is drawn separately from the MarginCall group. Security carries the package label Securities.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["MarginCall"]
class C1["ExpectedCollateralType"]
class C2["CollateralMovement"]
class C3["Security"]
class C4["DefaultFundContribution"]
class C5["DefaultFund"]
class C6["SystemPartyRole"]
class C7["ClearingMemberRole"]
class C8["System"]
class C9["ClearingSystem"]
class C10["CentralClearingCounterpartyRole"]
class C11["ExposureCalculation"]
class C12["CollateralBalance"]
class C13["Collateral"]
C6 <|-- C7
C8 <|-- C9
C0 "0..1" -- "1" C1 : A1
C0 "0..1" -- "1" C1 : A2
C0 "*" -- "*" C2 : A3
C0 "1" -- "*" C3 : A4
C0 "0..1" -- "1" C4 : A5
C4 "?" -- "*" C5 : A6
C9 "1" -- "*" C5 : A7
C9 "*" -- "0..1" C10 : A8
C6 "*" -- "1..*" C8 : A9
C11 "0..1" -- "1" C12 : A10
C11 "0..1" -- "1" C12 : A11
C12 "0..1" -- "*" C13 : A12
```

### Render comparison

Checked A1 and A2 to ExpectedCollateralType, both clearing generalizations, and the separate balance network. Multiplicities cluster below MarginCall. The A6 contribution end remains unclear.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CentralClearingCounterpartyRole | Central Clearing Counterparty Role | [bc-0843b06238b36c6d4606](../../../business-components/bc-0843b06238b36c6d4606.md) |
| ClearingMemberRole | Clearing Member Role | [bc-b5bcbb60167e6c9a39ff](../../../business-components/bc-b5bcbb60167e6c9a39ff.md), [bc-d7b585ddae042395e959](../../../business-components/bc-d7b585ddae042395e959.md) |
| ClearingSystem | Clearing System | [bc-8da1b91f9834a00dd2e3](../../../business-components/bc-8da1b91f9834a00dd2e3.md) |
| Collateral | Collateral | [bc-f860830f445fb695af77](../../../business-components/bc-f860830f445fb695af77.md) |
| CollateralBalance | Collateral Balance | [bc-a95e63c10dbbd2279e8b](../../../business-components/bc-a95e63c10dbbd2279e8b.md) |
| CollateralMovement | Collateral Movement | [bc-66d9b25a92fe5162b64f](../../../business-components/bc-66d9b25a92fe5162b64f.md) |
| DefaultFund | Default Fund | [bc-04447570d79a615e44d7](../../../business-components/bc-04447570d79a615e44d7.md) |
| DefaultFundContribution | Default Fund Contribution | [bc-173989cea050c804f0f7](../../../business-components/bc-173989cea050c804f0f7.md) |
| ExpectedCollateralType | Expected Collateral Type | [bc-06ff5d9fc50fc7c038a8](../../../business-components/bc-06ff5d9fc50fc7c038a8.md) |
| ExposureCalculation | Exposure Calculation | [bc-1c19aae1fb2a93c1e43d](../../../business-components/bc-1c19aae1fb2a93c1e43d.md) |
| MarginCall | Margin Call | [bc-6f9fa6008f9ce9c9ed25](../../../business-components/bc-6f9fa6008f9ce9c9ed25.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| System | System | [bc-f68b7e24501e8aa531fa](../../../business-components/bc-f68b7e24501e8aa531fa.md) |
| SystemPartyRole | System Party Role | [bc-2ae3edd86aaf19e171cd](../../../business-components/bc-2ae3edd86aaf19e171cd.md) |
