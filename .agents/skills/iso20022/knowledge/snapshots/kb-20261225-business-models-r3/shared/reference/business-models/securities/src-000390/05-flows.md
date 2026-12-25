---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / Flows"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Flows"
view_id: "src-000390/05-flows"
component_names: ["BuyIn", "Clearing", "Netting", "Novation", "Obligation", "ObligationFulfilment", "PairOff", "Payment", "PaymentObligation", "Rollover", "SecuritiesClearing", "SecuritiesDeliveryObligation", "SecuritiesOrder", "SecuritiesPostTradeBooking", "SecuritiesSettlement", "SecuritiesTradeExecution", "SecuritiesTransfer"]
source_locations: [{"worksheet": "Flows", "cells": ["A36", "A37", "A38", "A39"], "pictures": [{"shape_id": 52265, "store_index": 9, "order": 1, "anchor": "A1:X35", "client_anchor": [2, 0, 64, 0, 90, 23, 848, 34, 115], "sha256": "2237909a5dd73fbfd538e1ce9f2b967fa4eb090db171c19462ab3b534de70c59"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "2237909a5dd73fbfd538e1ce9f2b967fa4eb090db171c19462ab3b534de70c59", "transcription_sha256": "a15402934eeee9825c4a196c1db9633fc87962d7e7676fb52ee7d86f147c06e3", "mermaid_sha256": "9b8bb28a6fd5586db955bdff02ae394613870bbfb2cd6745773c07c6251d3e31", "nodes": 17, "edges": 24, "svg_sha256": "a38f6b1b09e48173ee6a0e66b273a693286a4462de271ab9354bfd57e528482d", "observation": "Checked both obligation subclasses, eight branches pointing to ObligationFulfilment, the SecuritiesClearing specialization, and the separate booking pair. Source overlap leaves A4 and A5 uncertain at PaymentObligation."}]
search_terms: "Settlement And Reconciliation / Flows"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / Flows

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `Flows` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A36` — Many business processes  lead to one or more obligations.
- `A37` — A securities trade may lead to the obligation to deliver securities for one party and to the obligation to pay a cash amount for the other party.
- `A38` — The obligation is offset fully or partially by an obligation fulfillment
- `A39` — For instance, netting will fulfill a series of obligations and create ("ResultingObligation") a new obligation.

## Picture 1 — shape 52265 at A1:X35

Worksheet drawing order 1. PNG SHA-256 `2237909a5dd73fbfd538e1ce9f2b967fa4eb090db171c19462ab3b534de70c59`.

Components shown in the picture include SecuritiesPostTradeBooking, SecuritiesOrder, Obligation, ObligationFulfilment, PaymentObligation, SecuritiesDeliveryObligation, Payment, SecuritiesTransfer, PairOff, Novation, Clearing, BuyIn, Netting, SecuritiesClearing, Rollover, SecuritiesTradeExecution, SecuritiesSettlement.

### Specializations

- **PaymentObligation** specializes **Obligation**.
- **SecuritiesDeliveryObligation** specializes **Obligation**.
- **Payment** specializes **ObligationFulfilment**.
- **SecuritiesTransfer** specializes **ObligationFulfilment**.
- **PairOff** specializes **ObligationFulfilment**.
- **Netting** specializes **ObligationFulfilment**.
- **Novation** specializes **ObligationFulfilment**.
- **Clearing** specializes **ObligationFulfilment**.
- **BuyIn** specializes **ObligationFulfilment**.
- **Rollover** specializes **ObligationFulfilment**.
- **SecuritiesClearing** specializes **Clearing**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `SecuritiesPostTradeBooking` | `1` | `BookingInstructions` | `SecuritiesOrder` | `0..1` | `RelatedOrder` |
| A2 | `Obligation` | `*` | `ResultingObligation` | `ObligationFulfilment` | `1` | `OriginalObligationProcess` |
| A3 | `Obligation` | `*` | `ObligationOffset` | `ObligationFulfilment` | `0..1` | `Offset` |
| A4 | `PaymentObligation` | `?` | `PaymentObligation` | `SecuritiesTradeExecution` | `1` | `ExecutedSecuritiesTrade` |
| A5 | `PaymentObligation` | `?` | `PaymentObligation` | `Payment` | `*` | `PaymentOffset` |
| A6 | `SecuritiesDeliveryObligation` | `*` | `SecuritiesDeliveryObligation` | `SecuritiesTradeExecution` | `1` | `SecuritiesTradeExecution` |
| A7 | `SecuritiesDeliveryObligation` | `*` | `SecuritiesDeliveryObligation` | `SecuritiesTransfer` | `*` | `SecuritiesTransfer` |
| A8 | `SecuritiesTradeExecution` | `1` | `SecuritiesTradeExecution` | `SecuritiesSettlement` | `*` | `SecuritiesSettlement` |
| A9 | `Payment` | `0..1` | `Payment` | `SecuritiesSettlement` | `1` | `RelatedSecuritiesSettlement` |
| A10 | `SecuritiesTransfer` | `1` | `TransferOperation` | `SecuritiesSettlement` | `0..1` | `RelatedSettlement` |
| A11 | `Novation` | `*` | `Novation` | `SecuritiesClearing` | `0..1` | `SecuritiesClearing` |
| A12 | `Netting` | `*` | `Netting` | `SecuritiesClearing` | `0..1` | `RelatedSecuritiesClearingProcess` |
| A13 | `BuyIn` | `*` | `BuyIn` | `SecuritiesClearing` | `0..1` | `RelatedSecuritiesClearingProcess` |

### Picture observations and limitations

- ResultingObligation and ObligationOffset are separate associations. The upper payment obligation markers overlap the role labels. The booking and order pair appears separately above the obligation network.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["SecuritiesPostTradeBooking"]
class C1["SecuritiesOrder"]
class C2["Obligation"]
class C3["ObligationFulfilment"]
class C4["PaymentObligation"]
class C5["SecuritiesDeliveryObligation"]
class C6["Payment"]
class C7["SecuritiesTransfer"]
class C8["PairOff"]
class C9["Novation"]
class C10["Clearing"]
class C11["BuyIn"]
class C12["Netting"]
class C13["SecuritiesClearing"]
class C14["Rollover"]
class C15["SecuritiesTradeExecution"]
class C16["SecuritiesSettlement"]
C2 <|-- C4
C2 <|-- C5
C3 <|-- C6
C3 <|-- C7
C3 <|-- C8
C3 <|-- C12
C3 <|-- C9
C3 <|-- C10
C3 <|-- C11
C3 <|-- C14
C10 <|-- C13
C0 "1" -- "0..1" C1 : A1
C2 "*" -- "1" C3 : A2
C2 "*" -- "0..1" C3 : A3
C4 "?" -- "1" C15 : A4
C4 "?" -- "*" C6 : A5
C5 "*" -- "1" C15 : A6
C5 "*" -- "*" C7 : A7
C15 "1" -- "*" C16 : A8
C6 "0..1" -- "1" C16 : A9
C7 "1" -- "0..1" C16 : A10
C9 "*" -- "0..1" C13 : A11
C12 "*" -- "0..1" C13 : A12
C11 "*" -- "0..1" C13 : A13
```

### Render comparison

Checked both obligation subclasses, eight branches pointing to ObligationFulfilment, the SecuritiesClearing specialization, and the separate booking pair. Source overlap leaves A4 and A5 uncertain at PaymentObligation.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BuyIn | Buy In | [bc-5b3c24df7aa8aca3f795](../../../business-components/bc-5b3c24df7aa8aca3f795.md) |
| Clearing | Clearing | [bc-9b9891be376cbc502f3b](../../../business-components/bc-9b9891be376cbc502f3b.md) |
| Netting | Netting | [bc-7d7a630fba8f626545ab](../../../business-components/bc-7d7a630fba8f626545ab.md) |
| Novation | Novation | [bc-0e96f08b570b0a3bd67e](../../../business-components/bc-0e96f08b570b0a3bd67e.md) |
| Obligation | Obligation | [bc-8199fdd0a00e229fc300](../../../business-components/bc-8199fdd0a00e229fc300.md), [bc-db778653a5979c2bc27a](../../../business-components/bc-db778653a5979c2bc27a.md) |
| ObligationFulfilment | Obligation Fulfilment | [bc-7f3fc59307f3e665e407](../../../business-components/bc-7f3fc59307f3e665e407.md) |
| PairOff | Pair Off | [bc-8b5c2deb20538dd935f7](../../../business-components/bc-8b5c2deb20538dd935f7.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| Rollover | Rollover | [bc-3498cb1cb4489e19e49f](../../../business-components/bc-3498cb1cb4489e19e49f.md) |
| SecuritiesClearing | Securities Clearing | [bc-4853f303787011afe1ba](../../../business-components/bc-4853f303787011afe1ba.md) |
| SecuritiesDeliveryObligation | Securities Delivery Obligation | [bc-4cc4908fe927e458115a](../../../business-components/bc-4cc4908fe927e458115a.md) |
| SecuritiesOrder | Securities Order | [bc-c938575f0889cb96215f](../../../business-components/bc-c938575f0889cb96215f.md), [bc-e970e1551622c18cea65](../../../business-components/bc-e970e1551622c18cea65.md) |
| SecuritiesPostTradeBooking | Securities Post Trade Booking | [bc-1477a44023817c39abdc](../../../business-components/bc-1477a44023817c39abdc.md) |
| SecuritiesSettlement | Securities Settlement | [bc-18ee94584decdbdc6961](../../../business-components/bc-18ee94584decdbdc6961.md), [bc-1944a7a14593dde46384](../../../business-components/bc-1944a7a14593dde46384.md) |
| SecuritiesTradeExecution | Securities Trade Execution | [bc-854b1f66f9a7836895cf](../../../business-components/bc-854b1f66f9a7836895cf.md) |
| SecuritiesTransfer | Securities Transfer | [bc-17225eaf2b81671def32](../../../business-components/bc-17225eaf2b81671def32.md), [bc-8137c6561b8000e1a45e](../../../business-components/bc-8137c6561b8000e1a45e.md) |
