---
template: false
document_kind: "business-model-view"
title: "Funds / NAV"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000388"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "NAV"
view_id: "src-000388/05-nav"
component_names: ["InvestmentFundClass", "NetAssetValueCalculation", "PerformanceFactors", "SecuritiesPricing", "Security", "ValuationStatistics"]
source_locations: [{"worksheet": "NAV", "cells": [], "pictures": [{"shape_id": 24618, "store_index": 8, "order": 1, "anchor": "A1:M30", "client_anchor": [2, 0, 0, 0, 0, 12, 1008, 29, 26], "sha256": "19ea201e2fb8425391f65adea6e8bb6b93ed760f9a3136838d6e51619d20f97e"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "19ea201e2fb8425391f65adea6e8bb6b93ed760f9a3136838d6e51619d20f97e", "transcription_sha256": "83b4bdb945f11f4a210769008a737a057940adb7fcc6aa99998d611fcd8421d4", "mermaid_sha256": "7e26c038d781532fdc2b504231fce75a01d5adc067de3069092145348dc66053", "nodes": 6, "edges": 6, "svg_sha256": "f458070ace7347376e27bbc03d919617225580e15f127acab559237b065fd04e", "observation": "Checked InvestmentFundClass specialization of Security, the two pricing links and the different multiplicities on A4 to InvestmentFundClass and A5 to PerformanceFactors."}]
search_terms: "Funds / NAV"
source_sha256: "6fce587cd53bfa62ff38b533b9e3a3e6d6ba0a4fea4e6033fed117a8412ab288"
---

# Funds / NAV

**src-000388** · `Funds.xls` · worksheet `NAV` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 24618 at A1:M30

Worksheet drawing order 1. PNG SHA-256 `19ea201e2fb8425391f65adea6e8bb6b93ed760f9a3136838d6e51619d20f97e`.

Components shown in the picture include SecuritiesPricing, ValuationStatistics, NetAssetValueCalculation, PerformanceFactors, Security, InvestmentFundClass.

### Specializations

- **InvestmentFundClass** specializes **Security**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `SecuritiesPricing` | `1` | `PriceChange` | `ValuationStatistics` | `*` | `PriceChangeRelatedStatistics` |
| A2 | `SecuritiesPricing` | `*` | `Pricing` | `Security` | `*` | `Security` |
| A3 | `ValuationStatistics` | `*` | `ValuationStatistics` | `NetAssetValueCalculation` | `1` | `NetAssetValueCalculation` |
| A4 | `NetAssetValueCalculation` | `0..1` | `NetAssetValueCalculation` | `InvestmentFundClass` | `1` | `RelatedFund` |
| A5 | `NetAssetValueCalculation` | `0..1` | `NetAssetValueCalculation` | `PerformanceFactors` | `0..1` | `InvestmentFundPerformanceFactors` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["SecuritiesPricing"]
class C1["ValuationStatistics"]
class C2["NetAssetValueCalculation"]
class C3["PerformanceFactors"]
class C4["Security"]
class C5["InvestmentFundClass"]
C4 <|-- C5
C0 "1" -- "*" C1 : A1
C0 "*" -- "*" C4 : A2
C1 "*" -- "1" C2 : A3
C2 "0..1" -- "1" C5 : A4
C2 "0..1" -- "0..1" C3 : A5
```

### Render comparison

Checked InvestmentFundClass specialization of Security, the two pricing links and the different multiplicities on A4 to InvestmentFundClass and A5 to PerformanceFactors.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| InvestmentFundClass | Investment Fund Class | [bc-1089e9d8af2a0cd64ee7](../../../business-components/bc-1089e9d8af2a0cd64ee7.md) |
| NetAssetValueCalculation | Net Asset Value Calculation | [bc-b0ebfc4418fb9fb1bce3](../../../business-components/bc-b0ebfc4418fb9fb1bce3.md) |
| PerformanceFactors | Performance Factors | [bc-823eb2a8e1fa344f1e2a](../../../business-components/bc-823eb2a8e1fa344f1e2a.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| ValuationStatistics | Valuation Statistics | [bc-58d1f3577205956e2c3b](../../../business-components/bc-58d1f3577205956e2c3b.md) |
