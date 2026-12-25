---
template: false
document_kind: "business-model-view"
title: "Payments / Flow"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Flow"
view_id: "src-000385/02-flow"
component_names: ["BookEntry", "BulkPayment", "CardPayment", "CashDelivery", "CashDeposit", "CashEntry", "CashSettlement", "ChequeIssue", "ChequePayment", "CreditInstrument", "CreditTransfer", "DirectDebit", "IndividualPayment", "Obligation", "ObligationFulfilment", "Payment", "PaymentExecution", "PaymentInitiation", "PaymentInstruction", "PaymentObligation"]
source_locations: [{"worksheet": "Flow", "cells": ["A31", "A32", "A33", "A34", "A35"], "pictures": [{"shape_id": 26650, "store_index": 5, "order": 1, "anchor": "A1:V30", "client_anchor": [2, 0, 0, 0, 0, 21, 524, 29, 235], "sha256": "f882596e5454aa63cddc843d2e046e8c4d56ec7cc5f7310c10eb4d8740c5e52b"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "f882596e5454aa63cddc843d2e046e8c4d56ec7cc5f7310c10eb4d8740c5e52b", "transcription_sha256": "3cf5bb52aa147875cc047cdc3a25d0eb6e9e70a2285da6776c8c58073d68ba7b", "mermaid_sha256": "a83eb9d10db8f8b79fe4337d4984c219c8eb1fa670eb9ff8947b9a57befe759e", "nodes": 20, "edges": 24, "svg_sha256": "c778e5088196919392c860439c7b8f7bd1c07b8582f5e7ee219bf4256a9fc34a", "observation": "Compared the five IndividualPayment children and three CreditInstrument children. The three BookEntry edges run close together. Role pairing is uncertain in the source."}]
search_terms: "Payments / Flow"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / Flow

**src-000385** · `Payments.xls` · worksheet `Flow` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A31` — A PaymentObligation is the result of many transactions (Settlement of an FX Trade, Charges to be paid, Payment of Securities…) and is fulfilled by a Payment.
- `A32` — A Payment may be an IndividualPayment or a group of payments, that is a BulkPayment.
- `A33` — An IndividualPayment can be of 5 types and  will result in 3 types of CreditMethod
- `A34` — Each Payment (Bulk or Individual) must be executed first through a PaymentInitiation process (Customer to Bank) 
- `A35` — and possibly through one or more PaymentInstruction

## Picture 1 — shape 26650 at A1:V30

Worksheet drawing order 1. PNG SHA-256 `f882596e5454aa63cddc843d2e046e8c4d56ec7cc5f7310c10eb4d8740c5e52b`.

Components shown in the picture include Obligation, ObligationFulfilment, PaymentObligation, Payment, PaymentExecution, CreditInstrument, BulkPayment, IndividualPayment, PaymentInitiation, PaymentInstruction, ChequeIssue, BookEntry, DirectDebit, CardPayment, CreditTransfer, CashDeposit, ChequePayment, CashSettlement, CashDelivery, CashEntry.

### Specializations

- **PaymentObligation** specializes **Obligation**.
- **Payment** specializes **ObligationFulfilment**.
- **BulkPayment** specializes **Payment**.
- **IndividualPayment** specializes **Payment**.
- **DirectDebit** specializes **IndividualPayment**.
- **CardPayment** specializes **IndividualPayment**.
- **CreditTransfer** specializes **IndividualPayment**.
- **CashDeposit** specializes **IndividualPayment**.
- **ChequePayment** specializes **IndividualPayment**.
- **PaymentInitiation** specializes **PaymentExecution**.
- **PaymentInstruction** specializes **PaymentExecution**.
- **CashDelivery** specializes **CreditInstrument**.
- **ChequeIssue** specializes **CreditInstrument**.
- **BookEntry** specializes **CreditInstrument**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Obligation` | `-` | `ObligationOffset` | `ObligationFulfilment` | `-` | `Offset` |
| A2 | `PaymentObligation` | `?` | `PaymentObligation` | `Payment` | `?` | `PaymentOffset` |
| A3 | `Payment` | `*` | `RelatedPayment` | `CreditInstrument` | `1..*` | `CreditMethod` |
| A4 | `Payment` | `*` | `Payment` | `PaymentExecution` | `1..*` | `PaymentExecution` |
| A5 | `BulkPayment` | `0..1` | `BulkPayment` | `IndividualPayment` | `*` | `Groups` |
| A6 | `PaymentExecution` | `*` | `Previous` | `PaymentInstruction` | `0..1` | `Next` |
| A7 | `PaymentInstruction` | `1` | `RelatedPaymentInstruction` | `CashSettlement` | `1` | `SettlementInstruction` |
| A8 | `BookEntry` | `0..1` | `CreditRelatedBookEntry` | `CashEntry` | `*` | `CreditEntry` |
| A9 | `BookEntry` | `0..1` | `DebitRelatedBookEntry` | `CashEntry` | `*` | `DebitEntry` |
| A10 | `BookEntry` | `0..1` | `-` | `CashEntry` | `1..*` | `CashEntry` |

### Picture observations and limitations

- A7 places RelatedPaymentInstruction beside PaymentInstruction and SettlementInstruction beside CashSettlement. Compare Execution A5 before interpreting these roles.
- The name Flow describes a static view of components. The overlapping labels on the BookEntry connections make role pairing uncertain. Compare CreditInstrument and Obligation separately.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Obligation"]
class C1["ObligationFulfilment"]
class C2["PaymentObligation"]
class C3["Payment"]
class C4["PaymentExecution"]
class C5["CreditInstrument"]
class C6["BulkPayment"]
class C7["IndividualPayment"]
class C8["PaymentInitiation"]
class C9["PaymentInstruction"]
class C10["ChequeIssue"]
class C11["BookEntry"]
class C12["DirectDebit"]
class C13["CardPayment"]
class C14["CreditTransfer"]
class C15["CashDeposit"]
class C16["ChequePayment"]
class C17["CashSettlement"]
class C18["CashDelivery"]
class C19["CashEntry"]
C0 <|-- C2
C1 <|-- C3
C3 <|-- C6
C3 <|-- C7
C7 <|-- C12
C7 <|-- C13
C7 <|-- C14
C7 <|-- C15
C7 <|-- C16
C4 <|-- C8
C4 <|-- C9
C5 <|-- C18
C5 <|-- C10
C5 <|-- C11
C0 -- C1 : A1
C2 "?" -- "?" C3 : A2
C3 "*" -- "1..*" C5 : A3
C3 "*" -- "1..*" C4 : A4
C6 "0..1" -- "*" C7 : A5
C4 "*" -- "0..1" C9 : A6
C9 "1" -- "1" C17 : A7
C11 "0..1" -- "*" C19 : A8
C11 "0..1" -- "*" C19 : A9
C11 "0..1" -- "1..*" C19 : A10
```

### Render comparison

Compared the five IndividualPayment children and three CreditInstrument children. The three BookEntry edges run close together. Role pairing is uncertain in the source.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BookEntry | Book Entry | [bc-1304bfae3040934140ed](../../../business-components/bc-1304bfae3040934140ed.md) |
| BulkPayment | Bulk Payment | [bc-f38a33cc5505f0ebbd97](../../../business-components/bc-f38a33cc5505f0ebbd97.md) |
| CardPayment | Card Payment | [bc-42296509587ff44fc92e](../../../business-components/bc-42296509587ff44fc92e.md) |
| CashDelivery | Cash Delivery | [bc-8e7414c0ad88dda5d75b](../../../business-components/bc-8e7414c0ad88dda5d75b.md) |
| CashDeposit | Cash Deposit | [bc-86bd5049c907f0131402](../../../business-components/bc-86bd5049c907f0131402.md) |
| CashEntry | Cash Entry | [bc-a8cf407e691b4bb8d6b9](../../../business-components/bc-a8cf407e691b4bb8d6b9.md) |
| CashSettlement | Cash Settlement | [bc-7dd45f7ba002a592b2ff](../../../business-components/bc-7dd45f7ba002a592b2ff.md) |
| ChequeIssue | Cheque Issue | [bc-6c53c6ee480b33313279](../../../business-components/bc-6c53c6ee480b33313279.md) |
| ChequePayment | Cheque Payment | [bc-a2c839359ba902586364](../../../business-components/bc-a2c839359ba902586364.md) |
| CreditInstrument | Credit Instrument | [bc-579f5ee950ec1c0ab38d](../../../business-components/bc-579f5ee950ec1c0ab38d.md) |
| CreditTransfer | Credit Transfer | [bc-ff0b78ca0e1c64f1ebfc](../../../business-components/bc-ff0b78ca0e1c64f1ebfc.md) |
| DirectDebit | Direct Debit | [bc-c520e9c507a5ebd5a619](../../../business-components/bc-c520e9c507a5ebd5a619.md) |
| IndividualPayment | Individual Payment | [bc-f8ffde0f20b79947db16](../../../business-components/bc-f8ffde0f20b79947db16.md) |
| Obligation | Obligation | [bc-8199fdd0a00e229fc300](../../../business-components/bc-8199fdd0a00e229fc300.md), [bc-db778653a5979c2bc27a](../../../business-components/bc-db778653a5979c2bc27a.md) |
| ObligationFulfilment | Obligation Fulfilment | [bc-7f3fc59307f3e665e407](../../../business-components/bc-7f3fc59307f3e665e407.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentExecution | Payment Execution | [bc-027dd1dabc8e8fc71c6b](../../../business-components/bc-027dd1dabc8e8fc71c6b.md), [bc-628fc27edc74d7c3213b](../../../business-components/bc-628fc27edc74d7c3213b.md), [bc-83dce28e34155fa33f9c](../../../business-components/bc-83dce28e34155fa33f9c.md) |
| PaymentInitiation | Payment Initiation | [bc-81af1f576d0a62b0b06d](../../../business-components/bc-81af1f576d0a62b0b06d.md) |
| PaymentInstruction | Payment Instruction | [bc-9f8c7b115d0de238dc20](../../../business-components/bc-9f8c7b115d0de238dc20.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
