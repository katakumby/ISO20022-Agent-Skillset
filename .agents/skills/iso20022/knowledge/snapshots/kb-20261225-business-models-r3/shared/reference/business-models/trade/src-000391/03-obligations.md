---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / Obligations"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Obligations"
view_id: "src-000391/03-obligations"
component_names: ["CommercialTrade", "CommercialTradeSettlement", "Obligation", "ObligationFulfilment", "Payment", "PaymentObligation", "Product", "ProductDelivery", "ProductDeliveryObligation", "PurchaseOrder", "Trade"]
source_locations: [{"worksheet": "Obligations", "cells": ["A35", "A36", "A37", "A38"], "pictures": [{"shape_id": 33828, "store_index": 6, "order": 1, "anchor": "A1:U35", "client_anchor": [2, 0, 0, 0, 0, 20, 387, 34, 21], "sha256": "661013fdf4d6ca06209083bd716b48060162b17f8105d4fc41cf8669a39f2ab8"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "661013fdf4d6ca06209083bd716b48060162b17f8105d4fc41cf8669a39f2ab8", "transcription_sha256": "e6db7733d11eb3f1673872e33cbe8691b5e7e56e2d6edeb695f90bc71a0baf7f", "mermaid_sha256": "0fd52c10c26212447ace4b201197a6afd0d08964fa42a3d82461fbd9de013522", "nodes": 11, "edges": 17, "svg_sha256": "5e31f09e072e8e6cacd4d86cda4810bea192c96103fb1230d056d9ef886c24f0", "observation": "Checked both pairs of obligation and fulfilment subtypes, A7 to ProductDelivery and A8 to Payment. Source note A36 appears to reverse the pairings. Source labels overlap at CommercialTrade."}]
search_terms: "Commercial Trade / Obligations"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / Obligations

**src-000391** · `CommercialTrade.xls` · worksheet `Obligations` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A35` — The CommercialTrade leads to a PaymentObligation and a ProductDeliveryObligation
- `A36` — These 2 obligations are offset respectively by a ProductDelivery and a Payment
- `A37` — The obligations are described as specialisation of a generic Obligation component
- `A38` — The fulfillments are described as specialisations of the generic ObligationFulfillment

## Picture 1 — shape 33828 at A1:U35

Worksheet drawing order 1. PNG SHA-256 `661013fdf4d6ca06209083bd716b48060162b17f8105d4fc41cf8669a39f2ab8`.

Components shown in the picture include Trade, Obligation, ObligationFulfilment, CommercialTrade, CommercialTradeSettlement, PaymentObligation, ProductDeliveryObligation, ProductDelivery, Payment, PurchaseOrder, Product.

### Specializations

- **CommercialTrade** specializes **Trade**.
- **PaymentObligation** specializes **Obligation**.
- **ProductDeliveryObligation** specializes **Obligation**.
- **ProductDelivery** specializes **ObligationFulfilment**.
- **Payment** specializes **ObligationFulfilment**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Trade` | `1` | `Trade` | `Obligation` | `*` | `Obligation` |
| A2 | `Obligation` | `*` | `ObligationOffset` | `ObligationFulfilment` | `0..1` | `Offset` |
| A3 | `CommercialTrade` | `0..1` | `CommercialTrade` | `CommercialTradeSettlement` | `*` | `TradeSettlement` |
| A4 | `CommercialTrade` | `*` | `ResultingCommercialTrade` | `PurchaseOrder` | `0..1` | `PurchaseOrder` |
| A5 | `CommercialTrade` | `1` | `CommercialTrade` | `ProductDeliveryObligation` | `*` | `ProductDeliveryObligation` |
| A6 | `CommercialTrade` | `0..1` | `CommercialTrade` | `PaymentObligation` | `*` | `PaymentObligation` |
| A7 | `ProductDeliveryObligation` | `0..1` | `Obligation` | `ProductDelivery` | `*` | `ProductDeliveryOffset` |
| A8 | `PaymentObligation` | `*` | `PaymentObligation` | `Payment` | `*` | `PaymentOffset` |
| A9 | `CommercialTradeSettlement` | `0..1` | `TradeSettlement` | `ProductDelivery` | `*` | `ProductDelivery` |
| A10 | `CommercialTradeSettlement` | `*` | `TradeSettlement` | `Payment` | `*` | `Payment` |
| A11 | `ProductDelivery` | `1` | `Delivery` | `Product` | `1` | `Product` |
| A12 | `PurchaseOrder` | `*` | `PurchaseOrder` | `Product` | `1..*` | `Product` |

### Picture observations and limitations

- Labels overlap at CommercialTrade. Check the two obligation-end pairings against the artwork before relying on their exact multiplicities.
- The diagram links PaymentObligation with Payment and ProductDeliveryObligation with ProductDelivery. The order of the offsets in the accompanying note A36 appears reversed. The diagram spells the parent ObligationFulfilment with one l after fi.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Trade"]
class C1["Obligation"]
class C2["ObligationFulfilment"]
class C3["CommercialTrade"]
class C4["CommercialTradeSettlement"]
class C5["PaymentObligation"]
class C6["ProductDeliveryObligation"]
class C7["ProductDelivery"]
class C8["Payment"]
class C9["PurchaseOrder"]
class C10["Product"]
C0 <|-- C3
C1 <|-- C5
C1 <|-- C6
C2 <|-- C7
C2 <|-- C8
C0 "1" -- "*" C1 : A1
C1 "*" -- "0..1" C2 : A2
C3 "0..1" -- "*" C4 : A3
C3 "*" -- "0..1" C9 : A4
C3 "1" -- "*" C6 : A5
C3 "0..1" -- "*" C5 : A6
C6 "0..1" -- "*" C7 : A7
C5 "*" -- "*" C8 : A8
C4 "0..1" -- "*" C7 : A9
C4 "*" -- "*" C8 : A10
C7 "1" -- "1" C10 : A11
C9 "*" -- "1..*" C10 : A12
```

### Render comparison

Checked both pairs of obligation and fulfilment subtypes, A7 to ProductDelivery and A8 to Payment. Source note A36 appears to reverse the pairings. Source labels overlap at CommercialTrade.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CommercialTrade | Commercial Trade | [bc-e2fa25cc2885e32f71d4](../../../business-components/bc-e2fa25cc2885e32f71d4.md) |
| CommercialTradeSettlement | Commercial Trade Settlement | [bc-f0b2f193dfa4f95cec2e](../../../business-components/bc-f0b2f193dfa4f95cec2e.md) |
| Obligation | Obligation | [bc-8199fdd0a00e229fc300](../../../business-components/bc-8199fdd0a00e229fc300.md), [bc-db778653a5979c2bc27a](../../../business-components/bc-db778653a5979c2bc27a.md) |
| ObligationFulfilment | Obligation Fulfilment | [bc-7f3fc59307f3e665e407](../../../business-components/bc-7f3fc59307f3e665e407.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| Product | Product | [bc-86182b694045b095a4e3](../../../business-components/bc-86182b694045b095a4e3.md) |
| ProductDelivery | Product Delivery | [bc-6220ee03b66332d3348e](../../../business-components/bc-6220ee03b66332d3348e.md) |
| ProductDeliveryObligation | Product Delivery Obligation | [bc-bb977adfe7bcd22d5e55](../../../business-components/bc-bb977adfe7bcd22d5e55.md) |
| PurchaseOrder | Purchase Order | [bc-5485c654070c48a5ff67](../../../business-components/bc-5485c654070c48a5ff67.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
