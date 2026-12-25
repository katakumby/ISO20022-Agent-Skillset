---
template: false
document_kind: "business-model-view"
title: "Treasury / FXTrade"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "FXTrade"
view_id: "src-000383/05-fx-trade"
component_names: ["Agreement", "CurrencyExchange", "ForeignExchangeSwap", "ForeignExchangeTrade", "MasterAgreement", "PaymentObligation", "Trade", "TradeIdentification", "TreasuryTrade"]
source_locations: [{"worksheet": "FXTrade", "cells": ["A38", "A39", "A40"], "pictures": [{"shape_id": 17436, "store_index": 8, "order": 1, "anchor": "A1:Q32", "client_anchor": [2, 0, 0, 0, 0, 16, 336, 31, 26], "sha256": "9c9b780a63bac0d0d7816cd702f7c60aad244c1770fb26de1af4bef24ffa772d"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "9c9b780a63bac0d0d7816cd702f7c60aad244c1770fb26de1af4bef24ffa772d", "transcription_sha256": "b8af02cd5eb4351ee4a81770d44d7ab5918145ed856fb05ecef7decc4ea58ce0", "mermaid_sha256": "1c6c1964f6e9df50d5c20d004b581b81c71cfa38d5fec3851f8f931f34b636ee", "nodes": 9, "edges": 9, "svg_sha256": "aaa1f555d10d84cb30954d59d29205299edb2c2af266db44331994756c53f75c", "observation": "Checked MasterAgreement, the Trade hierarchy, A3 with two swap legs, and the distinct A4 payment and A5 currency associations. The A4 asterisk remains separate from the note about normal payments."}]
search_terms: "Treasury / FX Trade"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / FXTrade

**src-000383** · `Treasury.xls` · worksheet `FXTrade` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A38` — In this diagram, two types of treasury trades are included:
- `A39` — An FX trade which normally leads to 2 payments (1 for each party)
- `A40` — An FX swap which is considered here as two FX trades

## Picture 1 — shape 17436 at A1:Q32

Worksheet drawing order 1. PNG SHA-256 `9c9b780a63bac0d0d7816cd702f7c60aad244c1770fb26de1af4bef24ffa772d`.

Components shown in the picture include Agreement, MasterAgreement, Trade, TradeIdentification, TreasuryTrade, ForeignExchangeTrade, ForeignExchangeSwap, PaymentObligation, CurrencyExchange.

### Specializations

- **MasterAgreement** specializes **Agreement**.
- **TreasuryTrade** specializes **Trade**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.
- **ForeignExchangeSwap** specializes **TreasuryTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `MasterAgreement` | `0..1` | `GoverningDocument` | `Trade` | `*` | `GovernedTrades` |
| A2 | `Trade` | `0..1` | `Trade` | `TradeIdentification` | `*` | `TradeRelatedIdentifications` |
| A3 | `ForeignExchangeTrade` | `2` | `SwapLeg` | `ForeignExchangeSwap` | `0..1` | `RelatedSwap` |
| A4 | `ForeignExchangeTrade` | `0..1` | `ExchangeRateInformation` | `PaymentObligation` | `*` | `ResultingSettlement` |
| A5 | `ForeignExchangeTrade` | `0..1` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `1` | `AgreedRate` |

### Picture observations and limitations

- The Trade end of the TradeIdentification association has a minus sign. The number 2 appears at SwapLeg, while ResultingSettlement carries an asterisk.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Agreement"]
class C1["MasterAgreement"]
class C2["Trade"]
class C3["TradeIdentification"]
class C4["TreasuryTrade"]
class C5["ForeignExchangeTrade"]
class C6["ForeignExchangeSwap"]
class C7["PaymentObligation"]
class C8["CurrencyExchange"]
C0 <|-- C1
C2 <|-- C4
C4 <|-- C5
C4 <|-- C6
C1 "0..1" -- "*" C2 : A1
C2 "0..1" -- "*" C3 : A2
C5 "2" -- "0..1" C6 : A3
C5 "0..1" -- "*" C7 : A4
C5 "0..1" -- "1" C8 : A5
```

### Render comparison

Checked MasterAgreement, the Trade hierarchy, A3 with two swap legs, and the distinct A4 payment and A5 currency associations. The A4 asterisk remains separate from the note about normal payments.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Agreement | Agreement | [bc-ec362d290bd9bb2d6fcb](../../../business-components/bc-ec362d290bd9bb2d6fcb.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| ForeignExchangeSwap | Foreign Exchange Swap | [bc-366fd2588f43eceb8502](../../../business-components/bc-366fd2588f43eceb8502.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| MasterAgreement | Master Agreement | [bc-2e570acf6bb8dc3c0523](../../../business-components/bc-2e570acf6bb8dc3c0523.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeIdentification | Trade Identification | [bc-7491dbca16fb0c775ca1](../../../business-components/bc-7491dbca16fb0c775ca1.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
