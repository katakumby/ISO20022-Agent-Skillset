---
template: false
document_kind: "business-model-view"
title: "Treasury / FX PostTrade"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "FX PostTrade"
view_id: "src-000383/06-fx-post-trade"
component_names: ["CashAccount", "CashBalance", "CashEntry", "ClearingBrokerIdentification", "CurrencyExchange", "FinancialTransaction", "FixingCondition", "ForeignExchangeTrade", "LiquidityManagementLimit", "Obligation", "Payment", "PaymentObligation", "PaymentPartyRole", "RegulatoryReport", "ReportingPartyRole", "Trade", "TradeIdentification", "TreasuryTrade"]
source_locations: [{"worksheet": "FX PostTrade", "cells": [], "pictures": [{"shape_id": 25606, "store_index": 9, "order": 1, "anchor": "A1:AF39", "client_anchor": [2, 0, 0, 0, 0, 31, 160, 38, 243], "sha256": "8fbac74779f1e4d3fd749cb334886c42c5039c85e55ccc48fc4d275f1d86125f"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "8fbac74779f1e4d3fd749cb334886c42c5039c85e55ccc48fc4d275f1d86125f", "transcription_sha256": "c77c2aa1ecd936b345942080c56f0c1f5d72bb3ea64899792e47bac5f221c645", "mermaid_sha256": "45b460e2eefc7c45373f9800391e002700f6cf72d410ca9cd1c663f012ea6502", "nodes": 18, "edges": 20, "svg_sha256": "1935735390735d6829b83f7a748ab35c95404b36dc2b7d872fbd4ccb21caefca", "observation": "Checked the Trade and Obligation generalizations, identification and reporting branches, CurrencyExchange links and the direct and party-mediated CashAccount connections. The source supplies no multiplicities."}]
search_terms: "Treasury / FX Post Trade"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / FX PostTrade

**src-000383** · `Treasury.xls` · worksheet `FX PostTrade` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 25606 at A1:AF39

Worksheet drawing order 1. PNG SHA-256 `8fbac74779f1e4d3fd749cb334886c42c5039c85e55ccc48fc4d275f1d86125f`.

Components shown in the picture include FinancialTransaction, Trade, TradeIdentification, ClearingBrokerIdentification, RegulatoryReport, ReportingPartyRole, Obligation, TreasuryTrade, LiquidityManagementLimit, FixingCondition, PaymentObligation, ForeignExchangeTrade, CurrencyExchange, CashEntry, Payment, PaymentPartyRole, CashAccount, CashBalance.

### Specializations

- **TreasuryTrade** specializes **Trade**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.
- **PaymentObligation** specializes **Obligation**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `FinancialTransaction` | `-` | `FinancialTransaction` | `Trade` | `-` | `Trade` |
| A2 | `Trade` | `-` | `Trade` | `TradeIdentification` | `-` | `TradeRelatedIdentifications` |
| A3 | `TradeIdentification` | `-` | `RelatedTradeIdentification` | `ClearingBrokerIdentification` | `-` | `ClearingBrokerIdentification` |
| A4 | `FinancialTransaction` | `-` | `ReportedTransaction` | `RegulatoryReport` | `-` | `RegulatoryReport` |
| A5 | `RegulatoryReport` | `-` | `RegulatoryReport` | `ReportingPartyRole` | `-` | `ReportingPartyRole` |
| A6 | `Trade` | `-` | `Trade` | `Obligation` | `-` | `Obligation` |
| A7 | `PaymentObligation` | `-` | `ResultingSettlement` | `ForeignExchangeTrade` | `-` | `ExchangeRateInformation` |
| A8 | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `-` | `AgreedRate` |
| A9 | `LiquidityManagementLimit` | `-` | `RelatedLimitManagement` | `CurrencyExchange` | `-` | `CurrencyExchange` |
| A10 | `FixingCondition` | `-` | `FixingConditions` | `CurrencyExchange` | `-` | `FixingRate` |
| A11 | `CurrencyExchange` | `-` | `CurrencyExchange` | `CashEntry` | `-` | `CurrencyExchangeForCashEntry` |
| A12 | `PaymentObligation` | `-` | `PaymentObligation` | `Payment` | `-` | `PaymentOffset` |
| A13 | `Payment` | `-` | `Payment` | `PaymentPartyRole` | `-` | `PartyRole` |
| A14 | `Payment` | `-` | `Payment` | `CashAccount` | `-` | `Account` |
| A15 | `PaymentPartyRole` | `-` | `PaymentPartyRole` | `CashAccount` | `-` | `CashAccount` |
| A16 | `CashEntry` | `-` | `CashEntry` | `CashAccount` | `-` | `CashAccount` |
| A17 | `CashAccount` | `-` | `CashAccount` | `CashBalance` | `-` | `CashBalance` |

### Picture observations and limitations

- This view omits multiplicities. Minus signs mark both ends between FinancialTransaction and Trade, the Trade end at TradeIdentification, RelatedTradeIdentification, ReportedTransaction, RegulatoryReport at ReportingPartyRole, RelatedLimitManagement and both ends between Payment and CashAccount.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["FinancialTransaction"]
class C1["Trade"]
class C2["TradeIdentification"]
class C3["ClearingBrokerIdentification"]
class C4["RegulatoryReport"]
class C5["ReportingPartyRole"]
class C6["Obligation"]
class C7["TreasuryTrade"]
class C8["LiquidityManagementLimit"]
class C9["FixingCondition"]
class C10["PaymentObligation"]
class C11["ForeignExchangeTrade"]
class C12["CurrencyExchange"]
class C13["CashEntry"]
class C14["Payment"]
class C15["PaymentPartyRole"]
class C16["CashAccount"]
class C17["CashBalance"]
C1 <|-- C7
C7 <|-- C11
C6 <|-- C10
C0 -- C1 : A1
C1 -- C2 : A2
C2 -- C3 : A3
C0 -- C4 : A4
C4 -- C5 : A5
C1 -- C6 : A6
C10 -- C11 : A7
C11 -- C12 : A8
C8 -- C12 : A9
C9 -- C12 : A10
C12 -- C13 : A11
C10 -- C14 : A12
C14 -- C15 : A13
C14 -- C16 : A14
C15 -- C16 : A15
C13 -- C16 : A16
C16 -- C17 : A17
```

### Render comparison

Checked the Trade and Obligation generalizations, identification and reporting branches, CurrencyExchange links and the direct and party-mediated CashAccount connections. The source supplies no multiplicities.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashAccount | Cash Account | [bc-4fda8c00d9da8ef77776](../../../business-components/bc-4fda8c00d9da8ef77776.md), [bc-e21b6d430ffd51b4fbe4](../../../business-components/bc-e21b6d430ffd51b4fbe4.md) |
| CashBalance | Cash Balance | [bc-1cc6c7bc3a6912fe9e11](../../../business-components/bc-1cc6c7bc3a6912fe9e11.md) |
| CashEntry | Cash Entry | [bc-a8cf407e691b4bb8d6b9](../../../business-components/bc-a8cf407e691b4bb8d6b9.md) |
| ClearingBrokerIdentification | Clearing Broker Identification | [bc-918aa90631666ce37936](../../../business-components/bc-918aa90631666ce37936.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| FinancialTransaction | Financial Transaction | [bc-f3906954cedc3242a007](../../../business-components/bc-f3906954cedc3242a007.md) |
| FixingCondition | Fixing Condition | [bc-5ba6be2fdae0003573e8](../../../business-components/bc-5ba6be2fdae0003573e8.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| LiquidityManagementLimit | Liquidity Management Limit | [bc-588db6ad97cfd62484a0](../../../business-components/bc-588db6ad97cfd62484a0.md) |
| Obligation | Obligation | [bc-8199fdd0a00e229fc300](../../../business-components/bc-8199fdd0a00e229fc300.md), [bc-db778653a5979c2bc27a](../../../business-components/bc-db778653a5979c2bc27a.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| PaymentPartyRole | Payment Party Role | [bc-33076d1b4c725e29a920](../../../business-components/bc-33076d1b4c725e29a920.md) |
| RegulatoryReport | Regulatory Report | [bc-797ecccc27e10ba21d07](../../../business-components/bc-797ecccc27e10ba21d07.md) |
| ReportingPartyRole | Reporting Party Role | [bc-a54eec58b534210d4299](../../../business-components/bc-a54eec58b534210d4299.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeIdentification | Trade Identification | [bc-7491dbca16fb0c775ca1](../../../business-components/bc-7491dbca16fb0c775ca1.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
