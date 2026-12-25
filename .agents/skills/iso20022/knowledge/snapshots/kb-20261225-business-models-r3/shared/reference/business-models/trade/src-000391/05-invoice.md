---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / Invoice"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Invoice"
view_id: "src-000391/05-invoice"
component_names: ["Adjustment", "Allowance", "Charges", "Invoice", "LineItem", "Price", "Product"]
source_locations: [{"worksheet": "Invoice", "cells": ["A33", "A34", "B35", "B36", "B37", "B38"], "pictures": [{"shape_id": 36900, "store_index": 8, "order": 1, "anchor": "A5:R32", "client_anchor": [2, 0, 0, 4, 0, 17, 837, 31, 181], "sha256": "c459c527cf4a66cbf94274540d910c93085ae59faebf0d96ffd2fe46bb1bd712"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "c459c527cf4a66cbf94274540d910c93085ae59faebf0d96ffd2fe46bb1bd712", "transcription_sha256": "e4ec9c54ea9c84df102f54ac2f79360f55176d9fae309c8711570facbd7a62ae", "mermaid_sha256": "e5d7ab83ea7502e8a90632fda5e679dae2aa5595da05a798ebd5f02d9224812c", "nodes": 7, "edges": 12, "svg_sha256": "1a3d9d18c9d693b2d409466fbb9e1351a77f59d45a5124709163318fd3a57ff3", "observation": "Traced both Adjustment specializations, three price lines and three LineItem to Charges lines. Closely spaced cardinalities require the table and source caveat. Tax only appears in the notes."}]
search_terms: "Commercial Trade / Invoice"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / Invoice

**src-000391** · `CommercialTrade.xls` · worksheet `Invoice` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A33` — An invoice is composed of several line items which contain the information related  to a quantity of a product which is invoiced.
- `A34` — There are 4 elements which can modify the gross amount:
- `B35` —  - Tax
- `B36` —  - Charges
- `B37` —  - Allowance
- `B38` —  - FinancialAdjustment 

## Picture 1 — shape 36900 at A5:R32

Worksheet drawing order 1. PNG SHA-256 `c459c527cf4a66cbf94274540d910c93085ae59faebf0d96ffd2fe46bb1bd712`.

Components shown in the picture include Product, Price, Invoice, LineItem, Adjustment, Charges, Allowance.

### Specializations

- **Charges** specializes **Adjustment**.
- **Allowance** specializes **Adjustment**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Product` | `0..1` | `GrossPriceProduct` | `Price` | `0..1` | `GrossPrice` |
| A2 | `Product` | `0..1` | `NetPriceProduct` | `Price` | `0..1` | `NetPrice` |
| A3 | `Product` | `0..1` | `UnitPriceProduct` | `Price` | `*` | `UnitPrice` |
| A4 | `Product` | `1` | `InvoicedProduct` | `LineItem` | `0..1` | `LineItem` |
| A5 | `Price` | `0..1` | `Price` | `Adjustment` | `*` | `PriceAdjustment` |
| A6 | `Invoice` | `0..1` | `Invoice` | `LineItem` | `*` | `LineItem` |
| A7 | `LineItem` | `0..1` | `RelatedLineItem` | `Adjustment` | `1` | `FinancialAdjustment` |
| A8 | `LineItem` | `0..1` | `NetPriceChargeLineItem` | `Charges` | `1` | `NetPriceCharge` |
| A9 | `LineItem` | `0..1` | `LogisticsChargeLineItem` | `Charges` | `*` | `LogisticsCharge` |
| A10 | `LineItem` | `1` | `LineItem` | `Charges` | `*` | `Charges` |

### Picture observations and limitations

- Three associations join LineItem and Charges. Their multiplicities are closely spaced, so check the individual pairings against the source before relying on them. Tax appears in the notes but has no box in this picture.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Product"]
class C1["Price"]
class C2["Invoice"]
class C3["LineItem"]
class C4["Adjustment"]
class C5["Charges"]
class C6["Allowance"]
C4 <|-- C5
C4 <|-- C6
C0 "0..1" -- "0..1" C1 : A1
C0 "0..1" -- "0..1" C1 : A2
C0 "0..1" -- "*" C1 : A3
C0 "1" -- "0..1" C3 : A4
C1 "0..1" -- "*" C4 : A5
C2 "0..1" -- "*" C3 : A6
C3 "0..1" -- "1" C4 : A7
C3 "0..1" -- "1" C5 : A8
C3 "0..1" -- "*" C5 : A9
C3 "1" -- "*" C5 : A10
```

### Render comparison

Traced both Adjustment specializations, three price lines and three LineItem to Charges lines. Closely spaced cardinalities require the table and source caveat. Tax only appears in the notes.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Adjustment | Adjustment | [bc-04aa963ac0863527945c](../../../business-components/bc-04aa963ac0863527945c.md) |
| Allowance | Allowance | [bc-0ebd742d0d79bd5f3883](../../../business-components/bc-0ebd742d0d79bd5f3883.md) |
| Charges | Charges | [bc-813965e3665c8b53be80](../../../business-components/bc-813965e3665c8b53be80.md) |
| Invoice | Invoice | [bc-486d470ade846a71a268](../../../business-components/bc-486d470ade846a71a268.md), [bc-58d9698dd014ab423e8e](../../../business-components/bc-58d9698dd014ab423e8e.md) |
| LineItem | Line Item | [bc-08c5faaf30167bb67ecd](../../../business-components/bc-08c5faaf30167bb67ecd.md) |
| Price | Price | [bc-99b7d3f2b488df9c42a3](../../../business-components/bc-99b7d3f2b488df9c42a3.md) |
| Product | Product | [bc-86182b694045b095a4e3](../../../business-components/bc-86182b694045b095a4e3.md) |
