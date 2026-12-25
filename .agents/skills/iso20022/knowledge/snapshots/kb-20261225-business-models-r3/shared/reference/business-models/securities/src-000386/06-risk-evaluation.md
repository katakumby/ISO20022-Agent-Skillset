---
template: false
document_kind: "business-model-view"
title: "Collateral / RiskEvaluation"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "RiskEvaluation"
view_id: "src-000386/06-risk-evaluation"
component_names: ["CollateralBalance", "CounterpartyRisk", "ExposureCalculation", "IndependentAmount", "MarginAmountRequirement", "TransactionRisk"]
source_locations: [{"worksheet": "RiskEvaluation", "cells": ["A24", "A25", "A26", "A27"], "pictures": [{"shape_id": 25620, "store_index": 10, "order": 1, "anchor": "A1:R23", "client_anchor": [2, 0, 0, 0, 0, 17, 432, 22, 154], "sha256": "45ed6b59f45076c1706f86884e1a26685ad33a003aa5699e6a1df1592165d79a"}, {"shape_id": 25621, "store_index": 11, "order": 2, "anchor": "A1:S23", "client_anchor": [2, 0, 0, 0, 0, 18, 720, 22, 154], "sha256": "0e7c78c6456abeeb3540c114e2f2ea6d1732a2ae00c12837dfccf6c4e64e0cc0"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "45ed6b59f45076c1706f86884e1a26685ad33a003aa5699e6a1df1592165d79a", "transcription_sha256": "f2b59cc361c66559cbbfce3a2b320b551125e4d6df6ee3b2669ef63b412c2571", "mermaid_sha256": "866cee025edf5c08c5f6a264840b04c5fc99019260d22427a73c969629a22d36", "nodes": 6, "edges": 7, "svg_sha256": "8adb0935a35bdca062524236493987ae0f8d8fe2c8c6dbc842dcb1c007fe296b", "observation": "Checked both CollateralBalance associations and both MarginAmountRequirement associations. A3 and A6 have uncertain ends in this lower drawing, which is covered in the combined Calc rendering."}, {"image_sha256": "0e7c78c6456abeeb3540c114e2f2ea6d1732a2ae00c12837dfccf6c4e64e0cc0", "transcription_sha256": "10929adae95315ce28f561db31b6b982aedea96288370952d8d45dad4e9e02bd", "mermaid_sha256": "eb7b62315e7dc064d87969f35eca02321849a66a8e605593c34a7f3771ef1f8a", "nodes": 6, "edges": 7, "svg_sha256": "68636e1f92b6751676064065abe95d2e009520c4b9aad9b4d1c28c40c1340f70", "observation": "The upper drawing keeps both pairs of associations from ExposureCalculation. A6 shows * at MarginAmountRequirement, unlike the unclear lower drawing. A3 still shows ? at ExposureCalculation."}]
search_terms: "Collateral / Risk Evaluation"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / RiskEvaluation

**src-000386** · `Collateral.xls` · worksheet `RiskEvaluation` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A24` — The risk can be calculated by transaction type or by counterparty or both. 
- `A25` — The evaluation of the risk must take into account the terms of the CollateralAgreement
- `A26` — The amounts already provided as Collateral must also be takent into account
- `A27` — The results of these calculations are indicated as the requirements

## Picture 1 — shape 25620 at A1:R23

Worksheet drawing order 1. PNG SHA-256 `45ed6b59f45076c1706f86884e1a26685ad33a003aa5699e6a1df1592165d79a`.

Components shown in the picture include ExposureCalculation, TransactionRisk, CounterpartyRisk, IndependentAmount, CollateralBalance, MarginAmountRequirement.

The second drawing covers the first at A1 in the Calc rendering. Preserve the two sets of labels separately.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `IndependentAmount` | `*` | `CurrentIndependentAmount` | `ExposureCalculation` | `0..1` | `RelatedRiskCalculation` |
| A2 | `TransactionRisk` | `*` | `TransactionRisk` | `ExposureCalculation` | `1` | `ExposureCalculation` |
| A3 | `CounterpartyRisk` | `*` | `CounterpartyRisk` | `ExposureCalculation` | `?` | `ExposureCalculation` |
| A4 | `ExposureCalculation` | `0..1` | `VariationMarginRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentVariationMargin` |
| A5 | `ExposureCalculation` | `0..1` | `SegregatedIndependentAmountRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentSegregatedIndependentAmount` |
| A6 | `ExposureCalculation` | `0..1` | `VariationMarginAmountRequirementCalculation` | `MarginAmountRequirement` | `?` | `VariationMarginAmountRequirement` |
| A7 | `ExposureCalculation` | `0..1` | `SegregatedAmountRequirementCalculation` | `MarginAmountRequirement` | `*` | `SegregatedAmountRequirement` |

### Picture observations and limitations

- The lower CollateralBalance role overlaps its box. The VariationMarginAmountRequirement text crosses its connector. Verify both ends against the second drawing.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["ExposureCalculation"]
class C1["TransactionRisk"]
class C2["CounterpartyRisk"]
class C3["IndependentAmount"]
class C4["CollateralBalance"]
class C5["MarginAmountRequirement"]
C3 "*" -- "0..1" C0 : A1
C1 "*" -- "1" C0 : A2
C2 "*" -- "?" C0 : A3
C0 "0..1" -- "1" C4 : A4
C0 "0..1" -- "1" C4 : A5
C0 "0..1" -- "?" C5 : A6
C0 "0..1" -- "*" C5 : A7
```

### Render comparison

Checked both CollateralBalance associations and both MarginAmountRequirement associations. A3 and A6 have uncertain ends in this lower drawing, which is covered in the combined Calc rendering.

## Picture 2 — shape 25621 at A1:S23

Worksheet drawing order 2. PNG SHA-256 `0e7c78c6456abeeb3540c114e2f2ea6d1732a2ae00c12837dfccf6c4e64e0cc0`.

Components shown in the picture include ExposureCalculation, TransactionRisk, CounterpartyRisk, IndependentAmount, CollateralBalance, MarginAmountRequirement.

The second drawing covers the first at A1 in the Calc rendering. Preserve the two sets of labels separately.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `IndependentAmount` | `*` | `CurrentIndependentAmount` | `ExposureCalculation` | `0..1` | `RelatedRiskCalculation` |
| A2 | `TransactionRisk` | `*` | `TransactionRisk` | `ExposureCalculation` | `1` | `ExposureCalculation` |
| A3 | `CounterpartyRisk` | `*` | `CounterpartyRisk` | `ExposureCalculation` | `?` | `ExposureCalculation` |
| A4 | `ExposureCalculation` | `0..1` | `VariationMarginRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentVariationMargin` |
| A5 | `ExposureCalculation` | `0..1` | `SegregatedIndependentAmountRelatedRiskCalculation` | `CollateralBalance` | `1` | `CurrentSegregatedIndependentAmount` |
| A6 | `ExposureCalculation` | `0..1` | `VariationMarginAmountRequirementCalculation` | `MarginAmountRequirement` | `*` | `VariationMarginAmountRequirement` |
| A7 | `ExposureCalculation` | `0..1` | `SegregatedAmountRequirementCalculation` | `MarginAmountRequirement` | `*` | `SegregatedAmountRequirement` |

### Picture observations and limitations

- The two requirements and the two balance roles are separate associations. The ExposureCalculation end of the CounterpartyRisk link is crowded.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["ExposureCalculation"]
class C1["TransactionRisk"]
class C2["CounterpartyRisk"]
class C3["IndependentAmount"]
class C4["CollateralBalance"]
class C5["MarginAmountRequirement"]
C3 "*" -- "0..1" C0 : A1
C1 "*" -- "1" C0 : A2
C2 "*" -- "?" C0 : A3
C0 "0..1" -- "1" C4 : A4
C0 "0..1" -- "1" C4 : A5
C0 "0..1" -- "*" C5 : A6
C0 "0..1" -- "*" C5 : A7
```

### Render comparison

The upper drawing keeps both pairs of associations from ExposureCalculation. A6 shows * at MarginAmountRequirement, unlike the unclear lower drawing. A3 still shows ? at ExposureCalculation.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CollateralBalance | Collateral Balance | [bc-a95e63c10dbbd2279e8b](../../../business-components/bc-a95e63c10dbbd2279e8b.md) |
| CounterpartyRisk | Counterparty Risk | [bc-ae7a272e414a169621a3](../../../business-components/bc-ae7a272e414a169621a3.md) |
| ExposureCalculation | Exposure Calculation | [bc-1c19aae1fb2a93c1e43d](../../../business-components/bc-1c19aae1fb2a93c1e43d.md) |
| IndependentAmount | Independent Amount | [bc-066b8c6fc1242e183799](../../../business-components/bc-066b8c6fc1242e183799.md) |
| MarginAmountRequirement | Margin Amount Requirement | [bc-059a25b2d2150170700b](../../../business-components/bc-059a25b2d2150170700b.md) |
| TransactionRisk | Transaction Risk | [bc-55c0c1a7a5148615ebb4](../../../business-components/bc-55c0c1a7a5148615ebb4.md) |
