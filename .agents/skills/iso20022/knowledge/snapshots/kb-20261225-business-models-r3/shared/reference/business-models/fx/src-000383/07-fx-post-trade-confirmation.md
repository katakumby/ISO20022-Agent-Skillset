---
template: false
document_kind: "business-model-view"
title: "Treasury / FX PostTrade Confirmation"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "FX PostTrade Confirmation"
view_id: "src-000383/07-fx-post-trade-confirmation"
component_names: ["Account", "AccountIdentification", "AccountPartyRole", "AccountStatus", "CurrencyExchange", "DateTimePeriod", "ForeignExchangeTrade", "GenericIdentification", "IdentificationIssuerRole", "InformationPartyRole", "Scheme", "SchemeOwner", "SecuritiesPricing", "SecuritiesQuantity", "SecuritiesSettlement", "SecuritiesTrade", "SecuritiesTradeExecution", "SecuritiesTradeIdentification", "Trade", "TradeIdentification", "TradePartyRole", "TreasuryTrade", "TreasuryTradePartyRole", "TreasuryTradeSettlementStatus"]
source_locations: [{"worksheet": "FX PostTrade Confirmation", "cells": [], "pictures": [{"shape_id": 26629, "store_index": 10, "order": 1, "anchor": "A1:AJ50", "client_anchor": [2, 0, 0, 0, 0, 35, 396, 49, 192], "sha256": "7ec3afa3bdad0170308fd7532f69ab1ddbf8a58a3f8130a1337173f19a0fa52f"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "7ec3afa3bdad0170308fd7532f69ab1ddbf8a58a3f8130a1337173f19a0fa52f", "transcription_sha256": "0a5a09194fcc3f985d4b424d1a461141bfc5d38cfdb2b5a7a16d9151f45b139b", "mermaid_sha256": "9fdf7d4b5b12a2be9c4917cc485f7f8ac06b922a0e5831427f161d62c4a0266f", "nodes": 24, "edges": 29, "svg_sha256": "709d762775771ad9385506ccdd055842ed7a5863d388ea4445072fb97a480010", "observation": "Traced TreasuryTrade and identification inheritance, A6–A7 at DateTimePeriod and the A20–A23 quantity and pricing branches. The detached AssessmentValidityPeriod role remains unresolved."}]
search_terms: "Treasury / FX Post Trade Confirmation"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / FX PostTrade Confirmation

**src-000383** · `Treasury.xls` · worksheet `FX PostTrade Confirmation` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 26629 at A1:AJ50

Worksheet drawing order 1. PNG SHA-256 `7ec3afa3bdad0170308fd7532f69ab1ddbf8a58a3f8130a1337173f19a0fa52f`.

Components shown in the picture include Trade, TradePartyRole, Account, AccountStatus, TreasuryTradePartyRole, Scheme, DateTimePeriod, AccountPartyRole, TradeIdentification, TreasuryTradeSettlementStatus, TreasuryTrade, InformationPartyRole, GenericIdentification, AccountIdentification, SecuritiesTradeIdentification, IdentificationIssuerRole, SchemeOwner, CurrencyExchange, ForeignExchangeTrade, SecuritiesSettlement, SecuritiesTradeExecution, SecuritiesTrade, SecuritiesQuantity, SecuritiesPricing.

### Specializations

- **TreasuryTrade** specializes **Trade**.
- **TreasuryTradePartyRole** specializes **TradePartyRole**.
- **SecuritiesTradeIdentification** specializes **TradeIdentification**.
- **IdentificationIssuerRole** specializes **InformationPartyRole**.
- **SchemeOwner** specializes **InformationPartyRole**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Trade` | `-` | `-` | `TradeIdentification` | `-` | `-` |
| A2 | `TradePartyRole` | `-` | `-` | `Account` | `-` | `-` |
| A3 | `Account` | `-` | `-` | `AccountStatus` | `-` | `-` |
| A4 | `Account` | `-` | `-` | `AccountPartyRole` | `-` | `-` |
| A5 | `Account` | `-` | `-` | `AccountIdentification` | `-` | `-` |
| A6 | `Account` | `-` | `-` | `DateTimePeriod` | `-` | `ReportedPeriod` |
| A7 | `Scheme` | `-` | `AssessmentValidityScheme` | `DateTimePeriod` | `-` | `?` |
| A8 | `Scheme` | `-` | `-` | `InformationPartyRole` | `-` | `-` |
| A9 | `Scheme` | `-` | `-` | `GenericIdentification` | `-` | `-` |
| A10 | `TreasuryTradePartyRole` | `-` | `-` | `TreasuryTrade` | `-` | `-` |
| A11 | `TreasuryTradeSettlementStatus` | `-` | `-` | `TreasuryTrade` | `-` | `-` |
| A12 | `TreasuryTrade` | `-` | `-` | `InformationPartyRole` | `-` | `-` |
| A13 | `InformationPartyRole` | `-` | `-` | `GenericIdentification` | `-` | `-` |
| A14 | `GenericIdentification` | `-` | `-` | `AccountIdentification` | `-` | `-` |
| A15 | `CurrencyExchange` | `-` | `AgreedRate` | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForForeignExchangeTrade` |
| A16 | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForSecuritiesSettlement` | `SecuritiesSettlement` | `-` | `-` |
| A17 | `SecuritiesSettlement` | `-` | `-` | `SecuritiesTradeExecution` | `-` | `-` |
| A18 | `SecuritiesTradeExecution` | `-` | `TradingExecution` | `SecuritiesTrade` | `-` | `RelatedTrade` |
| A19 | `SecuritiesTrade` | `-` | `-` | `SecuritiesTradeIdentification` | `-` | `-` |
| A20 | `SecuritiesTradeExecution` | `-` | `-` | `SecuritiesQuantity` | `-` | `ExecutedTradeQuantity` |
| A21 | `SecuritiesTradeExecution` | `-` | `-` | `SecuritiesPricing` | `-` | `DealPrice` |
| A22 | `SecuritiesTrade` | `-` | `-` | `SecuritiesQuantity` | `-` | `TradeQuantity` |
| A23 | `SecuritiesTrade` | `-` | `-` | `SecuritiesPricing` | `-` | `TradePrice` |

### Picture observations and limitations

- No multiplicities are shown. The detached minus-prefixed AssessmentValidityPeriod label above DateTimePeriod has unclear placement. The DealPrice label has a minus sign. CurrencyExchangeForSecuritiesSettlement is offset below ForeignExchangeTrade.
- Scheme, DateTimePeriod and GenericIdentification show package DICO_BusinessComponentsDataTypes. The other boxes show DICO_BusinessComponents.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Trade"]
class C1["TradePartyRole"]
class C2["Account"]
class C3["AccountStatus"]
class C4["TreasuryTradePartyRole"]
class C5["Scheme"]
class C6["DateTimePeriod"]
class C7["AccountPartyRole"]
class C8["TradeIdentification"]
class C9["TreasuryTradeSettlementStatus"]
class C10["TreasuryTrade"]
class C11["InformationPartyRole"]
class C12["GenericIdentification"]
class C13["AccountIdentification"]
class C14["SecuritiesTradeIdentification"]
class C15["IdentificationIssuerRole"]
class C16["SchemeOwner"]
class C17["CurrencyExchange"]
class C18["ForeignExchangeTrade"]
class C19["SecuritiesSettlement"]
class C20["SecuritiesTradeExecution"]
class C21["SecuritiesTrade"]
class C22["SecuritiesQuantity"]
class C23["SecuritiesPricing"]
C0 <|-- C10
C1 <|-- C4
C8 <|-- C14
C11 <|-- C15
C11 <|-- C16
C10 <|-- C18
C0 -- C8 : A1
C1 -- C2 : A2
C2 -- C3 : A3
C2 -- C7 : A4
C2 -- C13 : A5
C2 -- C6 : A6
C5 -- C6 : A7
C5 -- C11 : A8
C5 -- C12 : A9
C4 -- C10 : A10
C9 -- C10 : A11
C10 -- C11 : A12
C11 -- C12 : A13
C12 -- C13 : A14
C17 -- C18 : A15
C18 -- C19 : A16
C19 -- C20 : A17
C20 -- C21 : A18
C21 -- C14 : A19
C20 -- C22 : A20
C20 -- C23 : A21
C21 -- C22 : A22
C21 -- C23 : A23
```

### Render comparison

Traced TreasuryTrade and identification inheritance, A6–A7 at DateTimePeriod and the A20–A23 quantity and pricing branches. The detached AssessmentValidityPeriod role remains unresolved.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AccountIdentification | Account Identification | [bc-375f32f24d3fdc914d75](../../../business-components/bc-375f32f24d3fdc914d75.md) |
| AccountPartyRole | Account Party Role | [bc-f77adea4d77cfc2842af](../../../business-components/bc-f77adea4d77cfc2842af.md) |
| AccountStatus | Account Status | [bc-99d173f89523dc45a805](../../../business-components/bc-99d173f89523dc45a805.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| GenericIdentification | Generic Identification | [bc-52a5f70d1af9b4453d6c](../../../business-components/bc-52a5f70d1af9b4453d6c.md) |
| IdentificationIssuerRole | Identification Issuer Role | [bc-39fefaf2c9ea001ef530](../../../business-components/bc-39fefaf2c9ea001ef530.md) |
| InformationPartyRole | Information Party Role | [bc-752211ae868d193b210d](../../../business-components/bc-752211ae868d193b210d.md) |
| Scheme | Scheme | [bc-d1f693e80748689f9def](../../../business-components/bc-d1f693e80748689f9def.md) |
| SchemeOwner | Scheme Owner | [bc-9d8257e50da7ca9e7eed](../../../business-components/bc-9d8257e50da7ca9e7eed.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
| SecuritiesSettlement | Securities Settlement | [bc-18ee94584decdbdc6961](../../../business-components/bc-18ee94584decdbdc6961.md), [bc-1944a7a14593dde46384](../../../business-components/bc-1944a7a14593dde46384.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTradeExecution | Securities Trade Execution | [bc-854b1f66f9a7836895cf](../../../business-components/bc-854b1f66f9a7836895cf.md) |
| SecuritiesTradeIdentification | Securities Trade Identification | [bc-bd0cd42d14c188c2ad1a](../../../business-components/bc-bd0cd42d14c188c2ad1a.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeIdentification | Trade Identification | [bc-7491dbca16fb0c775ca1](../../../business-components/bc-7491dbca16fb0c775ca1.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
| TreasuryTradePartyRole | Treasury Trade Party Role | [bc-2a92af2c06f132631796](../../../business-components/bc-2a92af2c06f132631796.md) |
| TreasuryTradeSettlementStatus | Treasury Trade Settlement Status | [bc-ca51ace342e87ddf00d7](../../../business-components/bc-ca51ace342e87ddf00d7.md) |
