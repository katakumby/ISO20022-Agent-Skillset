---
template: false
document_kind: "business-model-view"
title: "Treasury / Option"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Option"
view_id: "src-000383/02-option"
component_names: ["CurrencyExchange", "CurrencyOption", "ForeignExchangeTrade", "OptionDefinition", "PaymentObligation", "PremiumCalculation", "TreasuryTrade"]
source_locations: [{"worksheet": "Option", "cells": ["A27", "A28"], "pictures": [{"shape_id": 19483, "store_index": 5, "order": 1, "anchor": "A1:O22", "client_anchor": [2, 0, 0, 0, 0, 14, 608, 21, 38], "sha256": "455a839e835539ce4189316e9eeee54c210812e884114293a10dfdd67431e6bf"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "455a839e835539ce4189316e9eeee54c210812e884114293a10dfdd67431e6bf", "transcription_sha256": "7756c6249d923b46aec00b724c9100d82ce7ca75efb65a3e24592594442f19ae", "mermaid_sha256": "42eafc0a3c868ed85c9e441bd571f9984912d9d0db8efdaea6ffeec468b9ea58", "nodes": 7, "edges": 7, "svg_sha256": "1efaf31a9f36fe598353e31bf5352298121c1deb2de062ecac4e3968762b2a76", "observation": "Both generalizations point to TreasuryTrade. Compared all five numbered associations and checked the premium and agreed-rate endpoints. Several labels sit close together under CurrencyOption."}]
search_terms: "Treasury / Option"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / Option

**src-000383** · `Treasury.xls` · worksheet `Option` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A27` — A currency option leads to the payment of the premium by the buyer and possibly to the payment of the option amounts.
- `A28` — These amounts can be netted

## Picture 1 — shape 19483 at A1:O22

Worksheet drawing order 1. PNG SHA-256 `455a839e835539ce4189316e9eeee54c210812e884114293a10dfdd67431e6bf`.

Components shown in the picture include TreasuryTrade, CurrencyOption, ForeignExchangeTrade, PremiumCalculation, OptionDefinition, PaymentObligation, CurrencyExchange.

### Specializations

- **CurrencyOption** specializes **TreasuryTrade**.
- **ForeignExchangeTrade** specializes **TreasuryTrade**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CurrencyOption` | `0..1` | `RelatedOption` | `ForeignExchangeTrade` | `*` | `ExercisedOption` |
| A2 | `CurrencyOption` | `0..1` | `Option` | `PremiumCalculation` | `1` | `PremiumCalculation` |
| A3 | `CurrencyOption` | `*` | `CurrencyOption` | `OptionDefinition` | `*` | `OptionDefinition` |
| A4 | `CurrencyOption` | `0..1` | `PaymentSourceCurrencyOption` | `PaymentObligation` | `*` | `PremiumSettlement` |
| A5 | `ForeignExchangeTrade` | `0..1` | `CurrencyExchangeForForeignExchangeTrade` | `CurrencyExchange` | `1` | `AgreedRate` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["TreasuryTrade"]
class C1["CurrencyOption"]
class C2["ForeignExchangeTrade"]
class C3["PremiumCalculation"]
class C4["OptionDefinition"]
class C5["PaymentObligation"]
class C6["CurrencyExchange"]
C0 <|-- C1
C0 <|-- C2
C1 "0..1" -- "*" C2 : A1
C1 "0..1" -- "1" C3 : A2
C1 "*" -- "*" C4 : A3
C1 "0..1" -- "*" C5 : A4
C2 "0..1" -- "1" C6 : A5
```

### Render comparison

Both generalizations point to TreasuryTrade. Compared all five numbered associations and checked the premium and agreed-rate endpoints. Several labels sit close together under CurrencyOption.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| CurrencyOption | Currency Option | [bc-05a464018f909a34eedd](../../../business-components/bc-05a464018f909a34eedd.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| OptionDefinition | Option Definition | No exact label in the component index |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| PremiumCalculation | Premium Calculation | [bc-3806a7fcf251ceaa0381](../../../business-components/bc-3806a7fcf251ceaa0381.md) |
| TreasuryTrade | Treasury Trade | [bc-04012b709d851e8b3061](../../../business-components/bc-04012b709d851e8b3061.md), [bc-787f495a1be71f5a3203](../../../business-components/bc-787f495a1be71f5a3203.md) |
