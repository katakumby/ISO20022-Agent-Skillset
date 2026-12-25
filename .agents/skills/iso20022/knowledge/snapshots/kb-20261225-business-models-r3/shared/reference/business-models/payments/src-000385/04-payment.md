---
template: false
document_kind: "business-model-view"
title: "Payments / Payment"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Payment"
view_id: "src-000385/04-payment"
component_names: ["CreditInstrument", "CurrencyExchange", "ForeignExchangeTrade", "Payment", "PaymentExecution", "PaymentIdentification", "PaymentObligation", "PaymentStatus", "SettlementTimeRequest", "Tax"]
source_locations: [{"worksheet": "Payment", "cells": ["A26", "A27", "A28"], "pictures": [{"shape_id": 27674, "store_index": 7, "order": 1, "anchor": "A1:S25", "client_anchor": [2, 0, 0, 0, 0, 18, 225, 24, 139], "sha256": "3928087cb4d96f1fc9fcd9db5dd186151e3c81943d3f66eac2033d3bfc61abc8"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "3928087cb4d96f1fc9fcd9db5dd186151e3c81943d3f66eac2033d3bfc61abc8", "transcription_sha256": "24a6f2515d9c64c6f25f6814b63eb438c8447ffd17696654a36a744f3ae97625", "mermaid_sha256": "5280b6a927b3473a208b26618f350751a1c7be5b6bf070c34a8eb647de778f1d", "nodes": 10, "edges": 10, "svg_sha256": "c8cda0fdd6e68a7c930ecf66b4ec69af0ac33bf60daf93e57a97f2a4d2d9d12c", "observation": "Compared the currency and FX connections, PaymentExecution and the lower branches of Payment. Read crowded end labels in the table."}]
search_terms: "Payments / Payment"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / Payment

**src-000385** · `Payments.xls` · worksheet `Payment` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A26` — Payment offsets a PaymentObligation, it is executed through a PaymentExecution and results in a CreditInstrument.
- `A27` — There are 5 ways to make a payment: by debit or credit card, by cheque, cash, by credit transfer or direct debit.
- `A28` — Note that a BulkPayment is the transfer of one amount (debit side) which will be allocated to several creditors (credit side).

## Picture 1 — shape 27674 at A1:S25

Worksheet drawing order 1. PNG SHA-256 `3928087cb4d96f1fc9fcd9db5dd186151e3c81943d3f66eac2033d3bfc61abc8`.

Components shown in the picture include CurrencyExchange, Payment, SettlementTimeRequest, ForeignExchangeTrade, PaymentExecution, PaymentObligation, PaymentStatus, PaymentIdentification, Tax, CreditInstrument.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CurrencyExchange` | `*` | `CurrencyExchange` | `Payment` | `1` | `RelatedPayment` |
| A2 | `CurrencyExchange` | `1` | `AgreedRate` | `ForeignExchangeTrade` | `0..1` | `CurrencyExchangeForForeignExchangeTrade` |
| A3 | `ForeignExchangeTrade` | `0..1` | `ExchangeRateInformation` | `PaymentObligation` | `*` | `ResultingSettlement` |
| A4 | `Payment` | `0..1` | `Payment` | `SettlementTimeRequest` | `0..1` | `SettlementTimeRequest` |
| A5 | `Payment` | `*` | `Payment` | `PaymentExecution` | `1..*` | `PaymentExecution` |
| A6 | `Payment` | `*` | `PaymentOffset` | `PaymentObligation` | `*` | `PaymentObligation` |
| A7 | `Payment` | `0..1` | `Payment` | `PaymentStatus` | `*` | `PaymentStatus` |
| A8 | `Payment` | `1` | `Payment` | `PaymentIdentification` | `*` | `PaymentRelatedIdentifications` |
| A9 | `Payment` | `0..1` | `RelatedPaymentSettlement` | `Tax` | `*` | `TaxOnPayment` |
| A10 | `Payment` | `*` | `RelatedPayment` | `CreditInstrument` | `1..*` | `CreditMethod` |

### Picture observations and limitations

- Several role labels converge below Payment. The Payment end at PaymentIdentification and RelatedPayment at CurrencyExchange carry minus signs. Check the center labels visually if the precise pairing matters.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CurrencyExchange"]
class C1["Payment"]
class C2["SettlementTimeRequest"]
class C3["ForeignExchangeTrade"]
class C4["PaymentExecution"]
class C5["PaymentObligation"]
class C6["PaymentStatus"]
class C7["PaymentIdentification"]
class C8["Tax"]
class C9["CreditInstrument"]
C0 "*" -- "1" C1 : A1
C0 "1" -- "0..1" C3 : A2
C3 "0..1" -- "*" C5 : A3
C1 "0..1" -- "0..1" C2 : A4
C1 "*" -- "1..*" C4 : A5
C1 "*" -- "*" C5 : A6
C1 "0..1" -- "*" C6 : A7
C1 "1" -- "*" C7 : A8
C1 "0..1" -- "*" C8 : A9
C1 "*" -- "1..*" C9 : A10
```

### Render comparison

Compared the currency and FX connections, PaymentExecution and the lower branches of Payment. Read crowded end labels in the table.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CreditInstrument | Credit Instrument | [bc-579f5ee950ec1c0ab38d](../../../business-components/bc-579f5ee950ec1c0ab38d.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentExecution | Payment Execution | [bc-027dd1dabc8e8fc71c6b](../../../business-components/bc-027dd1dabc8e8fc71c6b.md), [bc-628fc27edc74d7c3213b](../../../business-components/bc-628fc27edc74d7c3213b.md), [bc-83dce28e34155fa33f9c](../../../business-components/bc-83dce28e34155fa33f9c.md) |
| PaymentIdentification | Payment Identification | [bc-c0acf5cdcb49e0a94380](../../../business-components/bc-c0acf5cdcb49e0a94380.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| PaymentStatus | Payment Status | [bc-6a7a3d07dc269d1f9490](../../../business-components/bc-6a7a3d07dc269d1f9490.md) |
| SettlementTimeRequest | Settlement Time Request | [bc-d06770486d1fb0240f19](../../../business-components/bc-d06770486d1fb0240f19.md) |
| Tax | Tax | [bc-b7e53c3a57e16730ee76](../../../business-components/bc-b7e53c3a57e16730ee76.md) |
