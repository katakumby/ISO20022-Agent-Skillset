---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / Transport"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Transport"
view_id: "src-000391/04-transport"
component_names: ["Charges", "Goods", "Incoterms", "Location", "Packaging", "Product", "ProductDelivery", "ShipmentDateRange", "Transport", "TransportByAir", "TransportByRail", "TransportByRoad", "TransportBySea"]
source_locations: [{"worksheet": "Transport", "cells": ["A30", "A31"], "pictures": [{"shape_id": 35876, "store_index": 7, "order": 1, "anchor": "A1:R28", "client_anchor": [2, 0, 0, 0, 0, 17, 150, 27, 245], "sha256": "cdda47032ef6635ee87413de4f0adda35503cd9d54969243738de11a1b012d9f"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "cdda47032ef6635ee87413de4f0adda35503cd9d54969243738de11a1b012d9f", "transcription_sha256": "0446caf4e787afe75cdf2823b2068c898a0f58e341061adb9c2a0743f859add0", "mermaid_sha256": "d2a9fab0f4c6833255cb64996a9bef3166add6aa7639aee84f3ef318c46a9db0", "nodes": 13, "edges": 15, "svg_sha256": "36d886df604fa2ca7ed0db72c54ac55dbb5f1fc4c46aa9af790ad42adc97786e", "observation": "Checked the four Transport subtypes, Goods inheritance and separate A8 and A9 location paths. The unresolved A5 multiplicity appears as a question mark. Labels crowd the Transport junction."}]
search_terms: "Commercial Trade / Transport"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / Transport

**src-000391** · `CommercialTrade.xls` · worksheet `Transport` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A30` — Goods need to be transported up to their final destination.
- `A31` — There are several ways to carry the goods: Road, Air, Rail or Sea

## Picture 1 — shape 35876 at A1:R28

Worksheet drawing order 1. PNG SHA-256 `cdda47032ef6635ee87413de4f0adda35503cd9d54969243738de11a1b012d9f`.

Components shown in the picture include Product, ProductDelivery, Charges, Goods, Transport, Incoterms, Packaging, ShipmentDateRange, TransportByAir, TransportByRoad, TransportByRail, TransportBySea, Location.

### Specializations

- **Goods** specializes **Product**.
- **TransportByAir** specializes **Transport**.
- **TransportByRoad** specializes **Transport**.
- **TransportByRail** specializes **Transport**.
- **TransportBySea** specializes **Transport**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Product` | `1` | `Product` | `ProductDelivery` | `1` | `Delivery` |
| A2 | `ProductDelivery` | `0..1` | `ProductDelivery` | `Transport` | `*` | `Routing` |
| A3 | `Goods` | `1..*` | `TransportedGoods` | `Transport` | `0..1` | `Transport` |
| A4 | `Packaging` | `1` | `Packaging` | `Transport` | `0..1` | `Transport` |
| A5 | `ShipmentDateRange` | `1` | `ShipmentDates` | `Transport` | `?` | `RelatedTransport` |
| A6 | `Transport` | `0..1` | `Transport` | `Charges` | `*` | `TransportCharges` |
| A7 | `Transport` | `0..1` | `Transport` | `Incoterms` | `1` | `Incoterms` |
| A8 | `Transport` | `0..1` | `DepartureTransportParameters` | `Location` | `1` | `PlaceOfDeparture` |
| A9 | `Transport` | `0..1` | `DestinationTransportParameters` | `Location` | `1` | `PlaceOfDestination` |
| A10 | `Incoterms` | `*` | `Incoterms` | `Location` | `1` | `Location` |

### Picture observations and limitations

- The Transport-side labels near Packaging and ShipmentDateRange overlap. Incoterms has a minus sign on the association with Transport.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Product"]
class C1["ProductDelivery"]
class C2["Charges"]
class C3["Goods"]
class C4["Transport"]
class C5["Incoterms"]
class C6["Packaging"]
class C7["ShipmentDateRange"]
class C8["TransportByAir"]
class C9["TransportByRoad"]
class C10["TransportByRail"]
class C11["TransportBySea"]
class C12["Location"]
C0 <|-- C3
C4 <|-- C8
C4 <|-- C9
C4 <|-- C10
C4 <|-- C11
C0 "1" -- "1" C1 : A1
C1 "0..1" -- "*" C4 : A2
C3 "1..*" -- "0..1" C4 : A3
C6 "1" -- "0..1" C4 : A4
C7 "1" -- "?" C4 : A5
C4 "0..1" -- "*" C2 : A6
C4 "0..1" -- "1" C5 : A7
C4 "0..1" -- "1" C12 : A8
C4 "0..1" -- "1" C12 : A9
C5 "*" -- "1" C12 : A10
```

### Render comparison

Checked the four Transport subtypes, Goods inheritance and separate A8 and A9 location paths. The unresolved A5 multiplicity appears as a question mark. Labels crowd the Transport junction.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Charges | Charges | [bc-813965e3665c8b53be80](../../../business-components/bc-813965e3665c8b53be80.md) |
| Goods | Goods | [bc-f14c7702006fe178c371](../../../business-components/bc-f14c7702006fe178c371.md) |
| Incoterms | Incoterms | [bc-e21f4f3c2e5c5bcffb88](../../../business-components/bc-e21f4f3c2e5c5bcffb88.md) |
| Location | Location | [bc-a24370bfeb7c7f46ec61](../../../business-components/bc-a24370bfeb7c7f46ec61.md) |
| Packaging | Packaging | [bc-4cbfebacfb7c7d4bfb7d](../../../business-components/bc-4cbfebacfb7c7d4bfb7d.md) |
| Product | Product | [bc-86182b694045b095a4e3](../../../business-components/bc-86182b694045b095a4e3.md) |
| ProductDelivery | Product Delivery | [bc-6220ee03b66332d3348e](../../../business-components/bc-6220ee03b66332d3348e.md) |
| ShipmentDateRange | Shipment Date Range | [bc-564d13ae8d7206ab68ba](../../../business-components/bc-564d13ae8d7206ab68ba.md) |
| Transport | Transport | [bc-688fe4c5720a7a6ae444](../../../business-components/bc-688fe4c5720a7a6ae444.md) |
| TransportByAir | Transport By Air | [bc-54f5fd3e30ff23087150](../../../business-components/bc-54f5fd3e30ff23087150.md) |
| TransportByRail | Transport By Rail | [bc-12d14c4757986a8ee4df](../../../business-components/bc-12d14c4757986a8ee4df.md) |
| TransportByRoad | Transport By Road | [bc-f064d547b2dddc55c124](../../../business-components/bc-f064d547b2dddc55c124.md) |
| TransportBySea | Transport By Sea | [bc-364a2d9f1c2820024702](../../../business-components/bc-364a2d9f1c2820024702.md) |
