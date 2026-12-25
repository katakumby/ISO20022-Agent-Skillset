---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / DocumentParties"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "DocumentParties"
view_id: "src-000391/07-document-parties"
component_names: ["Agreement", "Assignment", "Contract", "Document", "FinancialDocument", "GovernanceRules", "Instalment", "Invoice", "InvoiceFinancingAgreement", "InvoiceFinancingStatus", "Jurisdiction", "PaymentObligation"]
source_locations: [{"worksheet": "DocumentParties", "cells": [], "pictures": [{"shape_id": 38948, "store_index": 10, "order": 1, "anchor": "A1:R39", "client_anchor": [2, 0, 0, 0, 0, 17, 37, 38, 213], "sha256": "fff5a389bf83fa5143a6215e3d54e575b97e8c4a537753299815d2be1d2d7f29"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "fff5a389bf83fa5143a6215e3d54e575b97e8c4a537753299815d2be1d2d7f29", "transcription_sha256": "705df01e6cda534480353eaf6c5f507528d4af2409340f3f07e016af63c2c884", "mermaid_sha256": "af89caaafe778539cbe8ae6142cd4da922aab4a796a22f52bc080cc60074f4ee", "nodes": 12, "edges": 13, "svg_sha256": "f043a8cf9b7494c6c48360f8d90fcf623236f45e6fe268b36893e1c691f234b4", "observation": "Compared the shared InvoiceFinancing render with the DocumentParties transcription. Inheritance and numbered topology agree. The additional roles on A5–A7 depend on this sheet’s association table and have crowded source labels."}]
search_terms: "Commercial Trade / Document Parties"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / DocumentParties

**src-000391** · `CommercialTrade.xls` · worksheet `DocumentParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 38948 at A1:R39

Worksheet drawing order 1. PNG SHA-256 `fff5a389bf83fa5143a6215e3d54e575b97e8c4a537753299815d2be1d2d7f29`.

Components shown in the picture include GovernanceRules, Jurisdiction, Agreement, Document, FinancialDocument, Invoice, InvoiceFinancingAgreement, Contract, Assignment, InvoiceFinancingStatus, PaymentObligation, Instalment.

### Specializations

- **InvoiceFinancingAgreement** specializes **Agreement**.
- **Contract** specializes **Agreement**.
- **FinancialDocument** specializes **Document**.
- **Invoice** specializes **FinancialDocument**.
- **Instalment** specializes **PaymentObligation**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `GovernanceRules` | `1` | `GovernanceRules` | `Jurisdiction` | `1` | `Jurisdiction` |
| A2 | `Jurisdiction` | `0..1` | `Jurisdiction` | `Agreement` | `*` | `RelatedAgreement` |
| A3 | `Document` | `1` | `Document` | `Agreement` | `*` | `Agreement` |
| A4 | `Document` | `*` | `AssociatedDocument` | `PaymentObligation` | `0..1` | `PaymentObligation` |
| A5 | `Invoice` | `1..*` | `Invoice` | `InvoiceFinancingAgreement` | `1` | `InvoiceFinancingTransaction` |
| A6 | `InvoiceFinancingAgreement` | `-` | `FinancingAgreement` | `Assignment` | `-` | `Assignment` |
| A7 | `InvoiceFinancingAgreement` | `*` | `InvoiceFinancingTransaction` | `InvoiceFinancingStatus` | `1` | `InvoiceFinancingStatus` |
| A8 | `Assignment` | `-` | `RelatedAssignment` | `PaymentObligation` | `-` | `PaymentObligation` |

### Picture observations and limitations

- The worksheet title is DocumentParties. The image shows an invoice financing model with the same component names as InvoiceFinancing but additional association labels. The FinancingAgreement and InvoiceFinancingTransaction labels at the central junction crowd one another. The AssociatedDocument asterisk sits on the edge of FinancialDocument.
- Minus signs mark Jurisdiction and RelatedAgreement on their shared line, Document at Agreement and both ends of the two Assignment associations.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["GovernanceRules"]
class C1["Jurisdiction"]
class C2["Agreement"]
class C3["Document"]
class C4["FinancialDocument"]
class C5["Invoice"]
class C6["InvoiceFinancingAgreement"]
class C7["Contract"]
class C8["Assignment"]
class C9["InvoiceFinancingStatus"]
class C10["PaymentObligation"]
class C11["Instalment"]
C2 <|-- C6
C2 <|-- C7
C3 <|-- C4
C4 <|-- C5
C10 <|-- C11
C0 "1" -- "1" C1 : A1
C1 "0..1" -- "*" C2 : A2
C3 "1" -- "*" C2 : A3
C3 "*" -- "0..1" C10 : A4
C5 "1..*" -- "1" C6 : A5
C6 -- C8 : A6
C6 "*" -- "1" C9 : A7
C8 -- C10 : A8
```

### Render comparison

Compared the shared InvoiceFinancing render with the DocumentParties transcription. Inheritance and numbered topology agree. The additional roles on A5–A7 depend on this sheet’s association table and have crowded source labels.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Agreement | Agreement | [bc-ec362d290bd9bb2d6fcb](../../../business-components/bc-ec362d290bd9bb2d6fcb.md) |
| Assignment | Assignment | [bc-b556e20aae62e4ec1602](../../../business-components/bc-b556e20aae62e4ec1602.md) |
| Contract | Contract | [bc-fce8cb3f919c5d240e40](../../../business-components/bc-fce8cb3f919c5d240e40.md) |
| Document | Document | [bc-9bb15a8768bf14afb330](../../../business-components/bc-9bb15a8768bf14afb330.md) |
| FinancialDocument | Financial Document | [bc-60eb63aa9b131f170667](../../../business-components/bc-60eb63aa9b131f170667.md) |
| GovernanceRules | Governance Rules | [bc-b508289df99963904459](../../../business-components/bc-b508289df99963904459.md) |
| Instalment | Instalment | [bc-45a409f655552d1e6dba](../../../business-components/bc-45a409f655552d1e6dba.md) |
| Invoice | Invoice | [bc-486d470ade846a71a268](../../../business-components/bc-486d470ade846a71a268.md), [bc-58d9698dd014ab423e8e](../../../business-components/bc-58d9698dd014ab423e8e.md) |
| InvoiceFinancingAgreement | Invoice Financing Agreement | [bc-7d7111a9e784c6eecb09](../../../business-components/bc-7d7111a9e784c6eecb09.md) |
| InvoiceFinancingStatus | Invoice Financing Status | [bc-910a7eeed4348d97fca5](../../../business-components/bc-910a7eeed4348d97fca5.md) |
| Jurisdiction | Jurisdiction | [bc-fb538eae73e2a352d735](../../../business-components/bc-fb538eae73e2a352d735.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
