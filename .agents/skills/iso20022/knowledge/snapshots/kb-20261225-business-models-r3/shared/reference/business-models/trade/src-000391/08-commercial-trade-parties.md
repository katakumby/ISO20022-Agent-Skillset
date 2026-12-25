---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / CommercialTradeParties"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "CommercialTradeParties"
view_id: "src-000391/08-commercial-trade-parties"
component_names: ["BillTo", "BuyerBank", "BuyerRole", "Carrier", "CarrierAgent", "CommercialTrade", "CommercialTradePartyRole", "Consignee", "Consignor", "FinancingRequestorRole", "FirstAgentRole", "GoodsPartyRole", "IntermediateAgentRole", "InvoiceFinancingPartyRole", "InvoicePartyRole", "Manufacturer", "MatchingSystem", "ObligorBank", "RecipientBank", "Role", "SellerBank", "SellerRole", "ShipFrom", "ShipTo", "SubmittingPartyRole", "System", "SystemPartyRole", "Trade", "TradePartyRole", "TransportPartyRole"]
source_locations: [{"worksheet": "CommercialTradeParties", "cells": [], "pictures": [{"shape_id": 41010, "store_index": 11, "order": 1, "anchor": "A1:AB38", "client_anchor": [2, 0, 0, 0, 0, 27, 350, 37, 11], "sha256": "4d42cb592af6e123f94a7971ea575eb3f57ce178215acc44efbfb7f3dda8fa11"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "4d42cb592af6e123f94a7971ea575eb3f57ce178215acc44efbfb7f3dda8fa11", "transcription_sha256": "5b7cf1c92be3a392350c9a529a86634cc93944d6cb44b5ae1dcd9a651aa987a8", "mermaid_sha256": "1a185ffaebc832a39a752763716fd127b863b34576f7cb89d9e679c4d64d20d2", "nodes": 30, "edges": 30, "svg_sha256": "200f4ebc3ff516546700a63e502b6d0e67d2223172b4514c78808dcc9b4caca8", "observation": "Traced the five Role branches, transport subtypes, CommercialTradePartyRole children and MatchingSystem parent. Several arrowheads converge tightly. The displaced PartyRole label on A3 remains uncertain."}]
search_terms: "Commercial Trade / Commercial Trade Parties"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / CommercialTradeParties

**src-000391** · `CommercialTrade.xls` · worksheet `CommercialTradeParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 41010 at A1:AB38

Worksheet drawing order 1. PNG SHA-256 `4d42cb592af6e123f94a7971ea575eb3f57ce178215acc44efbfb7f3dda8fa11`.

Components shown in the picture include Role, InvoicePartyRole, GoodsPartyRole, TransportPartyRole, SystemPartyRole, TradePartyRole, Trade, InvoiceFinancingPartyRole, Manufacturer, Consignee, CarrierAgent, SubmittingPartyRole, System, FinancingRequestorRole, FirstAgentRole, IntermediateAgentRole, Carrier, Consignor, MatchingSystem, SellerRole, SellerBank, CommercialTradePartyRole, BuyerBank, BuyerRole, CommercialTrade, ShipFrom, ObligorBank, RecipientBank, ShipTo, BillTo.

### Specializations

- **InvoicePartyRole** specializes **Role**.
- **GoodsPartyRole** specializes **Role**.
- **TransportPartyRole** specializes **Role**.
- **SystemPartyRole** specializes **Role**.
- **TradePartyRole** specializes **Role**.
- **InvoiceFinancingPartyRole** specializes **InvoicePartyRole**.
- **Manufacturer** specializes **GoodsPartyRole**.
- **Consignee** specializes **TransportPartyRole**.
- **CarrierAgent** specializes **TransportPartyRole**.
- **Carrier** specializes **TransportPartyRole**.
- **Consignor** specializes **TransportPartyRole**.
- **SubmittingPartyRole** specializes **SystemPartyRole**.
- **FinancingRequestorRole** specializes **InvoiceFinancingPartyRole**.
- **FirstAgentRole** specializes **InvoiceFinancingPartyRole**.
- **IntermediateAgentRole** specializes **InvoiceFinancingPartyRole**.
- **MatchingSystem** specializes **System**.
- **SellerRole** specializes **TradePartyRole**.
- **SellerBank** specializes **TradePartyRole**.
- **CommercialTradePartyRole** specializes **TradePartyRole**.
- **BuyerBank** specializes **TradePartyRole**.
- **BuyerRole** specializes **TradePartyRole**.
- **ShipFrom** specializes **CommercialTradePartyRole**.
- **ObligorBank** specializes **CommercialTradePartyRole**.
- **RecipientBank** specializes **CommercialTradePartyRole**.
- **ShipTo** specializes **CommercialTradePartyRole**.
- **BillTo** specializes **CommercialTradePartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `TradePartyRole` | `1` | `TradePartyRole` | `Trade` | `*` | `Trade` |
| A2 | `Trade` | `1` | `Trade` | `System` | `1` | `System` |
| A3 | `SystemPartyRole` | `*` | `PartyRole` | `System` | `1..*` | `RelatedSystem` |
| A4 | `CommercialTrade` | `-` | `CommercialTrade` | `CommercialTradePartyRole` | `-` | `PartyRole` |

### Picture observations and limitations

- The PartyRole label for SystemPartyRole is offset above the upper hierarchy, with an asterisk near TradePartyRole. Confirm this placement before relying on the endpoint. TradePartyRole and both ends of the Trade to System association have minus signs. Several transport package captions are truncated.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Role"]
class C1["InvoicePartyRole"]
class C2["GoodsPartyRole"]
class C3["TransportPartyRole"]
class C4["SystemPartyRole"]
class C5["TradePartyRole"]
class C6["Trade"]
class C7["InvoiceFinancingPartyRole"]
class C8["Manufacturer"]
class C9["Consignee"]
class C10["CarrierAgent"]
class C11["SubmittingPartyRole"]
class C12["System"]
class C13["FinancingRequestorRole"]
class C14["FirstAgentRole"]
class C15["IntermediateAgentRole"]
class C16["Carrier"]
class C17["Consignor"]
class C18["MatchingSystem"]
class C19["SellerRole"]
class C20["SellerBank"]
class C21["CommercialTradePartyRole"]
class C22["BuyerBank"]
class C23["BuyerRole"]
class C24["CommercialTrade"]
class C25["ShipFrom"]
class C26["ObligorBank"]
class C27["RecipientBank"]
class C28["ShipTo"]
class C29["BillTo"]
C0 <|-- C1
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
C0 <|-- C5
C1 <|-- C7
C2 <|-- C8
C3 <|-- C9
C3 <|-- C10
C3 <|-- C16
C3 <|-- C17
C4 <|-- C11
C7 <|-- C13
C7 <|-- C14
C7 <|-- C15
C12 <|-- C18
C5 <|-- C19
C5 <|-- C20
C5 <|-- C21
C5 <|-- C22
C5 <|-- C23
C21 <|-- C25
C21 <|-- C26
C21 <|-- C27
C21 <|-- C28
C21 <|-- C29
C5 "1" -- "*" C6 : A1
C6 "1" -- "1" C12 : A2
C4 "*" -- "1..*" C12 : A3
C24 -- C21 : A4
```

### Render comparison

Traced the five Role branches, transport subtypes, CommercialTradePartyRole children and MatchingSystem parent. Several arrowheads converge tightly. The displaced PartyRole label on A3 remains uncertain.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BillTo | Bill To | [bc-32f10dce4a30bf160ad4](../../../business-components/bc-32f10dce4a30bf160ad4.md) |
| BuyerBank | Buyer Bank | [bc-b70cf4eb1d2d358a46f1](../../../business-components/bc-b70cf4eb1d2d358a46f1.md) |
| BuyerRole | Buyer Role | [bc-8659e61482c75ca2ca07](../../../business-components/bc-8659e61482c75ca2ca07.md) |
| Carrier | Carrier | [bc-6da991654a7c07ce972d](../../../business-components/bc-6da991654a7c07ce972d.md) |
| CarrierAgent | Carrier Agent | [bc-fe2c99a94b2492905ef6](../../../business-components/bc-fe2c99a94b2492905ef6.md) |
| CommercialTrade | Commercial Trade | [bc-e2fa25cc2885e32f71d4](../../../business-components/bc-e2fa25cc2885e32f71d4.md) |
| CommercialTradePartyRole | Commercial Trade Party Role | [bc-4cb85948e8ddd04cd02f](../../../business-components/bc-4cb85948e8ddd04cd02f.md) |
| Consignee | Consignee | [bc-7a84647a607ccfe4335b](../../../business-components/bc-7a84647a607ccfe4335b.md) |
| Consignor | Consignor | [bc-ade14a55e33f803f312c](../../../business-components/bc-ade14a55e33f803f312c.md) |
| FinancingRequestorRole | Financing Requestor Role | [bc-34bcead0218b53cdded0](../../../business-components/bc-34bcead0218b53cdded0.md) |
| FirstAgentRole | First Agent Role | [bc-6b6cc2a0f75c7a349b7f](../../../business-components/bc-6b6cc2a0f75c7a349b7f.md) |
| GoodsPartyRole | Goods Party Role | [bc-fe9d6e7e10f715e192aa](../../../business-components/bc-fe9d6e7e10f715e192aa.md) |
| IntermediateAgentRole | Intermediate Agent Role | [bc-544c5b23c16b32afa84b](../../../business-components/bc-544c5b23c16b32afa84b.md) |
| InvoiceFinancingPartyRole | Invoice Financing Party Role | [bc-18641559c13bb0bb716c](../../../business-components/bc-18641559c13bb0bb716c.md) |
| InvoicePartyRole | Invoice Party Role | [bc-f4156c7175ec1e5bc140](../../../business-components/bc-f4156c7175ec1e5bc140.md) |
| Manufacturer | Manufacturer | [bc-ad14681ba7a74fa4dbed](../../../business-components/bc-ad14681ba7a74fa4dbed.md) |
| MatchingSystem | Matching System | [bc-617b61e2df6c967f7b71](../../../business-components/bc-617b61e2df6c967f7b71.md) |
| ObligorBank | Obligor Bank | [bc-48b82e738e14d60a4770](../../../business-components/bc-48b82e738e14d60a4770.md) |
| RecipientBank | Recipient Bank | [bc-99eb4892ec7f56dc3722](../../../business-components/bc-99eb4892ec7f56dc3722.md) |
| Role | Role | [bc-24d2c7b28ac86769b1c4](../../../business-components/bc-24d2c7b28ac86769b1c4.md) |
| SellerBank | Seller Bank | [bc-66721204bac1b17f0d39](../../../business-components/bc-66721204bac1b17f0d39.md) |
| SellerRole | Seller Role | [bc-7ec22f16a237b055e43e](../../../business-components/bc-7ec22f16a237b055e43e.md) |
| ShipFrom | Ship From | [bc-532243e6ded7d3a74ede](../../../business-components/bc-532243e6ded7d3a74ede.md) |
| ShipTo | Ship To | [bc-3eac30768d8dc3e8da71](../../../business-components/bc-3eac30768d8dc3e8da71.md) |
| SubmittingPartyRole | Submitting Party Role | [bc-75bf4e8c9e3d2ced2947](../../../business-components/bc-75bf4e8c9e3d2ced2947.md) |
| System | System | [bc-f68b7e24501e8aa531fa](../../../business-components/bc-f68b7e24501e8aa531fa.md) |
| SystemPartyRole | System Party Role | [bc-2ae3edd86aaf19e171cd](../../../business-components/bc-2ae3edd86aaf19e171cd.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TransportPartyRole | Transport Party Role | [bc-36b82e7f06782c7bcda0](../../../business-components/bc-36b82e7f06782c7bcda0.md) |
