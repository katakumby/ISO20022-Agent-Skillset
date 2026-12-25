---
template: false
document_kind: "business-model-view"
title: "Collateral / Agreement"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Agreement"
view_id: "src-000386/03-agreement"
component_names: ["Agreement", "CollateralAgreement", "ExposureTerm", "IndependentAmountTerm", "MasterAgreement", "StandingSettlementInstruction", "VariationMarginTerm"]
source_locations: [{"worksheet": "Agreement", "cells": ["A31", "A32"], "pictures": [{"shape_id": 17434, "store_index": 7, "order": 1, "anchor": "A1:O26", "client_anchor": [2, 0, 0, 0, 0, 14, 176, 25, 230], "sha256": "f198e39a7986609ffeed259e5891cb277e80b84625e692dc0c09aec1e282f119"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "f198e39a7986609ffeed259e5891cb277e80b84625e692dc0c09aec1e282f119", "transcription_sha256": "bc68345cfb222caa3fd0cd4242d656a9ae9951cafc03f2e100349513be5c11ac", "mermaid_sha256": "8f7ccae527d2a780af255fb99adbb768242b67756b18adee173079c002f980bf", "nodes": 7, "edges": 7, "svg_sha256": "b8b19e37ce9c44f64b3636ccd45ed7aa01bbeff7dc8ea1a7d63f79a977f4aa33", "observation": "Both agreement subtype arrows point to Agreement. A1 remains a separate association between those subtypes. Both term subtype arrows point to ExposureTerm, reached through A3."}]
search_terms: "Collateral / Agreement"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / Agreement

**src-000386** · `Collateral.xls` · worksheet `Agreement` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A31` — MasterAgreement and CollateralAgreement are two kinds of Agreement. They are also related as a CollateralAgreement is governed by a MasterAgreement.
- `A32` — A CollateraAgreement contains an ExposureTerm which is specified as IndependentAmountTerm and VariationMarginTerm.

## Picture 1 — shape 17434 at A1:O26

Worksheet drawing order 1. PNG SHA-256 `f198e39a7986609ffeed259e5891cb277e80b84625e692dc0c09aec1e282f119`.

Components shown in the picture include Agreement, MasterAgreement, CollateralAgreement, StandingSettlementInstruction, ExposureTerm, IndependentAmountTerm, VariationMarginTerm.

### Specializations

- **MasterAgreement** specializes **Agreement**.
- **CollateralAgreement** specializes **Agreement**.
- **IndependentAmountTerm** specializes **ExposureTerm**.
- **VariationMarginTerm** specializes **ExposureTerm**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `MasterAgreement` | `*` | `AssociatedMasterAgreement` | `CollateralAgreement` | `0..1` | `CollateralAgreement` |
| A2 | `CollateralAgreement` | `1` | `RelatedCollateralAgreement` | `StandingSettlementInstruction` | `*` | `StandingSettlementInstructions` |
| A3 | `CollateralAgreement` | `0..1` | `RelatedCollateralAgreement` | `ExposureTerm` | `*` | `ExposureTerm` |

### Picture observations and limitations

- The agreement subtypes also have a direct association with one another.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Agreement"]
class C1["MasterAgreement"]
class C2["CollateralAgreement"]
class C3["StandingSettlementInstruction"]
class C4["ExposureTerm"]
class C5["IndependentAmountTerm"]
class C6["VariationMarginTerm"]
C0 <|-- C1
C0 <|-- C2
C4 <|-- C5
C4 <|-- C6
C1 "*" -- "0..1" C2 : A1
C2 "1" -- "*" C3 : A2
C2 "0..1" -- "*" C4 : A3
```

### Render comparison

Both agreement subtype arrows point to Agreement. A1 remains a separate association between those subtypes. Both term subtype arrows point to ExposureTerm, reached through A3.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Agreement | Agreement | [bc-ec362d290bd9bb2d6fcb](../../../business-components/bc-ec362d290bd9bb2d6fcb.md) |
| CollateralAgreement | Collateral Agreement | [bc-a28fca59389a8e624bca](../../../business-components/bc-a28fca59389a8e624bca.md) |
| ExposureTerm | Exposure Term | [bc-1131b6aebb1c627f9141](../../../business-components/bc-1131b6aebb1c627f9141.md) |
| IndependentAmountTerm | Independent Amount Term | [bc-1a7ae7ba22d77f96209d](../../../business-components/bc-1a7ae7ba22d77f96209d.md) |
| MasterAgreement | Master Agreement | [bc-2e570acf6bb8dc3c0523](../../../business-components/bc-2e570acf6bb8dc3c0523.md) |
| StandingSettlementInstruction | Standing Settlement Instruction | [bc-22be43d596af4eaf1474](../../../business-components/bc-22be43d596af4eaf1474.md) |
| VariationMarginTerm | Variation Margin Term | [bc-ad8ab772c3b7f8a5fae0](../../../business-components/bc-ad8ab772c3b7f8a5fae0.md) |
