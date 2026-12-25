---
template: false
document_kind: "business-model-view"
title: "Treasury / FX Post Trade Capture"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "FX Post Trade Capture"
view_id: "src-000383/08-fx-post-trade-capture"
component_names: ["Account", "AccountIdentification", "CurrencyExchange", "DateTimePeriod", "ForeignExchangeTrade", "RateAndAmount", "SecuritiesOrder", "SecuritiesOrderStatus", "SecuritiesPricing", "SecuritiesQuantity", "SecuritiesTrade", "SecuritiesTradeIdentification", "SecuritiesTradeStatus", "Settlement", "Trade", "TradeIdentification", "TradePartyRole", "TreasuryTrade", "TreasuryTradeSettlementStatus", "YieldCalculation"]
source_locations: [{"worksheet": "FX Post Trade Capture", "cells": [], "pictures": [{"shape_id": 27653, "store_index": 11, "order": 1, "anchor": "A1:AM37", "client_anchor": [2, 0, 0, 0, 0, 38, 595, 36, 77], "sha256": "5d46670d867e1a4fded47b6413da560083c8437146403114c458ae0aca46f8a6"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "5d46670d867e1a4fded47b6413da560083c8437146403114c458ae0aca46f8a6", "transcription_sha256": "31c2cad9a4518470cd097dde637951a7ac0a8210d96846199d4fd63c877c6849", "mermaid_sha256": "31cce23953371229bc87df3a5efb3ffe3071ec72e8e9a7593477aa094deec23a", "nodes": 20, "edges": 20, "svg_sha256": "efaf38399db7c47f29fb3cc670cde5b4027b262e37dee3444aed9d4e24da003c", "observation": "Checked YieldCalculation inputs, order and status branches, SecuritiesTradeIdentification inheritance, and CurrencyExchange links to Account and ForeignExchangeTrade. The source omits multiplicities."}]
search_terms: "Treasury / FX Post Trade Capture"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / FX Post Trade Capture

**src-000383** · `Treasury.xls` · worksheet `FX Post Trade Capture` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 27653 at A1:AM37

Worksheet drawing order 1. PNG SHA-256 `5d46670d867e1a4fded47b6413da560083c8437146403114c458ae0aca46f8a6`.

Components shown in the picture include RateAndAmount, DateTimePeriod, TradePartyRole, Account, AccountIdentification, YieldCalculation, SecuritiesQuantity, TradeIdentification, Trade, Settlement, SecuritiesPricing, SecuritiesTrade, SecuritiesTradeIdentification, TreasuryTrade, TreasuryTradeSettlementStatus, SecuritiesTradeStatus, SecuritiesOrder, ForeignExchangeTrade, CurrencyExchange, SecuritiesOrderStatus.

### Specializations

- **SecuritiesTradeIdentification** specializes **TradeIdentification**.
- **TreasuryTrade** specializes **Trade**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `RateAndAmount` | `-` | `YieldRange` | `YieldCalculation` | `-` | `-` |
| A2 | `DateTimePeriod` | `-` | `ValuePeriod` | `YieldCalculation` | `-` | `-` |
| A3 | `YieldCalculation` | `-` | `-` | `SecuritiesPricing` | `-` | `RedemptionPrice` |
| A4 | `SecuritiesPricing` | `-` | `TradePrice` | `SecuritiesTrade` | `-` | `-` |
| A5 | `SecuritiesQuantity` | `-` | `TradeQuantity` | `SecuritiesTrade` | `-` | `-` |
| A6 | `SecuritiesTradeStatus` | `-` | `-` | `SecuritiesTrade` | `-` | `-` |
| A7 | `SecuritiesTrade` | `-` | `OrderExecution` | `SecuritiesOrder` | `-` | `RelatedOrder` |
| A8 | `SecuritiesOrder` | `-` | `-` | `SecuritiesOrderStatus` | `-` | `-` |
| A9 | `SecuritiesTrade` | `-` | `IdentifiedTrade` | `SecuritiesTradeIdentification` | `-` | `-` |
| A10 | `TradeIdentification` | `-` | `-` | `Trade` | `-` | `-` |
| A11 | `Trade` | `-` | `-` | `TradePartyRole` | `-` | `-` |
| A12 | `Trade` | `-` | `-` | `Settlement` | `-` | `-` |
| A13 | `TradePartyRole` | `-` | `-` | `Account` | `-` | `-` |
| A14 | `Account` | `-` | `-` | `AccountIdentification` | `-` | `-` |
| A15 | `Account` | `-` | `ReportedAccount` | `CurrencyExchange` | `-` | `-` |
| A16 | `TreasuryTrade` | `-` | `-` | `TreasuryTradeSettlementStatus` | `-` | `-` |
| A17 | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `-` | `AgreedRate` |

### Picture observations and limitations

- The source omits multiplicities and marks YieldRange, ValuePeriod, IdentifiedTrade and ReportedAccount with minus signs. RateAndAmount and DateTimePeriod show package DICO_BusinessComponentsDataTypes.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["RateAndAmount"]
class C1["DateTimePeriod"]
class C2["TradePartyRole"]
class C3["Account"]
class C4["AccountIdentification"]
class C5["YieldCalculation"]
class C6["SecuritiesQuantity"]
class C7["TradeIdentification"]
class C8["Trade"]
class C9["Settlement"]
class C10["SecuritiesPricing"]
class C11["SecuritiesTrade"]
class C12["SecuritiesTradeIdentification"]
class C13["TreasuryTrade"]
class C14["TreasuryTradeSettlementStatus"]
class C15["SecuritiesTradeStatus"]
class C16["SecuritiesOrder"]
class C17["ForeignExchangeTrade"]
class C18["CurrencyExchange"]
class C19["SecuritiesOrderStatus"]
C7 <|-- C12
C8 <|-- C13
C13 <|-- C17
C0 -- C5 : A1
C1 -- C5 : A2
C5 -- C10 : A3
C10 -- C11 : A4
C6 -- C11 : A5
C15 -- C11 : A6
C11 -- C16 : A7
C16 -- C19 : A8
C11 -- C12 : A9
C7 -- C8 : A10
C8 -- C2 : A11
C8 -- C9 : A12
C2 -- C3 : A13
C3 -- C4 : A14
C3 -- C18 : A15
C13 -- C14 : A16
C17 -- C18 : A17
```

### Render comparison

Checked YieldCalculation inputs, order and status branches, SecuritiesTradeIdentification inheritance, and CurrencyExchange links to Account and ForeignExchangeTrade. The source omits multiplicities.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AccountIdentification | Account Identification | [bc-375f32f24d3fdc914d75](../../../business-components/bc-375f32f24d3fdc914d75.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| RateAndAmount | Rate And Amount | [bc-1540b151f91b59d6ca25](../../../business-components/bc-1540b151f91b59d6ca25.md) |
| SecuritiesOrder | Securities Order | [bc-c938575f0889cb96215f](../../../business-components/bc-c938575f0889cb96215f.md), [bc-e970e1551622c18cea65](../../../business-components/bc-e970e1551622c18cea65.md) |
| SecuritiesOrderStatus | Securities Order Status | [bc-da07523d8f20b93df9a5](../../../business-components/bc-da07523d8f20b93df9a5.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTradeIdentification | Securities Trade Identification | [bc-bd0cd42d14c188c2ad1a](../../../business-components/bc-bd0cd42d14c188c2ad1a.md) |
| SecuritiesTradeStatus | Securities Trade Status | [bc-5c133c4441f802345a48](../../../business-components/bc-5c133c4441f802345a48.md) |
| Settlement | Settlement | [bc-1ef4f3d8bd8495730563](../../../business-components/bc-1ef4f3d8bd8495730563.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeIdentification | Trade Identification | [bc-7491dbca16fb0c775ca1](../../../business-components/bc-7491dbca16fb0c775ca1.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
| TreasuryTradeSettlementStatus | Treasury Trade Settlement Status | [bc-ca51ace342e87ddf00d7](../../../business-components/bc-ca51ace342e87ddf00d7.md) |
| YieldCalculation | Yield Calculation | [bc-395aa2c32917fb07e66c](../../../business-components/bc-395aa2c32917fb07e66c.md) |
