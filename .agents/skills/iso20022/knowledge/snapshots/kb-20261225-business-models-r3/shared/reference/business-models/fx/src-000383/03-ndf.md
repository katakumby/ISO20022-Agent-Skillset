---
template: false
document_kind: "business-model-view"
title: "Treasury / NDF"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "NDF"
view_id: "src-000383/03-ndf"
component_names: ["CurrencyExchange", "FixingCondition", "ForeignExchangeTrade", "NonDeliverableTrade", "TreasuryTrade"]
source_locations: [{"worksheet": "NDF", "cells": ["A28", "A29"], "pictures": [{"shape_id": 20506, "store_index": 6, "order": 1, "anchor": "A1:K25", "client_anchor": [2, 0, 0, 0, 0, 10, 640, 24, 243], "sha256": "c0bab6b611a95058b2bd448e1b40196705ff945caebeb3514ac5d37bb553d1ae"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "c0bab6b611a95058b2bd448e1b40196705ff945caebeb3514ac5d37bb553d1ae", "transcription_sha256": "8c0ff1b32ee68e4e1061cb65a5b63da07f56057f834b208654da0825482bab91", "mermaid_sha256": "45c07d488007c2e9f252b62480b91c2c965af1bf2439220fdd94e04eb51632fd", "nodes": 5, "edges": 7, "svg_sha256": "5b68674ccc84033687d521e7daedb9bfc7bbdca3916d62d1b66185811c168bd9", "observation": "Checked NonDeliverableTrade inheritance through ForeignExchangeTrade, separate A2 and A3 leg lines and both FixingCondition links. Leg colors are replaced by association numbers."}]
search_terms: "Treasury / NDF"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / NDF

**src-000383** · `Treasury.xls` · worksheet `NDF` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A28` — A Non Deliverable Trade is considered as being 2 FX trades:
- `A29` — A forward one and a spot one occurring at maturity.

## Picture 1 — shape 20506 at A1:K25

Worksheet drawing order 1. PNG SHA-256 `c0bab6b611a95058b2bd448e1b40196705ff945caebeb3514ac5d37bb553d1ae`.

Components shown in the picture include TreasuryTrade, ForeignExchangeTrade, CurrencyExchange, NonDeliverableTrade, FixingCondition.

### Specializations

- **ForeignExchangeTrade** specializes **TreasuryTrade**.
- **NonDeliverableTrade** specializes **ForeignExchangeTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `ForeignExchangeTrade` | `0..1` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `1` | `AgreedRate` |
| A2 | `ForeignExchangeTrade` | `*` | `ClosingLeg` | `NonDeliverableTrade` | `0..1` | `ClosingLegRelatedNonDeliverableTrade` |
| A3 | `ForeignExchangeTrade` | `*` | `OpeningLeg` | `NonDeliverableTrade` | `0..1` | `OpeningLegRelatedNonDeliverableTrade` |
| A4 | `CurrencyExchange` | `0..1` | `FixingRate` | `FixingCondition` | `*` | `FixingConditions` |
| A5 | `NonDeliverableTrade` | `0..1` | `NonDeliverableTrade` | `FixingCondition` | `1` | `FixingConditions` |

### Picture observations and limitations

- The red ClosingLeg and green OpeningLeg associations are distinct from the central generalization arrow.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["TreasuryTrade"]
class C1["ForeignExchangeTrade"]
class C2["CurrencyExchange"]
class C3["NonDeliverableTrade"]
class C4["FixingCondition"]
C0 <|-- C1
C1 <|-- C3
C1 "0..1" -- "1" C2 : A1
C1 "*" -- "0..1" C3 : A2
C1 "*" -- "0..1" C3 : A3
C2 "0..1" -- "*" C4 : A4
C3 "0..1" -- "1" C4 : A5
```

### Render comparison

Checked NonDeliverableTrade inheritance through ForeignExchangeTrade, separate A2 and A3 leg lines and both FixingCondition links. Leg colors are replaced by association numbers.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| FixingCondition | Fixing Condition | [bc-5ba6be2fdae0003573e8](../../../business-components/bc-5ba6be2fdae0003573e8.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| NonDeliverableTrade | Non Deliverable Trade | [bc-c421f4dfea291bd1f923](../../../business-components/bc-c421f4dfea291bd1f923.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
