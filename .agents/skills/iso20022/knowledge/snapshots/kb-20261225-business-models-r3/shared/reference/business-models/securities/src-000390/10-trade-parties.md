---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / TradeParties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "TradeParties"
view_id: "src-000390/10-trade-parties"
component_names: ["AccountingAgent", "AffirmingPartyRole", "AllocationPartyRole", "Broker", "ClearingBroker", "ExecutingBrokerRole", "InvestorRole", "LocalBroker", "SecuritiesTrade", "SecuritiesTradePartyRole", "StepInBroker", "StepOutBroker", "Trade", "TradeOriginatorRole", "TradePartyRole", "TradeRegulator"]
source_locations: [{"worksheet": "TradeParties", "cells": [], "pictures": [{"shape_id": 58409, "store_index": 14, "order": 1, "anchor": "A1:U27", "client_anchor": [2, 0, 0, 0, 0, 20, 304, 26, 51], "sha256": "b5b81f0cb121b74e121bccfa1cf9660e34da5bc3494b836d5ca77fc7d34cd1b5"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "b5b81f0cb121b74e121bccfa1cf9660e34da5bc3494b836d5ca77fc7d34cd1b5", "transcription_sha256": "815cf0639d7f92ddf9cf7b347ffe1c0168de50964165f9da613baf5680e0c2cb", "mermaid_sha256": "95f26b9ef5be296764722573d5da164d7de0d9e203cc9d4dcb351ab1f2cc27e5", "nodes": 16, "edges": 16, "svg_sha256": "78fe1f313fc7a8d317d64b36c3d4753c0fe0c76da86b683d65bbefaf57580138", "observation": "Checked the six direct TradePartyRole specializations, five Broker branches, two SecuritiesTradePartyRole children and the arrow to Trade. Broker triangle tips overlap. Use the specialization list to distinguish branches."}]
search_terms: "Settlement And Reconciliation / Trade Parties"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / TradeParties

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `TradeParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 58409 at A1:U27

Worksheet drawing order 1. PNG SHA-256 `b5b81f0cb121b74e121bccfa1cf9660e34da5bc3494b836d5ca77fc7d34cd1b5`.

Components shown in the picture include TradePartyRole, Trade, SecuritiesTrade, TradeRegulator, Broker, TradeOriginatorRole, AllocationPartyRole, InvestorRole, SecuritiesTradePartyRole, AffirmingPartyRole, AccountingAgent, ClearingBroker, ExecutingBrokerRole, StepInBroker, StepOutBroker, LocalBroker.

### Specializations

- **TradeRegulator** specializes **TradePartyRole**.
- **Broker** specializes **TradePartyRole**.
- **TradeOriginatorRole** specializes **TradePartyRole**.
- **AllocationPartyRole** specializes **TradePartyRole**.
- **InvestorRole** specializes **TradePartyRole**.
- **SecuritiesTradePartyRole** specializes **TradePartyRole**.
- **AffirmingPartyRole** specializes **SecuritiesTradePartyRole**.
- **AccountingAgent** specializes **SecuritiesTradePartyRole**.
- **ClearingBroker** specializes **Broker**.
- **ExecutingBrokerRole** specializes **Broker**.
- **StepInBroker** specializes **Broker**.
- **StepOutBroker** specializes **Broker**.
- **LocalBroker** specializes **Broker**.
- **SecuritiesTrade** specializes **Trade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `TradePartyRole` | `1` | `TradePartyRole` | `Trade` | `*` | `Trade` |
| A2 | `SecuritiesTradePartyRole` | `*` | `PartyRole` | `SecuritiesTrade` | `*` | `SecuritiesTrade` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["TradePartyRole"]
class C1["Trade"]
class C2["SecuritiesTrade"]
class C3["TradeRegulator"]
class C4["Broker"]
class C5["TradeOriginatorRole"]
class C6["AllocationPartyRole"]
class C7["InvestorRole"]
class C8["SecuritiesTradePartyRole"]
class C9["AffirmingPartyRole"]
class C10["AccountingAgent"]
class C11["ClearingBroker"]
class C12["ExecutingBrokerRole"]
class C13["StepInBroker"]
class C14["StepOutBroker"]
class C15["LocalBroker"]
C0 <|-- C3
C0 <|-- C4
C0 <|-- C5
C0 <|-- C6
C0 <|-- C7
C0 <|-- C8
C8 <|-- C9
C8 <|-- C10
C4 <|-- C11
C4 <|-- C12
C4 <|-- C13
C4 <|-- C14
C4 <|-- C15
C1 <|-- C2
C0 "1" -- "*" C1 : A1
C8 "*" -- "*" C2 : A2
```

### Render comparison

Checked the six direct TradePartyRole specializations, five Broker branches, two SecuritiesTradePartyRole children and the arrow to Trade. Broker triangle tips overlap. Use the specialization list to distinguish branches.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| AccountingAgent | Accounting Agent | [bc-2fc8ca6a0db94c88cde0](../../../business-components/bc-2fc8ca6a0db94c88cde0.md) |
| AffirmingPartyRole | Affirming Party Role | [bc-c365b6f027b00591dca6](../../../business-components/bc-c365b6f027b00591dca6.md) |
| AllocationPartyRole | Allocation Party Role | [bc-daba1c4d1f8e60d94f3a](../../../business-components/bc-daba1c4d1f8e60d94f3a.md) |
| Broker | Broker | [bc-cc20563d59066e8be5d1](../../../business-components/bc-cc20563d59066e8be5d1.md) |
| ClearingBroker | Clearing Broker | [bc-7cda22cce9d684889d00](../../../business-components/bc-7cda22cce9d684889d00.md) |
| ExecutingBrokerRole | Executing Broker Role | [bc-74ce9d3ccec0da8c8550](../../../business-components/bc-74ce9d3ccec0da8c8550.md) |
| InvestorRole | Investor Role | [bc-4b512f4a53703b4eb312](../../../business-components/bc-4b512f4a53703b4eb312.md) |
| LocalBroker | Local Broker | [bc-7f666076ca43c6641ef7](../../../business-components/bc-7f666076ca43c6641ef7.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTradePartyRole | Securities Trade Party Role | [bc-d2e77d58ebcdfe013536](../../../business-components/bc-d2e77d58ebcdfe013536.md) |
| StepInBroker | Step In Broker | [bc-c6cfa07914793d868c11](../../../business-components/bc-c6cfa07914793d868c11.md) |
| StepOutBroker | Step Out Broker | [bc-9d4be27562e4c1349b0d](../../../business-components/bc-9d4be27562e4c1349b0d.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradeOriginatorRole | Trade Originator Role | [bc-1d84499f7468674de91f](../../../business-components/bc-1d84499f7468674de91f.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TradeRegulator | Trade Regulator | [bc-f170367167aa1383d7e6](../../../business-components/bc-f170367167aa1383d7e6.md) |
