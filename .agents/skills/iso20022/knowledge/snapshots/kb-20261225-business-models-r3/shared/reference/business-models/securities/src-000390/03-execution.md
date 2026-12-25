---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / Execution"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Execution"
view_id: "src-000390/03-execution"
component_names: ["CurrencyExchange", "ForeignExchangeTrade", "Market", "Payment", "PaymentObligation", "SafekeepingPlace", "SecuritiesDeliveryObligation", "SecuritiesPricing", "SecuritiesSettlement", "SecuritiesTrade", "SecuritiesTradeExecution", "Trade", "TradingMarket"]
source_locations: [{"worksheet": "Execution", "cells": ["A40"], "pictures": [{"shape_id": 50217, "store_index": 6, "order": 1, "anchor": "A1:U39", "client_anchor": [2, 0, 0, 0, 0, 20, 720, 38, 230], "sha256": "436e3a01517d598a8df1536841c7f06b55a4370e8929422f9939a1f97f3e9c69"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "436e3a01517d598a8df1536841c7f06b55a4370e8929422f9939a1f97f3e9c69", "transcription_sha256": "6142c36f742617b2932696fdd9b2a37164dd32f1ca1e3411ba3826a92af3afc1", "mermaid_sha256": "f0a5d930d9f142de256b8dd0acfee78590402b1d0d8aa9881b2bfac4db989113", "nodes": 13, "edges": 14, "svg_sha256": "c44824cd6a75120895158828cd8194d4eab7bd23b7aeff681899138a54a1feb4", "observation": "Checked inheritance toward Trade and Market, and execution links to settlement and both obligations. A4 and A10 have uncertain multiplicities as recorded in the source transcription."}]
search_terms: "Settlement And Reconciliation / Execution"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / Execution

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `Execution` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A40` — This diagram shows the elements required for executing a trade.

## Picture 1 — shape 50217 at A1:U39

Worksheet drawing order 1. PNG SHA-256 `436e3a01517d598a8df1536841c7f06b55a4370e8929422f9939a1f97f3e9c69`.

Components shown in the picture include Trade, Market, SecuritiesTrade, TradingMarket, SecuritiesPricing, SecuritiesTradeExecution, PaymentObligation, ForeignExchangeTrade, SecuritiesDeliveryObligation, SecuritiesSettlement, SafekeepingPlace, Payment, CurrencyExchange.

### Specializations

- **SecuritiesTrade** specializes **Trade**.
- **TradingMarket** specializes **Market**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Trade` | `-` | `Trade` | `Market` | `-` | `Market` |
| A2 | `SecuritiesPricing` | `*` | `TradePrice` | `SecuritiesTrade` | `0..1` | `SecuritiesTrade` |
| A3 | `SecuritiesPricing` | `1` | `DealPrice` | `SecuritiesTradeExecution` | `0..1` | `SecuritiesTradeExecution` |
| A4 | `SecuritiesTrade` | `1` | `RelatedTrade` | `SecuritiesTradeExecution` | `?` | `TradingExecution` |
| A5 | `SecuritiesTradeExecution` | `1` | `SecuritiesTradeExecution` | `SecuritiesDeliveryObligation` | `*` | `SecuritiesDeliveryObligation` |
| A6 | `SecuritiesTradeExecution` | `1` | `SecuritiesTradeExecution` | `SecuritiesSettlement` | `*` | `SecuritiesSettlement` |
| A7 | `SecuritiesSettlement` | `1` | `SecuritiesSettlement` | `SafekeepingPlace` | `1` | `RequestedSafekeepingPlace` |
| A8 | `SecuritiesTradeExecution` | `1` | `ExecutedSecuritiesTrade` | `PaymentObligation` | `*` | `PaymentObligation` |
| A9 | `PaymentObligation` | `*` | `ResultingSettlement` | `ForeignExchangeTrade` | `0..1` | `ExchangeRateInformation` |
| A10 | `PaymentObligation` | `?` | `PaymentObligation` | `Payment` | `*` | `PaymentOffset` |
| A11 | `ForeignExchangeTrade` | `0..1` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `1` | `AgreedRate` |
| A12 | `CurrencyExchange` | `*` | `CurrencyExchange` | `Payment` | `1` | `RelatedPayment` |

### Picture observations and limitations

- The TradingExecution and PaymentObligation end markers overlap neighboring text.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Trade"]
class C1["Market"]
class C2["SecuritiesTrade"]
class C3["TradingMarket"]
class C4["SecuritiesPricing"]
class C5["SecuritiesTradeExecution"]
class C6["PaymentObligation"]
class C7["ForeignExchangeTrade"]
class C8["SecuritiesDeliveryObligation"]
class C9["SecuritiesSettlement"]
class C10["SafekeepingPlace"]
class C11["Payment"]
class C12["CurrencyExchange"]
C0 <|-- C2
C1 <|-- C3
C0 -- C1 : A1
C4 "*" -- "0..1" C2 : A2
C4 "1" -- "0..1" C5 : A3
C2 "1" -- "?" C5 : A4
C5 "1" -- "*" C8 : A5
C5 "1" -- "*" C9 : A6
C9 "1" -- "1" C10 : A7
C5 "1" -- "*" C6 : A8
C6 "*" -- "0..1" C7 : A9
C6 "?" -- "*" C11 : A10
C7 "0..1" -- "1" C12 : A11
C12 "*" -- "1" C11 : A12
```

### Render comparison

Checked inheritance toward Trade and Market, and execution links to settlement and both obligations. A4 and A10 have uncertain multiplicities as recorded in the source transcription.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| Market | Market | [bc-52f11ada74049ed3578f](../../../business-components/bc-52f11ada74049ed3578f.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| SafekeepingPlace | Safekeeping Place | [bc-894cef4becec0f8593f7](../../../business-components/bc-894cef4becec0f8593f7.md), [bc-d7537dec2f3ab540e9a6](../../../business-components/bc-d7537dec2f3ab540e9a6.md) |
| SecuritiesDeliveryObligation | Securities Delivery Obligation | [bc-4cc4908fe927e458115a](../../../business-components/bc-4cc4908fe927e458115a.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| SecuritiesSettlement | Securities Settlement | [bc-18ee94584decdbdc6961](../../../business-components/bc-18ee94584decdbdc6961.md), [bc-1944a7a14593dde46384](../../../business-components/bc-1944a7a14593dde46384.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTradeExecution | Securities Trade Execution | [bc-854b1f66f9a7836895cf](../../../business-components/bc-854b1f66f9a7836895cf.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradingMarket | Trading Market | [bc-e6d979e9ac91f3dfb08c](../../../business-components/bc-e6d979e9ac91f3dfb08c.md) |
