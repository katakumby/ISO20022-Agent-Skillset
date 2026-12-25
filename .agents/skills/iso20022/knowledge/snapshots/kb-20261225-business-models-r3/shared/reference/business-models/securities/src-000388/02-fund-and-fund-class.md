---
template: false
document_kind: "business-model-view"
title: "Funds / FundAndFundClass"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000388"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "FundAndFundClass"
view_id: "src-000388/02-fund-and-fund-class"
component_names: ["InvestmentFund", "InvestmentFundClass", "InvestmentFundClassProcessingCharacteristics", "InvestmentFundFamily", "SecuritiesQuantity", "SecuritiesRelatedFees", "Security", "TimeFrame", "UmbrellaFund"]
source_locations: [{"worksheet": "FundAndFundClass", "cells": [], "pictures": [{"shape_id": 20522, "store_index": 5, "order": 1, "anchor": "A2:V22", "client_anchor": [2, 0, 0, 1, 0, 21, 800, 21, 64], "sha256": "e9688ed320c7b3954ad31a17f30b502caa2d50fe04795a01105868c771af4236"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "e9688ed320c7b3954ad31a17f30b502caa2d50fe04795a01105868c771af4236", "transcription_sha256": "9d20ff5d3523ff555e685c0fc06ec62e437a0a52bb6d6ce161397601f473267f", "mermaid_sha256": "9d838149b99617410604350c7b66a420d25393fa99a599280c176557f11fbf9e", "nodes": 9, "edges": 9, "svg_sha256": "2c8ab7d1a191f39c7d0a5df93d6031a697d393ffd00863c22b9cc60b27eb7750", "observation": "Verified the arrow from InvestmentFundClass into Security and the two TimeFrame connectors A7 and A8. A4 has a partly obscured source role. Multiplicities remain unspecified."}]
search_terms: "Funds / Fund And Fund Class"
source_sha256: "6fce587cd53bfa62ff38b533b9e3a3e6d6ba0a4fea4e6033fed117a8412ab288"
---

# Funds / FundAndFundClass

**src-000388** · `Funds.xls` · worksheet `FundAndFundClass` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 20522 at A2:V22

Worksheet drawing order 1. PNG SHA-256 `e9688ed320c7b3954ad31a17f30b502caa2d50fe04795a01105868c771af4236`.

Components shown in the picture include InvestmentFundFamily, UmbrellaFund, InvestmentFund, SecuritiesQuantity, Security, SecuritiesRelatedFees, InvestmentFundClass, InvestmentFundClassProcessingCharacteristics, TimeFrame.

### Specializations

- **InvestmentFundClass** specializes **Security**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `InvestmentFundFamily` | `-` | `Family` | `InvestmentFund` | `-` | `-` |
| A2 | `UmbrellaFund` | `-` | `-` | `InvestmentFund` | `-` | `SubFund` |
| A3 | `InvestmentFund` | `-` | `-` | `InvestmentFundClass` | `-` | `-` |
| A4 | `SecuritiesQuantity` | `-` | `MinimumQuantity` | `Security` | `-` | `?` |
| A5 | `Security` | `-` | `-` | `SecuritiesRelatedFees` | `-` | `Fees` |
| A6 | `InvestmentFundClass` | `-` | `FundClass` | `InvestmentFundClassProcessingCharacteristics` | `-` | `ProcessingCharacteristics` |
| A7 | `InvestmentFundClassProcessingCharacteristics` | `-` | `RelatedProcessingCharacteristics` | `TimeFrame` | `-` | `DealingCutOffTimeFrame` |
| A8 | `InvestmentFundClassProcessingCharacteristics` | `-` | `SubscriptionSettlementRelatedFundProcessing` | `TimeFrame` | `-` | `SettlementCycle` |

### Picture observations and limitations

- The label at the Security end facing SecuritiesQuantity reads MinimumQuantityDebt up to the box edge. The end may be clipped. The view shows no multiplicities.
- Two separate time frame relationships distinguish dealing cut-off from settlement cycle.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["InvestmentFundFamily"]
class C1["UmbrellaFund"]
class C2["InvestmentFund"]
class C3["SecuritiesQuantity"]
class C4["Security"]
class C5["SecuritiesRelatedFees"]
class C6["InvestmentFundClass"]
class C7["InvestmentFundClassProcessingCharacteristics"]
class C8["TimeFrame"]
C4 <|-- C6
C0 -- C2 : A1
C1 -- C2 : A2
C2 -- C6 : A3
C3 -- C4 : A4
C4 -- C5 : A5
C6 -- C7 : A6
C7 -- C8 : A7
C7 -- C8 : A8
```

### Render comparison

Verified the arrow from InvestmentFundClass into Security and the two TimeFrame connectors A7 and A8. A4 has a partly obscured source role. Multiplicities remain unspecified.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| InvestmentFund | Investment Fund | [bc-3b17b2e699d0b8c29f95](../../../business-components/bc-3b17b2e699d0b8c29f95.md) |
| InvestmentFundClass | Investment Fund Class | [bc-1089e9d8af2a0cd64ee7](../../../business-components/bc-1089e9d8af2a0cd64ee7.md) |
| InvestmentFundClassProcessingCharacteristics | Investment Fund Class Processing Characteristics | [bc-8c8ed4afd1e3312b4851](../../../business-components/bc-8c8ed4afd1e3312b4851.md) |
| InvestmentFundFamily | Investment Fund Family | [bc-b95ee4cb730debc0bf90](../../../business-components/bc-b95ee4cb730debc0bf90.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
| SecuritiesRelatedFees | Securities Related Fees | [bc-a91d5ccaa3214b41dffb](../../../business-components/bc-a91d5ccaa3214b41dffb.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| TimeFrame | Time Frame | [bc-f44b22f0238097da8def](../../../business-components/bc-f44b22f0238097da8def.md) |
| UmbrellaFund | Umbrella Fund | [bc-492c312de0060f7d22c7](../../../business-components/bc-492c312de0060f7d22c7.md) |
