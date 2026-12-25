---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / Trade"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Trade"
view_id: "src-000390/02-trade"
component_names: ["Allocation", "CrossTrade", "InvestmentFundTransaction", "RepurchaseAgreement", "SecuritiesFinancing", "SecuritiesLending", "SecuritiesOrder", "SecuritiesTrade", "SecuritiesTransaction", "Trade"]
source_locations: [{"worksheet": "Trade", "cells": ["A29", "A30", "A31"], "pictures": [{"shape_id": 49193, "store_index": 5, "order": 1, "anchor": "A1:Q28", "client_anchor": [2, 0, 0, 0, 0, 16, 848, 27, 166], "sha256": "140301c27cd6dd162df46daac8ed7580e1f1ed82d90b55f1cbd57c70477ee1c3"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "140301c27cd6dd162df46daac8ed7580e1f1ed82d90b55f1cbd57c70477ee1c3", "transcription_sha256": "fc752aae6959f3997389346d73549b8fb29ee8ebba7612e80a8647618b2f4de2", "mermaid_sha256": "e81e02d02c16156101733bf5d985ffee98f61810fa98cb44c3898db6503671fb", "nodes": 10, "edges": 13, "svg_sha256": "66014808db1b5a3fd4c41f57fa9a606f1a8c66913d55fe8ad5d8bf89205ccd40", "observation": "Checked CrossTrade pointing to SecuritiesOrder and both financing subtypes pointing to SecuritiesFinancing. A6 and A7 distinguish closing and opening legs. The repeated horizontal closing-leg connector is described only in the notes."}]
search_terms: "Settlement And Reconciliation / Trade"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / Trade

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `Trade` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A29` — This diagram shows the first step of the trade.
- `A30` — The source of a trade may be for instance, the execution of an order or of a financing instruction.
- `A31` — The trade will be executed in 1 or more executions. The settlement occurs at the level of the execution.

## Picture 1 — shape 49193 at A1:Q28

Worksheet drawing order 1. PNG SHA-256 `140301c27cd6dd162df46daac8ed7580e1f1ed82d90b55f1cbd57c70477ee1c3`.

Components shown in the picture include Allocation, SecuritiesOrder, CrossTrade, Trade, SecuritiesTrade, SecuritiesFinancing, InvestmentFundTransaction, SecuritiesTransaction, SecuritiesLending, RepurchaseAgreement.

### Specializations

- **SecuritiesTrade** specializes **Trade**.
- **CrossTrade** specializes **SecuritiesOrder**.
- **InvestmentFundTransaction** specializes **SecuritiesTrade**.
- **SecuritiesTransaction** specializes **SecuritiesTrade**.
- **SecuritiesLending** specializes **SecuritiesFinancing**.
- **RepurchaseAgreement** specializes **SecuritiesFinancing**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Allocation` | `*` | `SecuritiesOrderAllocation` | `SecuritiesOrder` | `0..1` | `SecuritiesOrder` |
| A2 | `Allocation` | `*` | `TradeAllocation` | `SecuritiesTrade` | `0..1` | `SecuritiesTrade` |
| A3 | `SecuritiesTrade` | `1` | `OrderExecution` | `SecuritiesOrder` | `0..1` | `RelatedOrder` |
| A4 | `SecuritiesOrder` | `-` | `SellSideOrder` | `CrossTrade` | `-` | `SellSideRelatedCrossTrade` |
| A5 | `SecuritiesOrder` | `-` | `BuySideOrder` | `CrossTrade` | `-` | `BuySideRelatedCrossTrade` |
| A6 | `SecuritiesTrade` | `0..1` | `ClosingLegExecution` | `SecuritiesFinancing` | `0..1` | `SecuritiesFinancingClosingData` |
| A7 | `SecuritiesTrade` | `0..1` | `OpeningLegExecution` | `SecuritiesFinancing` | `0..1` | `SecuritiesFinancingOpeningData` |

### Picture observations and limitations

- The green lines identify the buy side and opening leg. The red lines identify the sell side and closing leg. A separate horizontal link repeats the closing-leg labels between SecuritiesTrade and SecuritiesFinancing without explicit multiplicities.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Allocation"]
class C1["SecuritiesOrder"]
class C2["CrossTrade"]
class C3["Trade"]
class C4["SecuritiesTrade"]
class C5["SecuritiesFinancing"]
class C6["InvestmentFundTransaction"]
class C7["SecuritiesTransaction"]
class C8["SecuritiesLending"]
class C9["RepurchaseAgreement"]
C3 <|-- C4
C1 <|-- C2
C4 <|-- C6
C4 <|-- C7
C5 <|-- C8
C5 <|-- C9
C0 "*" -- "0..1" C1 : A1
C0 "*" -- "0..1" C4 : A2
C4 "1" -- "0..1" C1 : A3
C1 -- C2 : A4
C1 -- C2 : A5
C4 "0..1" -- "0..1" C5 : A6
C4 "0..1" -- "0..1" C5 : A7
```

### Render comparison

Checked CrossTrade pointing to SecuritiesOrder and both financing subtypes pointing to SecuritiesFinancing. A6 and A7 distinguish closing and opening legs. The repeated horizontal closing-leg connector is described only in the notes.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Allocation | Allocation | [bc-a201cdfff93bef35735d](../../../business-components/bc-a201cdfff93bef35735d.md) |
| CrossTrade | Cross Trade | [bc-ef2afcdeb19ea8ef053b](../../../business-components/bc-ef2afcdeb19ea8ef053b.md) |
| InvestmentFundTransaction | Investment Fund Transaction | [bc-eb43f467dc1cdf47dd24](../../../business-components/bc-eb43f467dc1cdf47dd24.md) |
| RepurchaseAgreement | Repurchase Agreement | [bc-4f98c6c16e502a48fc01](../../../business-components/bc-4f98c6c16e502a48fc01.md) |
| SecuritiesFinancing | Securities Financing | [bc-057d47f429d728ea65d4](../../../business-components/bc-057d47f429d728ea65d4.md) |
| SecuritiesLending | Securities Lending | [bc-1779c4567adb37c82c68](../../../business-components/bc-1779c4567adb37c82c68.md) |
| SecuritiesOrder | Securities Order | [bc-c938575f0889cb96215f](../../../business-components/bc-c938575f0889cb96215f.md), [bc-e970e1551622c18cea65](../../../business-components/bc-e970e1551622c18cea65.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTransaction | Securities Transaction | [bc-947132b5a6928f86bcfb](../../../business-components/bc-947132b5a6928f86bcfb.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
