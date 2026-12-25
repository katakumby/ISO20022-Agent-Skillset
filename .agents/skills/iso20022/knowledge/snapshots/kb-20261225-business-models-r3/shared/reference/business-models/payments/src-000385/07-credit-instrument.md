---
template: false
document_kind: "business-model-view"
title: "Payments / CreditInstrument"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "CreditInstrument"
view_id: "src-000385/07-credit-instrument"
component_names: ["BookEntry", "CashAccount", "CashDelivery", "Cheque", "ChequeIssue", "ChequePartyRole", "CreditInstrument", "Drawee", "Drawer", "Payee", "Payment"]
source_locations: [{"worksheet": "CreditInstrument", "cells": ["A34"], "pictures": [{"shape_id": 31770, "store_index": 10, "order": 1, "anchor": "A1:R34", "client_anchor": [2, 0, 0, 0, 0, 17, 587, 33, 0], "sha256": "4e7a59a0128853cd0a3f17f4b287f04e7f8afa30475f60ec56958e1f74ee11ca"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "4e7a59a0128853cd0a3f17f4b287f04e7f8afa30475f60ec56958e1f74ee11ca", "transcription_sha256": "341d792382e0322ed2956f79c2856404d607acf3eedec0dd8bbf8fca86f41a70", "mermaid_sha256": "79046702cb93014441ebbbdcf265a5657662c622a4d26c10e77122891b02b0db", "nodes": 11, "edges": 10, "svg_sha256": "196e2c7e1c252df0acd76185d705c7543c79ed55eb45fe91dcd243a71280d1d2", "observation": "Compared the three credit methods, ChequeIssue branch and three ChequePartyRole subtypes."}]
search_terms: "Payments / Credit Instrument"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / CreditInstrument

**src-000385** · `Payments.xls` · worksheet `CreditInstrument` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A34` — At the end of the payment, the beneficiary may receive an amount of cash, an entry on its account or a cheque.

## Picture 1 — shape 31770 at A1:R34

Worksheet drawing order 1. PNG SHA-256 `4e7a59a0128853cd0a3f17f4b287f04e7f8afa30475f60ec56958e1f74ee11ca`.

Components shown in the picture include Payment, CreditInstrument, CashDelivery, BookEntry, ChequeIssue, Cheque, ChequePartyRole, CashAccount, Drawer, Drawee, Payee.

### Specializations

- **CashDelivery** specializes **CreditInstrument**.
- **BookEntry** specializes **CreditInstrument**.
- **ChequeIssue** specializes **CreditInstrument**.
- **Drawer** specializes **ChequePartyRole**.
- **Drawee** specializes **ChequePartyRole**.
- **Payee** specializes **ChequePartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Payment` | `*` | `RelatedPayment` | `CreditInstrument` | `1..*` | `CreditMethod` |
| A2 | `ChequeIssue` | `1` | `ChequeDelivery` | `Cheque` | `1` | `Cheque` |
| A3 | `Cheque` | `*` | `Cheque` | `ChequePartyRole` | `*` | `ChequePartyRole` |
| A4 | `Cheque` | `*` | `Cheque` | `CashAccount` | `1` | `CashAccount` |

### Picture observations and limitations

- Minus signs mark both ends of the Cheque and CashAccount connection.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Payment"]
class C1["CreditInstrument"]
class C2["CashDelivery"]
class C3["BookEntry"]
class C4["ChequeIssue"]
class C5["Cheque"]
class C6["ChequePartyRole"]
class C7["CashAccount"]
class C8["Drawer"]
class C9["Drawee"]
class C10["Payee"]
C1 <|-- C2
C1 <|-- C3
C1 <|-- C4
C6 <|-- C8
C6 <|-- C9
C6 <|-- C10
C0 "*" -- "1..*" C1 : A1
C4 "1" -- "1" C5 : A2
C5 "*" -- "*" C6 : A3
C5 "*" -- "1" C7 : A4
```

### Render comparison

Compared the three credit methods, ChequeIssue branch and three ChequePartyRole subtypes.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BookEntry | Book Entry | [bc-1304bfae3040934140ed](../../../business-components/bc-1304bfae3040934140ed.md) |
| CashAccount | Cash Account | [bc-4fda8c00d9da8ef77776](../../../business-components/bc-4fda8c00d9da8ef77776.md), [bc-e21b6d430ffd51b4fbe4](../../../business-components/bc-e21b6d430ffd51b4fbe4.md) |
| CashDelivery | Cash Delivery | [bc-8e7414c0ad88dda5d75b](../../../business-components/bc-8e7414c0ad88dda5d75b.md) |
| Cheque | Cheque | [bc-5e807a141ab7d821e99a](../../../business-components/bc-5e807a141ab7d821e99a.md) |
| ChequeIssue | Cheque Issue | [bc-6c53c6ee480b33313279](../../../business-components/bc-6c53c6ee480b33313279.md) |
| ChequePartyRole | Cheque Party Role | [bc-9cd3d94c9185ae896f62](../../../business-components/bc-9cd3d94c9185ae896f62.md) |
| CreditInstrument | Credit Instrument | [bc-579f5ee950ec1c0ab38d](../../../business-components/bc-579f5ee950ec1c0ab38d.md) |
| Drawee | Drawee | [bc-35176fa787bc69273963](../../../business-components/bc-35176fa787bc69273963.md) |
| Drawer | Drawer | [bc-56afba093e8738c0c1a3](../../../business-components/bc-56afba093e8738c0c1a3.md) |
| Payee | Payee | [bc-ecb55e2a13a15c963f65](../../../business-components/bc-ecb55e2a13a15c963f65.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
