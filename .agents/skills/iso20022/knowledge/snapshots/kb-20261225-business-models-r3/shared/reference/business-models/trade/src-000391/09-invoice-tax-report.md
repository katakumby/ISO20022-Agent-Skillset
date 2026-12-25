---
template: false
document_kind: "business-model-view"
title: "CommercialTrade / InvoiceTaxReport"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "InvoiceTaxReport"
view_id: "src-000391/09-invoice-tax-report"
component_names: ["BuyerRole", "CommercialTrade", "CommercialTradePartyRole", "CommercialTradeSettlement", "CurrencyExchange", "Document", "Payment", "PaymentIdentification", "Tax", "TaxPartyRole", "TaxPayer", "Trade", "TradePartyRole"]
source_locations: [{"worksheet": "InvoiceTaxReport", "cells": [], "pictures": [{"shape_id": 41987, "store_index": 12, "order": 1, "anchor": "A1:P32", "client_anchor": [2, 0, 0, 0, 0, 15, 742, 31, 53], "sha256": "df23fb48c4dd2d22136e5bcb66c128f9b885354b8433baab0314f3352ff06b86"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "df23fb48c4dd2d22136e5bcb66c128f9b885354b8433baab0314f3352ff06b86", "transcription_sha256": "a7a6cd1d7c82e828810d2fb4278150bd54c29197cb7af23e9ca8d2f4dbbf62b8", "mermaid_sha256": "ad4923ca5a8bd5d8297b0bd6d4f9b4a47e7b4ceedb804d9ac7ddf021ed075f0e", "nodes": 13, "edges": 14, "svg_sha256": "6d2392a5f7858f09b6ec81303094d78c9867bb38ed18491bec04fd0ea3cd1241", "observation": "Checked CommercialTrade and party generalizations, the settlement path to Payment and the Tax links via A7 and A9. No multiplicities are shown. RelatedPaymentSettlement overlaps the source connector."}]
search_terms: "Commercial Trade / Invoice Tax Report"
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
---

# CommercialTrade / InvoiceTaxReport

**src-000391** · `CommercialTrade.xls` · worksheet `InvoiceTaxReport` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 41987 at A1:P32

Worksheet drawing order 1. PNG SHA-256 `df23fb48c4dd2d22136e5bcb66c128f9b885354b8433baab0314f3352ff06b86`.

Components shown in the picture include Trade, TradePartyRole, Document, CommercialTrade, CommercialTradePartyRole, BuyerRole, CommercialTradeSettlement, PaymentIdentification, Payment, Tax, TaxPartyRole, CurrencyExchange, TaxPayer.

### Specializations

- **CommercialTrade** specializes **Trade**.
- **CommercialTradePartyRole** specializes **TradePartyRole**.
- **BuyerRole** specializes **TradePartyRole**.
- **TaxPayer** specializes **TaxPartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Trade` | `-` | `-` | `TradePartyRole` | `-` | `-` |
| A2 | `Document` | `-` | `-` | `CommercialTrade` | `-` | `-` |
| A3 | `CommercialTrade` | `-` | `-` | `CommercialTradePartyRole` | `-` | `PartyRole` |
| A4 | `CommercialTrade` | `-` | `TradeSettlement` | `CommercialTradeSettlement` | `-` | `-` |
| A5 | `CommercialTradeSettlement` | `-` | `TradeSettlement` | `Payment` | `-` | `-` |
| A6 | `Payment` | `-` | `-` | `PaymentIdentification` | `-` | `-` |
| A7 | `Payment` | `-` | `RelatedPaymentSettlement` | `Tax` | `-` | `TaxOnPayment` |
| A8 | `Payment` | `-` | `-` | `CurrencyExchange` | `-` | `-` |
| A9 | `CurrencyExchange` | `-` | `-` | `Tax` | `-` | `-` |
| A10 | `Tax` | `-` | `-` | `TaxPartyRole` | `-` | `PartyRole` |

### Picture observations and limitations

- The image omits multiplicities. One TradeSettlement label is below CommercialTrade and another is below CommercialTradeSettlement. The RelatedPaymentSettlement label overlaps the line to Tax.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Trade"]
class C1["TradePartyRole"]
class C2["Document"]
class C3["CommercialTrade"]
class C4["CommercialTradePartyRole"]
class C5["BuyerRole"]
class C6["CommercialTradeSettlement"]
class C7["PaymentIdentification"]
class C8["Payment"]
class C9["Tax"]
class C10["TaxPartyRole"]
class C11["CurrencyExchange"]
class C12["TaxPayer"]
C0 <|-- C3
C1 <|-- C4
C1 <|-- C5
C10 <|-- C12
C0 -- C1 : A1
C2 -- C3 : A2
C3 -- C4 : A3
C3 -- C6 : A4
C6 -- C8 : A5
C8 -- C7 : A6
C8 -- C9 : A7
C8 -- C11 : A8
C11 -- C9 : A9
C9 -- C10 : A10
```

### Render comparison

Checked CommercialTrade and party generalizations, the settlement path to Payment and the Tax links via A7 and A9. No multiplicities are shown. RelatedPaymentSettlement overlaps the source connector.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BuyerRole | Buyer Role | [bc-8659e61482c75ca2ca07](../../../business-components/bc-8659e61482c75ca2ca07.md) |
| CommercialTrade | Commercial Trade | [bc-e2fa25cc2885e32f71d4](../../../business-components/bc-e2fa25cc2885e32f71d4.md) |
| CommercialTradePartyRole | Commercial Trade Party Role | [bc-4cb85948e8ddd04cd02f](../../../business-components/bc-4cb85948e8ddd04cd02f.md) |
| CommercialTradeSettlement | Commercial Trade Settlement | [bc-f0b2f193dfa4f95cec2e](../../../business-components/bc-f0b2f193dfa4f95cec2e.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| Document | Document | [bc-9bb15a8768bf14afb330](../../../business-components/bc-9bb15a8768bf14afb330.md) |
| Payment | Payment | [bc-d4f6ac96433338200303](../../../business-components/bc-d4f6ac96433338200303.md) |
| PaymentIdentification | Payment Identification | [bc-c0acf5cdcb49e0a94380](../../../business-components/bc-c0acf5cdcb49e0a94380.md) |
| Tax | Tax | [bc-b7e53c3a57e16730ee76](../../../business-components/bc-b7e53c3a57e16730ee76.md) |
| TaxPartyRole | Tax Party Role | [bc-06dee081033876e21a9e](../../../business-components/bc-06dee081033876e21a9e.md) |
| TaxPayer | Tax Payer | [bc-7c17c3caaa230b9b89c4](../../../business-components/bc-7c17c3caaa230b9b89c4.md) |
| Trade | Trade | [bc-cc9845c2381b043b1f6b](../../../business-components/bc-cc9845c2381b043b1f6b.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
