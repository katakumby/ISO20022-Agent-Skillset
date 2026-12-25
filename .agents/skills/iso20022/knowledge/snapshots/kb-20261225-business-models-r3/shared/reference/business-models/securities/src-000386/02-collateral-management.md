---
template: false
document_kind: "business-model-view"
title: "Collateral / CollateralManagement"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "CollateralManagement"
view_id: "src-000386/02-collateral-management"
component_names: ["Adjustment", "Collateral", "CollateralAgreement", "CollateralInterestAdministration", "CollateralManagement", "CollateralMovement", "CollateralProposal", "CollateralStatus", "CollateralSubstitution", "CollateralValuation", "DisputeManagement", "ExposureCalculation", "MarginCall"]
source_locations: [{"worksheet": "CollateralManagement", "cells": ["A46", "A48", "B48", "A49", "B49", "A50", "B50", "A51", "B51", "A52", "B52", "A53", "B53"], "pictures": [{"shape_id": 16410, "store_index": 6, "order": 1, "anchor": "A1:G44", "client_anchor": [2, 0, 0, 0, 0, 6, 448, 43, 51], "sha256": "9705984f7776c31bd8a07b0595bd28c246d1cbb24b20752bd33197361e493083"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "9705984f7776c31bd8a07b0595bd28c246d1cbb24b20752bd33197361e493083", "transcription_sha256": "790cb7c2a4043ab301b58599f4070672fd05a9201cb535f6c0b80baa9ce8f7af", "mermaid_sha256": "435d98fb7bffe1ae2798fdb31f4eb68f7c60a17767094178be4eebae363d6338", "nodes": 13, "edges": 14, "svg_sha256": "367952f56e33bf43969586990dbf70576526d722d56d865a45e64563c71fe5cf", "observation": "Traced A13 and A14 from MarginCall and CollateralProposal to CollateralMovement, and A9 and A11 to CollateralSubstitution. End labels overlap below CollateralManagement. A1, A4 and A5 retain unresolved ends."}]
search_terms: "Collateral / Collateral Management"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / CollateralManagement

**src-000386** · `Collateral.xls` · worksheet `CollateralManagement` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A46` — The management of collateral may be divided in different processes:
- `A48` — ExposureCalculation
- `B48` — calculation of the risk per type of transaction and per counterparty, taking into account several other parameters
- `A49` — MarginCall
- `B49` — on the basis of the exposure calculation, request to receive/deliver collateral
- `A50` — CollateralProposal
- `B50` — proposal by one party (the giver) to another one of a quantity of asset(s) to cover the collateral needs
- `A51` — CollateralValuation
- `B51` — calculation of the value of the collateral held by one party
- `A52` — CollateralSubstitution
- `B52` — proposal to replace one type of collateral by another one
- `A53` — DisputeManagement
- `B53` — process of qualifying the elements of a dispute between taker and granter

## Picture 1 — shape 16410 at A1:G44

Worksheet drawing order 1. PNG SHA-256 `9705984f7776c31bd8a07b0595bd28c246d1cbb24b20752bd33197361e493083`.

Components shown in the picture include CollateralManagement, CollateralAgreement, ExposureCalculation, MarginCall, CollateralProposal, CollateralValuation, Adjustment, DisputeManagement, CollateralInterestAdministration, CollateralSubstitution, Collateral, CollateralStatus, CollateralMovement.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CollateralAgreement` | `?` | `AgreedTerms` | `CollateralManagement` | `0..1` | `CollateralManagement` |
| A2 | `ExposureCalculation` | `0..1` | `RiskToCover` | `CollateralManagement` | `*` | `RiskCoverage` |
| A3 | `CollateralManagement` | `1` | `RelatedManagementProcess` | `MarginCall` | `*` | `MarginCall` |
| A4 | `CollateralManagement` | `?` | `RelatedManagementProcess` | `CollateralProposal` | `*` | `CollateralProposal` |
| A5 | `CollateralManagement` | `?` | `RelatedManagementProcess` | `CollateralValuation` | `*` | `CollateralValuation` |
| A6 | `CollateralManagement` | `0..1` | `CollateralManagement` | `Adjustment` | `*` | `FeesAndCommissions` |
| A7 | `CollateralManagement` | `0..1` | `RelatedManagementProcess` | `DisputeManagement` | `*` | `DisputeManagement` |
| A8 | `CollateralManagement` | `1` | `CollateralManagement` | `CollateralInterestAdministration` | `*` | `InterestManagement` |
| A9 | `CollateralManagement` | `0..1` | `RelatedManagementProcess` | `CollateralSubstitution` | `*` | `CollateralSubstitution` |
| A10 | `CollateralManagement` | `1` | `CollateralManagement` | `Collateral` | `*` | `Collateral` |
| A11 | `Collateral` | `*` | `NewCollateral` | `CollateralSubstitution` | `0..1` | `RelatedCollateralSubstitution` |
| A12 | `Collateral` | `0..1` | `Collateral` | `CollateralStatus` | `*` | `Status` |
| A13 | `MarginCall` | `*` | `MarginCall` | `CollateralMovement` | `*` | `CollateralMovement` |
| A14 | `CollateralProposal` | `1` | `RelatedCollateralProposal` | `CollateralMovement` | `*` | `ProposedCollateralMovement` |

### Picture observations and limitations

- Several labels overlap near CollateralManagement. AgreedTerms intersects a symbol at the agreement end. Verify multiplicities for the proposal and valuation branches before relying on them.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CollateralManagement"]
class C1["CollateralAgreement"]
class C2["ExposureCalculation"]
class C3["MarginCall"]
class C4["CollateralProposal"]
class C5["CollateralValuation"]
class C6["Adjustment"]
class C7["DisputeManagement"]
class C8["CollateralInterestAdministration"]
class C9["CollateralSubstitution"]
class C10["Collateral"]
class C11["CollateralStatus"]
class C12["CollateralMovement"]
C1 "?" -- "0..1" C0 : A1
C2 "0..1" -- "*" C0 : A2
C0 "1" -- "*" C3 : A3
C0 "?" -- "*" C4 : A4
C0 "?" -- "*" C5 : A5
C0 "0..1" -- "*" C6 : A6
C0 "0..1" -- "*" C7 : A7
C0 "1" -- "*" C8 : A8
C0 "0..1" -- "*" C9 : A9
C0 "1" -- "*" C10 : A10
C10 "*" -- "0..1" C9 : A11
C10 "0..1" -- "*" C11 : A12
C3 "*" -- "*" C12 : A13
C4 "1" -- "*" C12 : A14
```

### Render comparison

Traced A13 and A14 from MarginCall and CollateralProposal to CollateralMovement, and A9 and A11 to CollateralSubstitution. End labels overlap below CollateralManagement. A1, A4 and A5 retain unresolved ends.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Adjustment | Adjustment | [bc-04aa963ac0863527945c](../../../business-components/bc-04aa963ac0863527945c.md) |
| Collateral | Collateral | [bc-f860830f445fb695af77](../../../business-components/bc-f860830f445fb695af77.md) |
| CollateralAgreement | Collateral Agreement | [bc-a28fca59389a8e624bca](../../../business-components/bc-a28fca59389a8e624bca.md) |
| CollateralInterestAdministration | Collateral Interest Administration | [bc-599d7620fe90c5fa898f](../../../business-components/bc-599d7620fe90c5fa898f.md) |
| CollateralManagement | Collateral Management | [bc-8e354388788dacd125dc](../../../business-components/bc-8e354388788dacd125dc.md) |
| CollateralMovement | Collateral Movement | [bc-66d9b25a92fe5162b64f](../../../business-components/bc-66d9b25a92fe5162b64f.md) |
| CollateralProposal | Collateral Proposal | [bc-b8a736c5b267c6ce8c6a](../../../business-components/bc-b8a736c5b267c6ce8c6a.md) |
| CollateralStatus | Collateral Status | [bc-09df0495484a3a893802](../../../business-components/bc-09df0495484a3a893802.md) |
| CollateralSubstitution | Collateral Substitution | [bc-82b8a5b19b77a0030923](../../../business-components/bc-82b8a5b19b77a0030923.md) |
| CollateralValuation | Collateral Valuation | [bc-a82dc14695f699b3f4a4](../../../business-components/bc-a82dc14695f699b3f4a4.md) |
| DisputeManagement | Dispute Management | [bc-1474ca3644d6f3e41db2](../../../business-components/bc-1474ca3644d6f3e41db2.md) |
| ExposureCalculation | Exposure Calculation | [bc-1c19aae1fb2a93c1e43d](../../../business-components/bc-1c19aae1fb2a93c1e43d.md) |
| MarginCall | Margin Call | [bc-6f9fa6008f9ce9c9ed25](../../../business-components/bc-6f9fa6008f9ce9c9ed25.md) |
