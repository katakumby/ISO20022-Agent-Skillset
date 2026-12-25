---
template: false
document_kind: "business-model-view"
title: "ExceptionsAndInvestigations / Resolution"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000384"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Resolution"
view_id: "src-000384/03-resolution"
component_names: ["CashEntry", "CashSettlement", "DebitAuthorisation", "DuplicateCase", "InvestigationCase", "InvestigationCaseStatus", "InvestigationResolution", "Payment", "PaymentExecution", "PaymentInvestigationCaseRejection", "PaymentInvestigationCaseResolution", "Reassignment"]
source_locations: [{"worksheet": "Resolution", "cells": ["A36", "B37", "B38", "B39", "B40"], "pictures": [{"shape_id": 10254, "store_index": 6, "order": 1, "anchor": "A1:Y35", "client_anchor": [2, 0, 0, 0, 0, 24, 144, 34, 179], "sha256": "206814dfdd86d529c8ecf4f8b9e54173bdcd5c24f31d305ef565255626362514"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "206814dfdd86d529c8ecf4f8b9e54173bdcd5c24f31d305ef565255626362514", "transcription_sha256": "9359512a8eb62f664f3d3bad70cf41c450600498348f530b628f5d24831515fe", "mermaid_sha256": "230eeaa7df4594629238dfcbd2e25ee777c74b669295dc982763025af62797ed", "nodes": 12, "edges": 15, "svg_sha256": "143d401c974166a9f9dadc073365db78ef0ee4ea4aa0f1db9b1eb2b820f0f6ea", "observation": "Compared the three resolution types, case loop, correction branches and debit authorization link. Check the original near the case node for overlapping labels."}]
search_terms: "Exceptions And Investigations / Resolution"
source_sha256: "efcab838ce9184cdec3996634306ae0d4e9611831e74f3a11a7d46973935bc07"
---

# ExceptionsAndInvestigations / Resolution

**src-000384** · `ExceptionsAndInvestigations.xls` · worksheet `Resolution` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A36` — An investigation case may have several resolutions: 
- `B37` — It can be reassigned to another party
- `B38` — It can be the duplicate of an existing case
- `B39` — It can be rejected
- `B40` — It may generate a corrective action

## Picture 1 — shape 10254 at A1:Y35

Worksheet drawing order 1. PNG SHA-256 `206814dfdd86d529c8ecf4f8b9e54173bdcd5c24f31d305ef565255626362514`.

Components shown in the picture include InvestigationCase, InvestigationResolution, Reassignment, PaymentInvestigationCaseResolution, DuplicateCase, InvestigationCaseStatus, CashSettlement, CashEntry, PaymentExecution, Payment, DebitAuthorisation, PaymentInvestigationCaseRejection.

### Specializations

- **Reassignment** specializes **InvestigationResolution**.
- **PaymentInvestigationCaseResolution** specializes **InvestigationResolution**.
- **DuplicateCase** specializes **InvestigationResolution**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `InvestigationCase` | `*` | `LinkedCase` | `InvestigationCase` | `*` | `OriginalInvestigationCase` |
| A2 | `InvestigationCase` | `0..1` | `ReassignedCase` | `Reassignment` | `0..1` | `Reassignment` |
| A3 | `InvestigationCase` | `0..1` | `InvestigationCase` | `InvestigationResolution` | `*` | `InvestigationResolution` |
| A4 | `InvestigationCase` | `*` | `DuplicatedCase` | `DuplicateCase` | `0..1` | `DuplicateCaseResolution` |
| A5 | `InvestigationCase` | `0..1` | `InvestigationCase` | `InvestigationCaseStatus` | `*` | `Status` |
| A6 | `PaymentInvestigationCaseResolution` | `0..1` | `-` | `CashSettlement` | `0..1` | `CoverCorrection` |
| A7 | `PaymentInvestigationCaseResolution` | `0..1` | `-` | `CashEntry` | `*` | `EntryCorrection` |
| A8 | `PaymentInvestigationCaseResolution` | `0..1` | `-` | `PaymentExecution` | `*` | `PaymentExecutionCorrection` |
| A9 | `PaymentInvestigationCaseResolution` | `0..1` | `-` | `Payment` | `*` | `PaymentCorrection` |
| A10 | `PaymentInvestigationCaseResolution` | `0..1` | `-` | `DebitAuthorisation` | `0..1` | `DebitAuthorisationConfirmation` |
| A11 | `PaymentInvestigationCaseResolution` | `-` | `-` | `PaymentInvestigationCaseRejection` | `-` | `InvestigationCaseRejection` |
| A12 | `Payment` | `0..1` | `AuthorisedReturn` | `DebitAuthorisation` | `0..1` | `RelatedDebitAuthorisation` |

### Picture observations and limitations

- Labels at InvestigationCase converge. Verify the DuplicatedCase and status multiplicities before reliance. OriginalInvestigationCase and InvestigationCaseRejection have minus signs.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["InvestigationCase"]
class C1["InvestigationResolution"]
class C2["Reassignment"]
class C3["PaymentInvestigationCaseResolution"]
class C4["DuplicateCase"]
class C5["InvestigationCaseStatus"]
class C6["CashSettlement"]
class C7["CashEntry"]
class C8["PaymentExecution"]
class C9["Payment"]
class C10["DebitAuthorisation"]
class C11["PaymentInvestigationCaseRejection"]
C1 <|-- C2
C1 <|-- C3
C1 <|-- C4
C0 "*" -- "*" C0 : A1
C0 "0..1" -- "0..1" C2 : A2
C0 "0..1" -- "*" C1 : A3
C0 "*" -- "0..1" C4 : A4
C0 "0..1" -- "*" C5 : A5
C3 "0..1" -- "0..1" C6 : A6
C3 "0..1" -- "*" C7 : A7
C3 "0..1" -- "*" C8 : A8
C3 "0..1" -- "*" C9 : A9
C3 "0..1" -- "0..1" C10 : A10
C3 -- C11 : A11
C9 "0..1" -- "0..1" C10 : A12
```

### Render comparison

Compared the three resolution types, case loop, correction branches and debit authorization link. Check the original near the case node for overlapping labels.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashEntry | Cash Entry | [bc-a8cf407e691b4bb8d6b9](../../../business-components/bc-a8cf407e691b4bb8d6b9.md) |
| CashSettlement | Cash Settlement | [bc-7dd45f7ba002a592b2ff](../../../business-components/bc-7dd45f7ba002a592b2ff.md) |
| DebitAuthorisation | Debit Authorisation | [bc-7d4c858486a8477505a8](../../../business-components/bc-7d4c858486a8477505a8.md) |
| DuplicateCase | Duplicate Case | [bc-40241c353196e86199a4](../../../business-components/bc-40241c353196e86199a4.md) |
| InvestigationCase | Investigation Case | [bc-9efc63142e847d5d3af3](../../../business-components/bc-9efc63142e847d5d3af3.md) |
| InvestigationCaseStatus | Investigation Case Status | [bc-3bd1200e6e0fc77f3d32](../../../business-components/bc-3bd1200e6e0fc77f3d32.md) |
| InvestigationResolution | Investigation Resolution | [bc-88a919216d2cb6d84817](../../../business-components/bc-88a919216d2cb6d84817.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentExecution | Payment Execution | [bc-027dd1dabc8e8fc71c6b](../../../business-components/bc-027dd1dabc8e8fc71c6b.md), [bc-628fc27edc74d7c3213b](../../../business-components/bc-628fc27edc74d7c3213b.md), [bc-83dce28e34155fa33f9c](../../../business-components/bc-83dce28e34155fa33f9c.md) |
| PaymentInvestigationCaseRejection | Payment Investigation Case Rejection | [bc-8d178268c120230b50c1](../../../business-components/bc-8d178268c120230b50c1.md) |
| PaymentInvestigationCaseResolution | Payment Investigation Case Resolution | [bc-8e41c6a7afa8094a9c12](../../../business-components/bc-8e41c6a7afa8094a9c12.md) |
| Reassignment | Reassignment | [bc-a27a9dde4d69fae053e6](../../../business-components/bc-a27a9dde4d69fae053e6.md) |
