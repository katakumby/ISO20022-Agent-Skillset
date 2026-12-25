---
template: false
document_kind: "business-model-view"
title: "ExceptionsAndInvestigations / Case"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000384"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Case"
view_id: "src-000384/02-case"
component_names: ["Assignee", "Assigner", "CaseCreator", "CashEntry", "InvestigationCase", "InvestigationCaseStatus", "InvestigationPartyRole", "Payment", "PaymentExecution", "PaymentInvestigationCase", "PaymentStatus", "StatusOriginator"]
source_locations: [{"worksheet": "Case", "cells": ["A31"], "pictures": [{"shape_id": 9230, "store_index": 5, "order": 1, "anchor": "A1:R30", "client_anchor": [2, 0, 0, 0, 0, 17, 336, 29, 128], "sha256": "c0b1411fc9453e95a735073643513af469391c44960ebb42b9a7a9ab0e95fab6"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "c0b1411fc9453e95a735073643513af469391c44960ebb42b9a7a9ab0e95fab6", "transcription_sha256": "1dc2058c4fbcfe11c81d01d029229b4b12d370a036c61636046b1f8971bfa781", "mermaid_sha256": "f50f774587dea6cfab213dde6e45a2a4a155d14a69ca38a8d92270916c96b930", "nodes": 12, "edges": 13, "svg_sha256": "df54a17c3bb3c3341eb59d63245851f09c8b40ddca6afb6f89c3720f895a6690", "observation": "Checked party subtypes, case loop and four PaymentInvestigationCase branches. Some source labels converge at the latter."}]
search_terms: "Exceptions And Investigations / Case"
source_sha256: "efcab838ce9184cdec3996634306ae0d4e9611831e74f3a11a7d46973935bc07"
---

# ExceptionsAndInvestigations / Case

**src-000384** · `ExceptionsAndInvestigations.xls` · worksheet `Case` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A31` — A Payment investigation case is a specialisation of an investigation case. It may contain information on a payment or on a payment execution or on the account entry.

## Picture 1 — shape 9230 at A1:R30

Worksheet drawing order 1. PNG SHA-256 `c0b1411fc9453e95a735073643513af469391c44960ebb42b9a7a9ab0e95fab6`.

Components shown in the picture include InvestigationPartyRole, InvestigationCase, Assigner, Assignee, StatusOriginator, CaseCreator, PaymentInvestigationCase, InvestigationCaseStatus, CashEntry, Payment, PaymentExecution, PaymentStatus.

### Specializations

- **Assigner** specializes **InvestigationPartyRole**.
- **Assignee** specializes **InvestigationPartyRole**.
- **StatusOriginator** specializes **InvestigationPartyRole**.
- **CaseCreator** specializes **InvestigationPartyRole**.
- **PaymentInvestigationCase** specializes **InvestigationCase**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `InvestigationPartyRole` | `*` | `InvestigationPartyRole` | `InvestigationCase` | `*` | `InvestigationCase` |
| A2 | `InvestigationCase` | `*` | `LinkedCase` | `InvestigationCase` | `*` | `OriginalInvestigationCase` |
| A3 | `InvestigationCase` | `0..1` | `InvestigationCase` | `InvestigationCaseStatus` | `*` | `Status` |
| A4 | `PaymentInvestigationCase` | `0..1` | `RelatedInvestigationCase` | `CashEntry` | `*` | `UnderlyingCashEntry` |
| A5 | `PaymentInvestigationCase` | `0..1` | `RelatedInvestigationCase` | `PaymentExecution` | `1` | `UnderlyingInstruction` |
| A6 | `PaymentInvestigationCase` | `0..1` | `RelatedInvestigationCase` | `PaymentStatus` | `*` | `PaymentStatus` |
| A7 | `PaymentInvestigationCase` | `0..1` | `RelatedInvestigationCase` | `Payment` | `*` | `UnderlyingPayment` |
| A8 | `Payment` | `0..1` | `Payment` | `PaymentStatus` | `*` | `PaymentStatus` |

### Picture observations and limitations

- The OriginalInvestigationCase end and the PaymentStatus end facing PaymentInvestigationCase carry minus signs. Several RelatedInvestigationCase labels overlap.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["InvestigationPartyRole"]
class C1["InvestigationCase"]
class C2["Assigner"]
class C3["Assignee"]
class C4["StatusOriginator"]
class C5["CaseCreator"]
class C6["PaymentInvestigationCase"]
class C7["InvestigationCaseStatus"]
class C8["CashEntry"]
class C9["Payment"]
class C10["PaymentExecution"]
class C11["PaymentStatus"]
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
C0 <|-- C5
C1 <|-- C6
C0 "*" -- "*" C1 : A1
C1 "*" -- "*" C1 : A2
C1 "0..1" -- "*" C7 : A3
C6 "0..1" -- "*" C8 : A4
C6 "0..1" -- "1" C10 : A5
C6 "0..1" -- "*" C11 : A6
C6 "0..1" -- "*" C9 : A7
C9 "0..1" -- "*" C11 : A8
```

### Render comparison

Checked party subtypes, case loop and four PaymentInvestigationCase branches. Some source labels converge at the latter.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Assignee | Assignee | [bc-1ec1475160cd0733f6be](../../../business-components/bc-1ec1475160cd0733f6be.md) |
| Assigner | Assigner | [bc-588aed8c4dae73dfd777](../../../business-components/bc-588aed8c4dae73dfd777.md) |
| CaseCreator | Case Creator | [bc-ec1f7e19be1daf3ebdf7](../../../business-components/bc-ec1f7e19be1daf3ebdf7.md) |
| CashEntry | Cash Entry | [bc-a8cf407e691b4bb8d6b9](../../../business-components/bc-a8cf407e691b4bb8d6b9.md) |
| InvestigationCase | Investigation Case | [bc-9efc63142e847d5d3af3](../../../business-components/bc-9efc63142e847d5d3af3.md) |
| InvestigationCaseStatus | Investigation Case Status | [bc-3bd1200e6e0fc77f3d32](../../../business-components/bc-3bd1200e6e0fc77f3d32.md) |
| InvestigationPartyRole | Investigation Party Role | [bc-1fae73b60388342d01aa](../../../business-components/bc-1fae73b60388342d01aa.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentExecution | Payment Execution | [bc-027dd1dabc8e8fc71c6b](../../../business-components/bc-027dd1dabc8e8fc71c6b.md), [bc-628fc27edc74d7c3213b](../../../business-components/bc-628fc27edc74d7c3213b.md), [bc-83dce28e34155fa33f9c](../../../business-components/bc-83dce28e34155fa33f9c.md) |
| PaymentInvestigationCase | Payment Investigation Case | [bc-02489e4f730022c8106b](../../../business-components/bc-02489e4f730022c8106b.md) |
| PaymentStatus | Payment Status | [bc-6a7a3d07dc269d1f9490](../../../business-components/bc-6a7a3d07dc269d1f9490.md) |
| StatusOriginator | Status Originator | [bc-0fb58fe9d8b36792def5](../../../business-components/bc-0fb58fe9d8b36792def5.md) |
