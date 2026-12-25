---
template: false
document_kind: "business-model-view"
title: "Payments / Execution"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Execution"
view_id: "src-000385/06-execution"
component_names: ["CashAccount", "CashSettlement", "Payment", "PaymentExecution", "PaymentInitiation", "PaymentInstruction", "PaymentProcessing", "Reservation", "ServiceLevel"]
source_locations: [{"worksheet": "Execution", "cells": ["A35", "A36"], "pictures": [{"shape_id": 29722, "store_index": 9, "order": 1, "anchor": "A1:Q33", "client_anchor": [2, 0, 0, 0, 0, 16, 849, 32, 117], "sha256": "93884a9b5f0a8680d6f6affb15d111e009e3a26f732d9430b75d570bcdd91bdc"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "93884a9b5f0a8680d6f6affb15d111e009e3a26f732d9430b75d570bcdd91bdc", "transcription_sha256": "d97e5417ca734288ee113d7ed5f98b6039806084f0a0352db73b6952efcd3f5d", "mermaid_sha256": "e139b9cf8cbe0aaecfa463a164744f427a02c7dd0d8e980cad7b17f063013446", "nodes": 9, "edges": 9, "svg_sha256": "8e53aa6db46673c32a1b4430ef23bb58b56e95481dbfb5fe6e10c8947b42c84e", "observation": "The source joins two branches at one triangle pointing to PaymentExecution. The rendering draws two triangles and a separate Previous / Next link. A5 marks the obscured multiplicity with a question mark. See the table for role placement."}]
search_terms: "Payments / Execution"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / Execution

**src-000385** · `Payments.xls` · worksheet `Execution` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A35` — A PaymentExecution consists in a first PaymentInitiation followed by PaymentInstruction.
- `A36` — To each PaymentInstruction corresponds a SettlementInstruction

## Picture 1 — shape 29722 at A1:Q33

Worksheet drawing order 1. PNG SHA-256 `93884a9b5f0a8680d6f6affb15d111e009e3a26f732d9430b75d570bcdd91bdc`.

Components shown in the picture include PaymentExecution, Payment, PaymentInitiation, PaymentInstruction, PaymentProcessing, CashSettlement, ServiceLevel, CashAccount, Reservation.

### Specializations

- **PaymentInitiation** specializes **PaymentExecution**.
- **PaymentInstruction** specializes **PaymentExecution**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Payment` | `*` | `Payment` | `PaymentExecution` | `1..*` | `PaymentExecution` |
| A2 | `PaymentExecution` | `*` | `Previous` | `PaymentInstruction` | `0..1` | `Next` |
| A3 | `PaymentExecution` | `0..1` | `PaymentExecution` | `PaymentProcessing` | `*` | `ProcessingInstructions` |
| A4 | `PaymentProcessing` | `0..1` | `PaymentProcessing` | `ServiceLevel` | `0..1` | `ServiceLevel` |
| A5 | `PaymentInstruction` | `?` | `SettlementInstruction` | `CashSettlement` | `1` | `RelatedPaymentInstruction` |
| A6 | `CashSettlement` | `0..1` | `RelatedSettlementInstruction` | `CashAccount` | `0..1` | `SettlementAccount` |
| A7 | `CashSettlement` | `*` | `SettlementInstruction` | `Reservation` | `0..1` | `Reservation` |

### Picture observations and limitations

- A5 places SettlementInstruction beside PaymentInstruction and RelatedPaymentInstruction beside CashSettlement. Flow A7 places the roles at opposite ends. The upper multiplicity overlaps the role label here and remains uncertain.
- The generalization to PaymentExecution and the Previous / Next association are separate. The worksheet describes execution in prose. Its wording alone cannot establish that an interbank instruction is mandatory. The Flow notes use “possibly”.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["PaymentExecution"]
class C1["Payment"]
class C2["PaymentInitiation"]
class C3["PaymentInstruction"]
class C4["PaymentProcessing"]
class C5["CashSettlement"]
class C6["ServiceLevel"]
class C7["CashAccount"]
class C8["Reservation"]
C0 <|-- C2
C0 <|-- C3
C1 "*" -- "1..*" C0 : A1
C0 "*" -- "0..1" C3 : A2
C0 "0..1" -- "*" C4 : A3
C4 "0..1" -- "0..1" C6 : A4
C3 "?" -- "1" C5 : A5
C5 "0..1" -- "0..1" C7 : A6
C5 "*" -- "0..1" C8 : A7
```

### Render comparison

The source joins two branches at one triangle pointing to PaymentExecution. The rendering draws two triangles and a separate Previous / Next link. A5 marks the obscured multiplicity with a question mark. See the table for role placement.

## Worked trace to pacs.008.001.14

This comparison uses separate, needs-review evidence. The undated drawing alone cannot establish that a specific publication uses the same component definition.

1. Compare the parent rows for [PaymentInitiation](../../../business-components/bc-81af1f576d0a62b0b06d.md) and [PaymentInstruction](../../../business-components/bc-9f8c7b115d0de238dc20.md). Both give PaymentExecution as parent, consistent with the specialization arrows.
2. For the 2025–2026 Payments Clearing and Settlement workbook, [src-000164, FullBusinessModel!A3109:F3121](../../../business-components/bc-628fc27edc74d7c3213b.md) includes ProcessingInstructions. Compare the other same-name candidates separately.
3. [src-000164, Traces!A189:G189](../../../../../domains/payments/reference/message-sets/payments-clearing-and-settlement/2025-2026/workbooks/src-000164/sheets/03-traces/tbl-0030.md) maps CreditTransferTransaction73.PaymentTypeInformation to PaymentExecution.ProcessingInstructions.
4. Check the transaction context in [src-000163, file pp. 729–730](../../../../../domains/payments/reference/message-sets/payments-clearing-and-settlement/2025-2026/documents/src-000163/sections/section-00534.md) and the tag in [§6.4.2.2, file p. 740](../../../../../domains/payments/reference/message-sets/payments-clearing-and-settlement/2025-2026/documents/src-000163/sections/section-00536.md). [src-000169, XSD line 546](../../../../../domains/payments/reference/messages/pacs.008.001.14/types/type-0078.md) assigns CreditTransferTransaction73 to `CdtTrfTxInf`. [src-000169, XSD line 223](../../../../../domains/payments/reference/messages/pacs.008.001.14/types/type-0033.md) allows zero or one `PmtTpInf` per transaction.
5. Apply [src-000163, §6.3 C32 PaymentTypeInformationRule, file p. 714](../../../../../domains/payments/reference/message-sets/payments-clearing-and-settlement/2025-2026/documents/src-000163/sections/section-00522.md). When `GrpHdr/PmtTpInf` is present, `CdtTrfTxInf/PmtTpInf` must be absent from every transaction. The diagram does not establish this message constraint.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashAccount | Cash Account | [bc-4fda8c00d9da8ef77776](../../../business-components/bc-4fda8c00d9da8ef77776.md), [bc-e21b6d430ffd51b4fbe4](../../../business-components/bc-e21b6d430ffd51b4fbe4.md) |
| CashSettlement | Cash Settlement | [bc-7dd45f7ba002a592b2ff](../../../business-components/bc-7dd45f7ba002a592b2ff.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentExecution | Payment Execution | [bc-027dd1dabc8e8fc71c6b](../../../business-components/bc-027dd1dabc8e8fc71c6b.md), [bc-628fc27edc74d7c3213b](../../../business-components/bc-628fc27edc74d7c3213b.md), [bc-83dce28e34155fa33f9c](../../../business-components/bc-83dce28e34155fa33f9c.md) |
| PaymentInitiation | Payment Initiation | [bc-81af1f576d0a62b0b06d](../../../business-components/bc-81af1f576d0a62b0b06d.md) |
| PaymentInstruction | Payment Instruction | [bc-9f8c7b115d0de238dc20](../../../business-components/bc-9f8c7b115d0de238dc20.md) |
| PaymentProcessing | Payment Processing | [bc-2c923e51e704fadd1047](../../../business-components/bc-2c923e51e704fadd1047.md) |
| Reservation | Reservation | [bc-a7da91411252b21f14f7](../../../business-components/bc-a7da91411252b21f14f7.md) |
| ServiceLevel | Service Level | [bc-ac99fa22fb8802ce323f](../../../business-components/bc-ac99fa22fb8802ce323f.md) |
