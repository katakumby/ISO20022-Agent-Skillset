---
template: false
document_kind: "business-model-view"
title: "Collateral / Collateral"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Collateral"
view_id: "src-000386/04-collateral"
component_names: ["Account", "AssetHolding", "Collateral", "CollateralAgreement", "CollateralBalance", "CollateralStatus"]
source_locations: [{"worksheet": "Collateral", "cells": [], "pictures": [{"shape_id": 20506, "store_index": 8, "order": 1, "anchor": "A1:P22", "client_anchor": [2, 0, 0, 0, 0, 15, 896, 21, 243], "sha256": "a447a3f7e37c75a2f3c663bec6cd70e54e7cfb1809e6da72ba8e1fb82ebe33fe"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "a447a3f7e37c75a2f3c663bec6cd70e54e7cfb1809e6da72ba8e1fb82ebe33fe", "transcription_sha256": "a2ef44167448db40e3ec17970d1fc0810ecd2f42f584abd1eb6ce19820cd5587", "mermaid_sha256": "e5054e18ee40fbbbcb60d24fc2471766c6d92c05a3e5b85070f4d8f95e49d60b", "nodes": 6, "edges": 7, "svg_sha256": "57d611426e614a1521e52378a7e2acd7ca2cc24ac8198931bb5a08ae88259221", "observation": "Checked paths from the agreement and status through Collateral, with three separate AssetHolding links A5–A7. The A6 multiplicity at AssetHolding remains unresolved."}]
search_terms: "Collateral / Collateral"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / Collateral

**src-000386** · `Collateral.xls` · worksheet `Collateral` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 20506 at A1:P22

Worksheet drawing order 1. PNG SHA-256 `a447a3f7e37c75a2f3c663bec6cd70e54e7cfb1809e6da72ba8e1fb82ebe33fe`.

Components shown in the picture include CollateralAgreement, CollateralStatus, Collateral, CollateralBalance, Account, AssetHolding.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CollateralAgreement` | `1` | `CollateralAgreement` | `Collateral` | `*` | `Collateral` |
| A2 | `CollateralStatus` | `*` | `Status` | `Collateral` | `0..1` | `Collateral` |
| A3 | `Collateral` | `*` | `CollateralDescription` | `CollateralBalance` | `0..1` | `CollateralBalance` |
| A4 | `Collateral` | `0..1` | `RelatedCollateralProcess` | `Account` | `*` | `CollateralAccount` |
| A5 | `Collateral` | `1` | `VariationMarginCollateral` | `AssetHolding` | `*` | `VariationMarginAssetHolding` |
| A6 | `Collateral` | `1` | `IndependentAmountCollateral` | `AssetHolding` | `?` | `SegregatedIndependentAmountAssetHolding` |
| A7 | `Collateral` | `*` | `Collateral` | `AssetHolding` | `1` | `AssetHolding` |

### Picture observations and limitations

- Three distinct connectors link Collateral and AssetHolding. The two upper role labels touch at the AssetHolding box, obscuring the multiplicity on the middle line.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CollateralAgreement"]
class C1["CollateralStatus"]
class C2["Collateral"]
class C3["CollateralBalance"]
class C4["Account"]
class C5["AssetHolding"]
C0 "1" -- "*" C2 : A1
C1 "*" -- "0..1" C2 : A2
C2 "*" -- "0..1" C3 : A3
C2 "0..1" -- "*" C4 : A4
C2 "1" -- "*" C5 : A5
C2 "1" -- "?" C5 : A6
C2 "*" -- "1" C5 : A7
```

### Render comparison

Checked paths from the agreement and status through Collateral, with three separate AssetHolding links A5–A7. The A6 multiplicity at AssetHolding remains unresolved.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AssetHolding | Asset Holding | [bc-819d0dd13d9ea80017da](../../../business-components/bc-819d0dd13d9ea80017da.md) |
| Collateral | Collateral | [bc-f860830f445fb695af77](../../../business-components/bc-f860830f445fb695af77.md) |
| CollateralAgreement | Collateral Agreement | [bc-a28fca59389a8e624bca](../../../business-components/bc-a28fca59389a8e624bca.md) |
| CollateralBalance | Collateral Balance | [bc-a95e63c10dbbd2279e8b](../../../business-components/bc-a95e63c10dbbd2279e8b.md) |
| CollateralStatus | Collateral Status | [bc-09df0495484a3a893802](../../../business-components/bc-09df0495484a3a893802.md) |
