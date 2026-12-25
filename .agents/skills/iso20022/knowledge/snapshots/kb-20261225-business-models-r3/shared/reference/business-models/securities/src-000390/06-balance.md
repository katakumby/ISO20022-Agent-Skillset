---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / Balance"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Balance"
view_id: "src-000390/06-balance"
component_names: ["Account", "Balance", "CurrencyExchange", "Entry", "SafekeepingPlace", "SecuritiesAccount", "SecuritiesBalance", "SecuritiesEntry", "SecuritiesQuantity"]
source_locations: [{"worksheet": "Balance", "cells": ["A30", "A31"], "pictures": [{"shape_id": 54313, "store_index": 10, "order": 1, "anchor": "A1:V30", "client_anchor": [2, 0, 0, 0, 0, 21, 224, 29, 51], "sha256": "893e23e1e546f26e9c01d73adf1cbf87a92c6e96e54929919b3dd56fb460ba16"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "893e23e1e546f26e9c01d73adf1cbf87a92c6e96e54929919b3dd56fb460ba16", "transcription_sha256": "b01fffd7a8cbeff0e21f09d3a20be3c63044d1617ccd37b4f9197ad003af1ff2", "mermaid_sha256": "f5c621894dc16a06520b49dc867005f5ec29dc93b3e1a58ced3b49069c0fc78c", "nodes": 9, "edges": 15, "svg_sha256": "e479c2777f35210bb2873014c41a909890caa6eb68fb538b5e40123a0ca9238c", "observation": "Checked three arrows toward Account, Balance and Entry, and the four A9–A12 links between SecuritiesBalance and SecuritiesQuantity. A9 remains uncertain. Source colors and derived notation are absent from the reconstruction."}]
search_terms: "Settlement And Reconciliation / Balance"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / Balance

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `Balance` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A30` — Each specific securities component inherits from the generic ones, for instance SecuritiesAccount inherits from all the elements of Account including the association "Balance" (from Account to Balance)
- `A31` — The association "/SecuritiesBalance" is indicated on the diagram for intelligibility reasons bt is derived ("/") from the "Balance" association.

## Picture 1 — shape 54313 at A1:V30

Worksheet drawing order 1. PNG SHA-256 `893e23e1e546f26e9c01d73adf1cbf87a92c6e96e54929919b3dd56fb460ba16`.

Components shown in the picture include Account, Balance, Entry, SecuritiesAccount, SecuritiesBalance, SecuritiesEntry, SafekeepingPlace, CurrencyExchange, SecuritiesQuantity.

### Specializations

- **SecuritiesAccount** specializes **Account**.
- **SecuritiesBalance** specializes **Balance**.
- **SecuritiesEntry** specializes **Entry**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Account` | `*` | `Account` | `Entry` | `*` | `Entry` |
| A2 | `Account` | `1` | `Account` | `Balance` | `1..*` | `Balance` |
| A3 | `Balance` | `*` | `Balance` | `Entry` | `*` | `BalanceEntry` |
| A4 | `SecuritiesAccount` | `*` | `SecuritiesAccount` | `SecuritiesEntry` | `*` | `SecuritiesEntry` |
| A5 | `SecuritiesAccount` | `0..1` | `SecuritiesAccount` | `SecuritiesBalance` | `*` | `SecuritiesBalance` |
| A6 | `SafekeepingPlace` | `*` | `SafekeepingPlace` | `SecuritiesBalance` | `0..1` | `SecuritiesBalance` |
| A7 | `SecuritiesBalance` | `1` | `CurrencyExchangeForSecuritiesBalance` | `CurrencyExchange` | `*` | `ExchangeRate` |
| A8 | `SecuritiesEntry` | `0..1` | `Entry` | `SecuritiesQuantity` | `1` | `FinancialInstrumentQuantity` |
| A9 | `SecuritiesBalance` | `0..1` | `AvailableQuantityBalance` | `SecuritiesQuantity` | `?` | `AvailableQuantity` |
| A10 | `SecuritiesBalance` | `0..1` | `RelatedSubBalance` | `SecuritiesQuantity` | `1` | `SubBalanceQuantity` |
| A11 | `SecuritiesBalance` | `0..1` | `UnavailableQuantityBalance` | `SecuritiesQuantity` | `1` | `UnavailableQuantity` |
| A12 | `SecuritiesBalance` | `0..1` | `AggregateQuantityBalance` | `SecuritiesQuantity` | `1` | `AggregateQuantity` |

### Picture observations and limitations

- Four colored associations link SecuritiesBalance and SecuritiesQuantity. The AvailableQuantity end is close to the FinancialInstrumentQuantity line and the markers near SecuritiesBalance are crowded.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Account"]
class C1["Balance"]
class C2["Entry"]
class C3["SecuritiesAccount"]
class C4["SecuritiesBalance"]
class C5["SecuritiesEntry"]
class C6["SafekeepingPlace"]
class C7["CurrencyExchange"]
class C8["SecuritiesQuantity"]
C0 <|-- C3
C1 <|-- C4
C2 <|-- C5
C0 "*" -- "*" C2 : A1
C0 "1" -- "1..*" C1 : A2
C1 "*" -- "*" C2 : A3
C3 "*" -- "*" C5 : A4
C3 "0..1" -- "*" C4 : A5
C6 "*" -- "0..1" C4 : A6
C4 "1" -- "*" C7 : A7
C5 "0..1" -- "1" C8 : A8
C4 "0..1" -- "?" C8 : A9
C4 "0..1" -- "1" C8 : A10
C4 "0..1" -- "1" C8 : A11
C4 "0..1" -- "1" C8 : A12
```

### Render comparison

Checked three arrows toward Account, Balance and Entry, and the four A9–A12 links between SecuritiesBalance and SecuritiesQuantity. A9 remains uncertain. Source colors and derived notation are absent from the reconstruction.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| Balance | Balance | [bc-e26eac9ccf22d3001504](../../../business-components/bc-e26eac9ccf22d3001504.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| Entry | Entry | [bc-7f7726e117bc259f0899](../../../business-components/bc-7f7726e117bc259f0899.md) |
| SafekeepingPlace | Safekeeping Place | [bc-894cef4becec0f8593f7](../../../business-components/bc-894cef4becec0f8593f7.md), [bc-d7537dec2f3ab540e9a6](../../../business-components/bc-d7537dec2f3ab540e9a6.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SecuritiesBalance | Securities Balance | [bc-be8dc03e8889f0ff1fc6](../../../business-components/bc-be8dc03e8889f0ff1fc6.md) |
| SecuritiesEntry | Securities Entry | [bc-beb7a2225ae8ab2fb3e7](../../../business-components/bc-beb7a2225ae8ab2fb3e7.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
