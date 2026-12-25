---
template: false
document_kind: "business-model-view"
title: "Treasury / Netting"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Netting"
view_id: "src-000383/09-netting"
component_names: ["Account", "Agreement", "CashClearingSystem", "Clearing", "ClearingBrokerIdentification", "ClearingMemberRole", "ClearingSystem", "CurrencyExchange", "FinancialTransaction", "FixingCondition", "ForeignExchangeTrade", "MasterAgreement", "Netting", "Obligation", "RegulatoryReport", "ReportingPartyRole", "SecuritiesClearing", "System", "SystemEventInformation", "SystemMemberRole", "SystemPartyRole", "Trade", "TradeIdentification", "TradePartyRole", "TradeRegulator", "TreasuryTrade", "TreasuryTradePartyRole", "TreasuryTradeSettlementStatus"]
source_locations: [{"worksheet": "Netting", "cells": ["A1"], "pictures": [{"shape_id": 28674, "store_index": 12, "order": 1, "anchor": "A2:AM56", "client_anchor": [2, 0, 0, 1, 0, 38, 736, 55, 38], "sha256": "625bb00bbd583c959e7ebf5c6fc1f25505eac61f752918a1a68bea910b5f9b7e"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "625bb00bbd583c959e7ebf5c6fc1f25505eac61f752918a1a68bea910b5f9b7e", "transcription_sha256": "0bb7f571bddaf61e7d725d4fb335dd70448d0cd79a12b599592b7b859fcb2fd6", "mermaid_sha256": "984ae7d8fa13e719e987596a6e7175c3bbfe5b05f00c7ef1d6b765f4c48a8e4a", "nodes": 28, "edges": 31, "svg_sha256": "3ed4dfc8c2112534fac6ca1c939ebca2f80adfcabfebb760daaad4bde962a3e6", "observation": "Traced Netting through SecuritiesClearing and Clearing, the System and Trade hierarchies, and the CurrencyExchange branch. A22 preserves the FixingCondition link, with the opposite FixingRate label placement in FX PostTrade still qualified."}]
search_terms: "Treasury / Netting"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / Netting

**src-000383** · `Treasury.xls` · worksheet `Netting` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A1` — PostTradeFXNetting

## Picture 1 — shape 28674 at A2:AM56

Worksheet drawing order 1. PNG SHA-256 `625bb00bbd583c959e7ebf5c6fc1f25505eac61f752918a1a68bea910b5f9b7e`.

Components shown in the picture include System, SystemEventInformation, SystemPartyRole, ClearingSystem, Clearing, Agreement, RegulatoryReport, ReportingPartyRole, ClearingBrokerIdentification, MasterAgreement, Obligation, SystemMemberRole, CashClearingSystem, SecuritiesClearing, Netting, FinancialTransaction, TradeIdentification, Trade, TradePartyRole, Account, ClearingMemberRole, TreasuryTradeSettlementStatus, TreasuryTrade, TreasuryTradePartyRole, TradeRegulator, FixingCondition, ForeignExchangeTrade, CurrencyExchange.

### Specializations

- **ClearingSystem** specializes **System**.
- **SystemMemberRole** specializes **SystemPartyRole**.
- **CashClearingSystem** specializes **ClearingSystem**.
- **SecuritiesClearing** specializes **Clearing**.
- **MasterAgreement** specializes **Agreement**.
- **TreasuryTrade** specializes **Trade**.
- **TreasuryTradePartyRole** specializes **TradePartyRole**.
- **TradeRegulator** specializes **TradePartyRole**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Trade` | `-` | `-` | `System` | `-` | `-` |
| A2 | `System` | `-` | `-` | `SystemEventInformation` | `-` | `Event` |
| A3 | `System` | `-` | `RelatedSystem` | `SystemPartyRole` | `-` | `PartyRole` |
| A4 | `System` | `-` | `-` | `Account` | `-` | `-` |
| A5 | `ClearingSystem` | `-` | `-` | `Clearing` | `-` | `-` |
| A6 | `SecuritiesClearing` | `-` | `RelatedSecuritiesClearingProcess` | `Netting` | `-` | `-` |
| A7 | `RegulatoryReport` | `-` | `-` | `ReportingPartyRole` | `-` | `-` |
| A8 | `RegulatoryReport` | `-` | `-` | `FinancialTransaction` | `-` | `ReportedTransaction` |
| A9 | `FinancialTransaction` | `-` | `-` | `Trade` | `-` | `-` |
| A10 | `ClearingBrokerIdentification` | `-` | `ClearingBrokerIdentification` | `TradeIdentification` | `-` | `RelatedTradeIdentification` |
| A11 | `TradeIdentification` | `-` | `-` | `Trade` | `-` | `-` |
| A12 | `MasterAgreement` | `-` | `GoverningDocument` | `Trade` | `-` | `GovernedTrades` |
| A13 | `Obligation` | `-` | `-` | `Trade` | `-` | `-` |
| A14 | `Trade` | `-` | `-` | `TradePartyRole` | `-` | `-` |
| A15 | `TradePartyRole` | `-` | `-` | `Account` | `-` | `-` |
| A16 | `SystemMemberRole` | `-` | `SystemMember` | `Account` | `-` | `-` |
| A17 | `Account` | `-` | `DefaultFundAccount` | `ClearingMemberRole` | `-` | `DefaultFundAccountOwner` |
| A18 | `Account` | `-` | `ReportedAccount` | `CurrencyExchange` | `-` | `-` |
| A19 | `TreasuryTradeSettlementStatus` | `-` | `-` | `TreasuryTrade` | `-` | `-` |
| A20 | `TreasuryTrade` | `-` | `-` | `TreasuryTradePartyRole` | `-` | `PartyRole` |
| A21 | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `-` | `AgreedRate` |
| A22 | `FixingCondition` | `-` | `FixingRate` | `CurrencyExchange` | `-` | `-` |

### Picture observations and limitations

- The diagram omits multiplicities. ReportedTransaction, RelatedTradeIdentification, SystemMember and ReportedAccount have minus signs. FixingRate is printed beside FixingCondition in this view. The FX PostTrade view places that label beside CurrencyExchange.
- SystemEventInformation shows package DICO_BusinessComponentsDataTypes. The view links Netting to SecuritiesClearing and shows an indirect connection to System via Clearing and ClearingSystem.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["System"]
class C1["SystemEventInformation"]
class C2["SystemPartyRole"]
class C3["ClearingSystem"]
class C4["Clearing"]
class C5["Agreement"]
class C6["RegulatoryReport"]
class C7["ReportingPartyRole"]
class C8["ClearingBrokerIdentification"]
class C9["MasterAgreement"]
class C10["Obligation"]
class C11["SystemMemberRole"]
class C12["CashClearingSystem"]
class C13["SecuritiesClearing"]
class C14["Netting"]
class C15["FinancialTransaction"]
class C16["TradeIdentification"]
class C17["Trade"]
class C18["TradePartyRole"]
class C19["Account"]
class C20["ClearingMemberRole"]
class C21["TreasuryTradeSettlementStatus"]
class C22["TreasuryTrade"]
class C23["TreasuryTradePartyRole"]
class C24["TradeRegulator"]
class C25["FixingCondition"]
class C26["ForeignExchangeTrade"]
class C27["CurrencyExchange"]
C0 <|-- C3
C2 <|-- C11
C3 <|-- C12
C4 <|-- C13
C5 <|-- C9
C17 <|-- C22
C18 <|-- C23
C18 <|-- C24
C22 <|-- C26
C17 -- C0 : A1
C0 -- C1 : A2
C0 -- C2 : A3
C0 -- C19 : A4
C3 -- C4 : A5
C13 -- C14 : A6
C6 -- C7 : A7
C6 -- C15 : A8
C15 -- C17 : A9
C8 -- C16 : A10
C16 -- C17 : A11
C9 -- C17 : A12
C10 -- C17 : A13
C17 -- C18 : A14
C18 -- C19 : A15
C11 -- C19 : A16
C19 -- C20 : A17
C19 -- C27 : A18
C21 -- C22 : A19
C22 -- C23 : A20
C26 -- C27 : A21
C25 -- C27 : A22
```

### Render comparison

Traced Netting through SecuritiesClearing and Clearing, the System and Trade hierarchies, and the CurrencyExchange branch. A22 preserves the FixingCondition link, with the opposite FixingRate label placement in FX PostTrade still qualified.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| Agreement | Agreement | [bc-ec362d290bd9bb2d6fcb](../../../business-components/bc-ec362d290bd9bb2d6fcb.md) |
| CashClearingSystem | Cash Clearing System | [bc-490fd8fed8aa516d2ec2](../../../business-components/bc-490fd8fed8aa516d2ec2.md) |
| Clearing | Clearing | [bc-9b9891be376cbc502f3b](../../../business-components/bc-9b9891be376cbc502f3b.md) |
| ClearingBrokerIdentification | Clearing Broker Identification | [bc-918aa90631666ce37936](../../../business-components/bc-918aa90631666ce37936.md) |
| ClearingMemberRole | Clearing Member Role | [bc-b5bcbb60167e6c9a39ff](../../../business-components/bc-b5bcbb60167e6c9a39ff.md), [bc-d7b585ddae042395e959](../../../business-components/bc-d7b585ddae042395e959.md) |
| ClearingSystem | Clearing System | [bc-8da1b91f9834a00dd2e3](../../../business-components/bc-8da1b91f9834a00dd2e3.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| FinancialTransaction | Financial Transaction | [bc-f3906954cedc3242a007](../../../business-components/bc-f3906954cedc3242a007.md) |
| FixingCondition | Fixing Condition | [bc-5ba6be2fdae0003573e8](../../../business-components/bc-5ba6be2fdae0003573e8.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| MasterAgreement | Master Agreement | [bc-2e570acf6bb8dc3c0523](../../../business-components/bc-2e570acf6bb8dc3c0523.md) |
| Netting | Netting | [bc-7d7a630fba8f626545ab](../../../business-components/bc-7d7a630fba8f626545ab.md) |
| Obligation | Obligation | [bc-8199fdd0a00e229fc300](../../../business-components/bc-8199fdd0a00e229fc300.md), [bc-db778653a5979c2bc27a](../../../business-components/bc-db778653a5979c2bc27a.md) |
| RegulatoryReport | Regulatory Report | [bc-797ecccc27e10ba21d07](../../../business-components/bc-797ecccc27e10ba21d07.md) |
| ReportingPartyRole | Reporting Party Role | [bc-a54eec58b534210d4299](../../../business-components/bc-a54eec58b534210d4299.md) |
| SecuritiesClearing | Securities Clearing | [bc-4853f303787011afe1ba](../../../business-components/bc-4853f303787011afe1ba.md) |
| System | System | [bc-f68b7e24501e8aa531fa](../../../business-components/bc-f68b7e24501e8aa531fa.md) |
| SystemEventInformation | System Event Information | [bc-f5964d6b5bfa3a091ba8](../../../business-components/bc-f5964d6b5bfa3a091ba8.md) |
| SystemMemberRole | System Member Role | [bc-1dfe102510f50102d0a0](../../../business-components/bc-1dfe102510f50102d0a0.md) |
| SystemPartyRole | System Party Role | [bc-2ae3edd86aaf19e171cd](../../../business-components/bc-2ae3edd86aaf19e171cd.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeIdentification | Trade Identification | [bc-7491dbca16fb0c775ca1](../../../business-components/bc-7491dbca16fb0c775ca1.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TradeRegulator | Trade Regulator | [bc-f170367167aa1383d7e6](../../../business-components/bc-f170367167aa1383d7e6.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
| TreasuryTradePartyRole | Treasury Trade Party Role | [bc-2a92af2c06f132631796](../../../business-components/bc-2a92af2c06f132631796.md) |
| TreasuryTradeSettlementStatus | Treasury Trade Settlement Status | [bc-ca51ace342e87ddf00d7](../../../business-components/bc-ca51ace342e87ddf00d7.md) |
