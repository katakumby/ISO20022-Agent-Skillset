---
template: false
document_kind: "business-model-view"
title: "Funds / Order"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000388"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Order"
view_id: "src-000388/03-order"
component_names: ["InvestmentFund", "InvestmentFundClass", "InvestmentFundFamily", "InvestmentFundOrder", "InvestmentFundOrderExecution", "InvestmentFundTransaction", "NetAssetValueCalculation", "PerformanceFactors", "RedemptionExecution", "RedemptionOrder", "SecuritiesTradeExecution", "Security", "SubscriptionExecution", "SubscriptionOrder", "SwitchExecution", "SwitchExecutionRedemptionLeg", "SwitchExecutionSubscriptionLeg", "SwitchOrder", "SwitchRedemptionLeg", "SwitchSubscriptionLeg", "UmbrellaFund", "ValuationStatistics"]
source_locations: [{"worksheet": "Order", "cells": [], "pictures": [{"shape_id": 22570, "store_index": 6, "order": 1, "anchor": "A1:S34", "client_anchor": [2, 0, 0, 0, 256, 18, 704, 33, 77], "sha256": "ababcaf7202c0e8527ed3e71d648d33750d591123261b0fb6b5a5287c9b10c1a"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "ababcaf7202c0e8527ed3e71d648d33750d591123261b0fb6b5a5287c9b10c1a", "transcription_sha256": "c093a540a588d323520569a7572b6031869660417ed4d6682c0a06590636812b", "mermaid_sha256": "1214d92264d7f8387292803480795bfba8a1915a52fcfa6ded0b2936c31b3e40", "nodes": 22, "edges": 26, "svg_sha256": "512f52e56a1f28153a1594aab549229bf3e976ad50851037f09e641c35672187", "observation": "Compared both order and execution hierarchies. Checked that switch leg associations A11–A14 stay separate from the arrows to their respective redemption and subscription parents."}]
search_terms: "Funds / Order"
source_sha256: "6fce587cd53bfa62ff38b533b9e3a3e6d6ba0a4fea4e6033fed117a8412ab288"
---

# Funds / Order

**src-000388** · `Funds.xls` · worksheet `Order` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 22570 at A1:S34

Worksheet drawing order 1. PNG SHA-256 `ababcaf7202c0e8527ed3e71d648d33750d591123261b0fb6b5a5287c9b10c1a`.

Components shown in the picture include UmbrellaFund, InvestmentFundFamily, InvestmentFund, InvestmentFundClass, Security, NetAssetValueCalculation, PerformanceFactors, ValuationStatistics, InvestmentFundTransaction, InvestmentFundOrder, InvestmentFundOrderExecution, SecuritiesTradeExecution, RedemptionOrder, SwitchOrder, SubscriptionOrder, SwitchRedemptionLeg, SwitchSubscriptionLeg, RedemptionExecution, SwitchExecution, SubscriptionExecution, SwitchExecutionRedemptionLeg, SwitchExecutionSubscriptionLeg.

### Specializations

- **InvestmentFundClass** specializes **Security**.
- **InvestmentFundOrderExecution** specializes **SecuritiesTradeExecution**.
- **RedemptionOrder** specializes **InvestmentFundOrder**.
- **SwitchOrder** specializes **InvestmentFundOrder**.
- **SubscriptionOrder** specializes **InvestmentFundOrder**.
- **SwitchRedemptionLeg** specializes **RedemptionOrder**.
- **SwitchSubscriptionLeg** specializes **SubscriptionOrder**.
- **RedemptionExecution** specializes **InvestmentFundOrderExecution**.
- **SwitchExecution** specializes **InvestmentFundOrderExecution**.
- **SubscriptionExecution** specializes **InvestmentFundOrderExecution**.
- **SwitchExecutionRedemptionLeg** specializes **RedemptionExecution**.
- **SwitchExecutionSubscriptionLeg** specializes **SubscriptionExecution**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `UmbrellaFund` | `-` | `-` | `InvestmentFund` | `-` | `SubFund` |
| A2 | `InvestmentFundFamily` | `-` | `Family` | `InvestmentFund` | `-` | `-` |
| A3 | `InvestmentFund` | `-` | `-` | `InvestmentFundClass` | `-` | `-` |
| A4 | `InvestmentFundClass` | `-` | `-` | `NetAssetValueCalculation` | `-` | `-` |
| A5 | `NetAssetValueCalculation` | `-` | `-` | `PerformanceFactors` | `-` | `-` |
| A6 | `NetAssetValueCalculation` | `-` | `-` | `ValuationStatistics` | `-` | `-` |
| A7 | `InvestmentFundClass` | `-` | `InvestmentFundClass` | `InvestmentFundTransaction` | `-` | `-` |
| A8 | `InvestmentFundTransaction` | `-` | `-` | `InvestmentFundOrder` | `-` | `-` |
| A9 | `InvestmentFundTransaction` | `-` | `-` | `InvestmentFundOrderExecution` | `-` | `-` |
| A10 | `InvestmentFundOrder` | `-` | `Order` | `InvestmentFundOrderExecution` | `-` | `-` |
| A11 | `SwitchOrder` | `-` | `RedemptionRelatedSwitchOrder` | `SwitchRedemptionLeg` | `-` | `RedemptionLeg` |
| A12 | `SwitchOrder` | `-` | `SubscriptionRelatedSwitchOrder` | `SwitchSubscriptionLeg` | `-` | `SubscriptionLeg` |
| A13 | `SwitchExecution` | `-` | `-` | `SwitchExecutionRedemptionLeg` | `-` | `RedemptionLeg` |
| A14 | `SwitchExecution` | `-` | `-` | `SwitchExecutionSubscriptionLeg` | `-` | `SubscriptionLeg` |

### Picture observations and limitations

- Separate branches describe fund orders and their executions. Each switch has associations to its corresponding redemption and subscription legs. This view gives no multiplicities.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["UmbrellaFund"]
class C1["InvestmentFundFamily"]
class C2["InvestmentFund"]
class C3["InvestmentFundClass"]
class C4["Security"]
class C5["NetAssetValueCalculation"]
class C6["PerformanceFactors"]
class C7["ValuationStatistics"]
class C8["InvestmentFundTransaction"]
class C9["InvestmentFundOrder"]
class C10["InvestmentFundOrderExecution"]
class C11["SecuritiesTradeExecution"]
class C12["RedemptionOrder"]
class C13["SwitchOrder"]
class C14["SubscriptionOrder"]
class C15["SwitchRedemptionLeg"]
class C16["SwitchSubscriptionLeg"]
class C17["RedemptionExecution"]
class C18["SwitchExecution"]
class C19["SubscriptionExecution"]
class C20["SwitchExecutionRedemptionLeg"]
class C21["SwitchExecutionSubscriptionLeg"]
C4 <|-- C3
C11 <|-- C10
C9 <|-- C12
C9 <|-- C13
C9 <|-- C14
C12 <|-- C15
C14 <|-- C16
C10 <|-- C17
C10 <|-- C18
C10 <|-- C19
C17 <|-- C20
C19 <|-- C21
C0 -- C2 : A1
C1 -- C2 : A2
C2 -- C3 : A3
C3 -- C5 : A4
C5 -- C6 : A5
C5 -- C7 : A6
C3 -- C8 : A7
C8 -- C9 : A8
C8 -- C10 : A9
C9 -- C10 : A10
C13 -- C15 : A11
C13 -- C16 : A12
C18 -- C20 : A13
C18 -- C21 : A14
```

### Render comparison

Compared both order and execution hierarchies. Checked that switch leg associations A11–A14 stay separate from the arrows to their respective redemption and subscription parents.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| InvestmentFund | Investment Fund | [bc-3b17b2e699d0b8c29f95](../../../business-components/bc-3b17b2e699d0b8c29f95.md) |
| InvestmentFundClass | Investment Fund Class | [bc-1089e9d8af2a0cd64ee7](../../../business-components/bc-1089e9d8af2a0cd64ee7.md) |
| InvestmentFundFamily | Investment Fund Family | [bc-b95ee4cb730debc0bf90](../../../business-components/bc-b95ee4cb730debc0bf90.md) |
| InvestmentFundOrder | Investment Fund Order | [bc-6aec42483ef15d38c88f](../../../business-components/bc-6aec42483ef15d38c88f.md) |
| InvestmentFundOrderExecution | Investment Fund Order Execution | [bc-227f2d44136fb326f809](../../../business-components/bc-227f2d44136fb326f809.md) |
| InvestmentFundTransaction | Investment Fund Transaction | [bc-eb43f467dc1cdf47dd24](../../../business-components/bc-eb43f467dc1cdf47dd24.md) |
| NetAssetValueCalculation | Net Asset Value Calculation | [bc-b0ebfc4418fb9fb1bce3](../../../business-components/bc-b0ebfc4418fb9fb1bce3.md) |
| PerformanceFactors | Performance Factors | [bc-823eb2a8e1fa344f1e2a](../../../business-components/bc-823eb2a8e1fa344f1e2a.md) |
| RedemptionExecution | Redemption Execution | [bc-88ba0b602e6c7b157128](../../../business-components/bc-88ba0b602e6c7b157128.md) |
| RedemptionOrder | Redemption Order | [bc-44ce83f5c4d928b9c453](../../../business-components/bc-44ce83f5c4d928b9c453.md) |
| SecuritiesTradeExecution | Securities Trade Execution | [bc-854b1f66f9a7836895cf](../../../business-components/bc-854b1f66f9a7836895cf.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| SubscriptionExecution | Subscription Execution | [bc-4c608cb3506516b28ed4](../../../business-components/bc-4c608cb3506516b28ed4.md) |
| SubscriptionOrder | Subscription Order | [bc-bc84aeed72d6607118ac](../../../business-components/bc-bc84aeed72d6607118ac.md) |
| SwitchExecution | Switch Execution | [bc-8111a69c80e47a1c438b](../../../business-components/bc-8111a69c80e47a1c438b.md) |
| SwitchExecutionRedemptionLeg | Switch Execution Redemption Leg | [bc-bb99e0a1499f49f031be](../../../business-components/bc-bb99e0a1499f49f031be.md) |
| SwitchExecutionSubscriptionLeg | Switch Execution Subscription Leg | [bc-7f1323010ef9ce51a478](../../../business-components/bc-7f1323010ef9ce51a478.md) |
| SwitchOrder | Switch Order | [bc-79fadd80bcf59c60b1f6](../../../business-components/bc-79fadd80bcf59c60b1f6.md) |
| SwitchRedemptionLeg | Switch Redemption Leg | [bc-9aa54de66c0b3084ae2e](../../../business-components/bc-9aa54de66c0b3084ae2e.md) |
| SwitchSubscriptionLeg | Switch Subscription Leg | [bc-924aefedfff354a8311d](../../../business-components/bc-924aefedfff354a8311d.md) |
| UmbrellaFund | Umbrella Fund | [bc-492c312de0060f7d22c7](../../../business-components/bc-492c312de0060f7d22c7.md) |
| ValuationStatistics | Valuation Statistics | [bc-58d1f3577205956e2c3b](../../../business-components/bc-58d1f3577205956e2c3b.md) |
