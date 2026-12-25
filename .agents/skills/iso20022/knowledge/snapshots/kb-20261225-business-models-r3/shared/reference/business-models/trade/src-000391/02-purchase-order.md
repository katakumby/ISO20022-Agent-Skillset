---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / PurchaseOrder"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "PurchaseOrder"
view_id: "src-000391/02-purchase-order"
component_names: ["CommercialTrade", "Country", "Goods", "Price", "Product", "ProductCategory", "ProductCharacteristics", "ProductIdentification", "ProductQuantity", "PurchaseOrder", "Service", "Tolerance"]
source_locations: [{"worksheet": "PurchaseOrder", "cells": ["A24", "A25"], "pictures": [{"shape_id": 31780, "store_index": 5, "order": 1, "anchor": "A1:U24", "client_anchor": [2, 0, 0, 0, 0, 20, 787, 23, 43], "sha256": "c25cad1449927c686ff8d4c3fc0912f8280179d9e04cd0644a0292d2ea9e0273"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "c25cad1449927c686ff8d4c3fc0912f8280179d9e04cd0644a0292d2ea9e0273", "transcription_sha256": "9040370906b6a2c949cce23e3d86266a29e8bc59ca318874b9af009a3f160b39", "mermaid_sha256": "7ae854f8290bae30086f3ba49bbde9ab648e9eb0882321b3d73faa38e62e7eb1", "nodes": 12, "edges": 14, "svg_sha256": "a48fb34b69e1d93bee69838e4fa9bc4ce2df35161faa1cc0e312fc318f0dba9a", "observation": "Verified Goods and Service triangles point to Product and A3–A5 remain distinct price links. Multiplicities crowd the Product and Price junctions. Use the association table for individual ends."}]
search_terms: "Commercial Trade / Purchase Order"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / PurchaseOrder

**src-000391** · `CommercialTrade.xls` · worksheet `PurchaseOrder` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A24` — A purchase order contains the description and the quantity of a product which can be goods or services.
- `A25` — Once the purchase order is confirmed by the selling side, it leads to a trade.

## Picture 1 — shape 31780 at A1:U24

Worksheet drawing order 1. PNG SHA-256 `c25cad1449927c686ff8d4c3fc0912f8280179d9e04cd0644a0292d2ea9e0273`.

Components shown in the picture include Price, ProductCharacteristics, PurchaseOrder, CommercialTrade, Country, Tolerance, Product, ProductIdentification, ProductQuantity, Goods, Service, ProductCategory.

### Specializations

- **Goods** specializes **Product**.
- **Service** specializes **Product**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Price` | `0..1` | `Price` | `Tolerance` | `1` | `PriceTolerance` |
| A2 | `Tolerance` | `1` | `QuantityTolerance` | `ProductQuantity` | `0..1` | `Quantity` |
| A3 | `Price` | `*` | `UnitPrice` | `Product` | `0..1` | `UnitPriceProduct` |
| A4 | `Price` | `0..1` | `GrossPrice` | `Product` | `0..1` | `GrossPriceProduct` |
| A5 | `Price` | `0..1` | `NetPrice` | `Product` | `0..1` | `NetPriceProduct` |
| A6 | `ProductCharacteristics` | `*` | `Characteristics` | `Product` | `0..1` | `Product` |
| A7 | `PurchaseOrder` | `*` | `PurchaseOrder` | `Product` | `1..*` | `Product` |
| A8 | `PurchaseOrder` | `0..1` | `PurchaseOrder` | `CommercialTrade` | `-` | `ResultingCommercialTrade` |
| A9 | `Product` | `*` | `ProducedProducts` | `Country` | `1` | `Origin` |
| A10 | `Product` | `0..1` | `Product` | `ProductIdentification` | `*` | `ProductIdentification` |
| A11 | `Product` | `0..1` | `Product` | `ProductCategory` | `*` | `ProductCategory` |
| A12 | `ProductQuantity` | `*` | `Quantity` | `Product` | `*` | `Product` |

### Picture observations and limitations

- UnitPrice, GrossPrice and NetPrice are separate associations. QuantityTolerance has a minus sign. Country shows package DICO_BusinessComponentsDataTypes. The package captions for Tolerance and ProductQuantity are truncated.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Price"]
class C1["ProductCharacteristics"]
class C2["PurchaseOrder"]
class C3["CommercialTrade"]
class C4["Country"]
class C5["Tolerance"]
class C6["Product"]
class C7["ProductIdentification"]
class C8["ProductQuantity"]
class C9["Goods"]
class C10["Service"]
class C11["ProductCategory"]
C6 <|-- C9
C6 <|-- C10
C0 "0..1" -- "1" C5 : A1
C5 "1" -- "0..1" C8 : A2
C0 "*" -- "0..1" C6 : A3
C0 "0..1" -- "0..1" C6 : A4
C0 "0..1" -- "0..1" C6 : A5
C1 "*" -- "0..1" C6 : A6
C2 "*" -- "1..*" C6 : A7
C2 "0..1" -- C3 : A8
C6 "*" -- "1" C4 : A9
C6 "0..1" -- "*" C7 : A10
C6 "0..1" -- "*" C11 : A11
C8 "*" -- "*" C6 : A12
```

### Render comparison

Verified Goods and Service triangles point to Product and A3–A5 remain distinct price links. Multiplicities crowd the Product and Price junctions. Use the association table for individual ends.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CommercialTrade | Commercial Trade | [bc-e2fa25cc2885e32f71d4](../../../business-components/bc-e2fa25cc2885e32f71d4.md) |
| Country | Country | [bc-c919e6aa7e814d1b3308](../../../business-components/bc-c919e6aa7e814d1b3308.md) |
| Goods | Goods | [bc-f14c7702006fe178c371](../../../business-components/bc-f14c7702006fe178c371.md) |
| Price | Price | [bc-99b7d3f2b488df9c42a3](../../../business-components/bc-99b7d3f2b488df9c42a3.md) |
| Product | Product | [bc-86182b694045b095a4e3](../../../business-components/bc-86182b694045b095a4e3.md) |
| ProductCategory | Product Category | [bc-13a52ac59899d74bf778](../../../business-components/bc-13a52ac59899d74bf778.md) |
| ProductCharacteristics | Product Characteristics | [bc-ffc6394b24ecfb84700d](../../../business-components/bc-ffc6394b24ecfb84700d.md) |
| ProductIdentification | Product Identification | [bc-c286262861a66535fbdb](../../../business-components/bc-c286262861a66535fbdb.md) |
| ProductQuantity | Product Quantity | [bc-3e7f06eb80c28bb3545a](../../../business-components/bc-3e7f06eb80c28bb3545a.md) |
| PurchaseOrder | Purchase Order | [bc-5485c654070c48a5ff67](../../../business-components/bc-5485c654070c48a5ff67.md) |
| Service | Service | [bc-526688fe38e9acb482b4](../../../business-components/bc-526688fe38e9acb482b4.md) |
| Tolerance | Tolerance | [bc-711fde424d6c22c49160](../../../business-components/bc-711fde424d6c22c49160.md) |
