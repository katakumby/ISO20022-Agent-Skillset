---
template: false
document_kind: "business-model-view"
title: "Payments / Obligation"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Obligation"
view_id: "src-000385/03-obligation"
component_names: ["ContactPoint", "DateTimePeriod", "Document", "ForeignExchangeTrade", "Payment", "PaymentObligation", "PaymentTerms"]
source_locations: [{"worksheet": "Obligation", "cells": ["A18", "A19"], "pictures": [{"shape_id": 24602, "store_index": 6, "order": 1, "anchor": "A1:P17", "client_anchor": [2, 0, 0, 0, 0, 15, 724, 16, 11], "sha256": "c79c56d5dc4a31c867b462da829ffdabca18dcf39d12e584ea8381f34f06d0bb"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "c79c56d5dc4a31c867b462da829ffdabca18dcf39d12e584ea8381f34f06d0bb", "transcription_sha256": "4d8de52f776db4cef39d0e0a087538edcc375440961955d672cb8f65505f72a8", "mermaid_sha256": "16be392b708188c2932a4b74efeecc06107f2397b1c74b918c9e35567bd141de", "nodes": 7, "edges": 6, "svg_sha256": "e4469416e8264ce3871816c11acdb6f3e5b237e52b836feaaa7a1556980af1db", "observation": "Compared all five neighbors of PaymentObligation and the additional PaymentTerms to DateTimePeriod association."}]
search_terms: "Payments / Obligation"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / Obligation

**src-000385** · `Payments.xls` · worksheet `Obligation` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A18` — The remittance information is located at a specific location and included in some of the associated documents
- `A19` — The obligation is offset by the payment.

## Picture 1 — shape 24602 at A1:P17

Worksheet drawing order 1. PNG SHA-256 `c79c56d5dc4a31c867b462da829ffdabca18dcf39d12e584ea8381f34f06d0bb`.

Components shown in the picture include PaymentObligation, Payment, PaymentTerms, ForeignExchangeTrade, ContactPoint, Document, DateTimePeriod.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `PaymentObligation` | `*` | `PaymentObligation` | `Payment` | `*` | `PaymentOffset` |
| A2 | `PaymentObligation` | `1` | `RelatedPaymentObligation` | `PaymentTerms` | `1` | `PaymentTerms` |
| A3 | `PaymentObligation` | `*` | `ResultingSettlement` | `ForeignExchangeTrade` | `0..1` | `ExchangeRateInformation` |
| A4 | `PaymentObligation` | `0..1` | `RemittanceRelatedPayment` | `ContactPoint` | `*` | `RemittanceLocation` |
| A5 | `PaymentObligation` | `0..1` | `-` | `Document` | `*` | `AssociatedDocument` |
| A6 | `PaymentTerms` | `1` | `RelatedPaymentTerms` | `DateTimePeriod` | `1` | `PaymentPeriod` |

### Picture observations and limitations

- Both ends linking PaymentTerms to the obligation and period have minus signs. RemittanceLocation also has a minus sign. DateTimePeriod carries the DICO_BusinessComponentsDataTypes package label.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["PaymentObligation"]
class C1["Payment"]
class C2["PaymentTerms"]
class C3["ForeignExchangeTrade"]
class C4["ContactPoint"]
class C5["Document"]
class C6["DateTimePeriod"]
C0 "*" -- "*" C1 : A1
C0 "1" -- "1" C2 : A2
C0 "*" -- "0..1" C3 : A3
C0 "0..1" -- "*" C4 : A4
C0 "0..1" -- "*" C5 : A5
C2 "1" -- "1" C6 : A6
```

### Render comparison

Compared all five neighbors of PaymentObligation and the additional PaymentTerms to DateTimePeriod association.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| Document | Document | [bc-9bb15a8768bf14afb330](../../../business-components/bc-9bb15a8768bf14afb330.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| PaymentTerms | Payment Terms | [bc-5c8400ec3182d5d8c619](../../../business-components/bc-5c8400ec3182d5d8c619.md) |
