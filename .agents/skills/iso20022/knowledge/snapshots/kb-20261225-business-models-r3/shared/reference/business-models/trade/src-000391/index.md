---
template: false
document_kind: "business-model-workbook"
title: "CommercialTrade.xls business model"
review_status: "needs-review"
domain: "trade"
collection: "business_model"
source_ids: ["src-000391"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
workbook_counts: {"sheets": 9, "topics": 8, "text_cells": 29, "picture_occurrences": 18, "topic_pictures": 8, "unplaced": 0, "picture_only_topics": 3, "associations": 74, "specializations": 54}
source_locations: [{"worksheet": "Introduction", "cells": ["A1", "A2", "A3", "A5", "A6", "A8", "B9", "C9", "C10", "C11", "B15", "C15", "C16"], "pictures": [{"shape_id": 33056, "store_index": 1, "order": 1, "anchor": "C17:C38", "client_anchor": [2, 2, 341, 16, 64, 2, 341, 37, 149], "sha256": "972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22"}, {"shape_id": 33057, "store_index": 2, "order": 2, "anchor": "C8:C13", "client_anchor": [2, 2, 417, 7, 266, 2, 417, 12, 235], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 33058, "store_index": 2, "order": 3, "anchor": "C8:C13", "client_anchor": [2, 2, 417, 7, 266, 2, 417, 12, 235], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 33059, "store_index": 1, "order": 4, "anchor": "C16:C37", "client_anchor": [2, 2, 341, 15, 64, 2, 341, 36, 149], "sha256": "972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22"}, {"shape_id": 33060, "store_index": 2, "order": 5, "anchor": "C8:C13", "client_anchor": [2, 2, 417, 7, 0, 2, 417, 12, 192], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 33061, "store_index": 2, "order": 6, "anchor": "C9:C15", "client_anchor": [2, 2, 417, 8, 277, 2, 417, 14, 43], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 33062, "store_index": 1, "order": 7, "anchor": "C17:C39", "client_anchor": [2, 2, 341, 16, 64, 2, 341, 38, 181], "sha256": "972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22"}, {"shape_id": 33063, "store_index": 2, "order": 8, "anchor": "C9:C15", "client_anchor": [2, 2, 417, 8, 0, 2, 417, 14, 21], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 33064, "store_index": 3, "order": 9, "anchor": "C8:C13", "client_anchor": [2, 2, 375, 7, 89, 2, 938, 12, 203], "sha256": "adc299cfce485f20e7cec201f36ec8fed48c1e7bf9487c695f0ecf21a1b1ca1b"}, {"shape_id": 33065, "store_index": 4, "order": 10, "anchor": "C18:C35", "client_anchor": [2, 2, 371, 17, 213, 2, 565, 34, 235], "sha256": "e4188e920a131656ea4c3f2fccb1fee9dc8a98b28988408646e31802bde426c7"}]}]
source_sha256: "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e"
reader: "LibreOffice Calc 26.2.7.3 via UNO, isolated profile, read-only, macros disabled, link updates disabled"
reconciliation: {"sha256": "5fdf3b4c29845e00456c997b665fbac21cf892fe8a078ac3900b29b501bdfd4e", "visible_sheets": 9, "matching_cells": 29, "placed_pictures": 18, "matching_RGB": 18, "visible_and_printable": 18, "narrow_intro_shapes": 8, "source_bytes_unchanged": true}
unplaced: []
---

# CommercialTrade.xls business model

**src-000391** · `CommercialTrade.xls` · edition unknown · needs-review

[Source register](../../../../../evidence/sources/src-000391.md) · [All models](../../index.md)

## Topic sheets

- [PurchaseOrder](02-purchase-order.md) · 1 picture(s) · 2 text cell(s)
- [Obligations](03-obligations.md) · 1 picture(s) · 4 text cell(s)
- [Transport](04-transport.md) · 1 picture(s) · 2 text cell(s)
- [Invoice](05-invoice.md) · 1 picture(s) · 6 text cell(s)
- [InvoiceFinancing](06-invoice-financing.md) · 1 picture(s) · 2 text cell(s)
- [DocumentParties](07-document-parties.md) · 1 picture(s) · 0 text cell(s)
- [CommercialTradeParties](08-commercial-trade-parties.md) · 1 picture(s) · 0 text cell(s)
- [InvoiceTaxReport](09-invoice-tax-report.md) · 1 picture(s) · 0 text cell(s)

## Introduction

- `A1` — Introduction
- `A2` — This document contains the business components and their elements used to describe the Trade Services domain.
- `A3` — The data described is static, the flows and processes are the subject of another part of the modelling process.
- `A5` — Each diagram contains a view of the  Business Model. A short description may be added to the diagram.
- `A6` — Each documentation contains a description of the Business Components (and partially of the Business Elements) present on the previous diagram.
- `A8` — Notes:
- `B9` — Association
- `C9` — This diagram  can be read as
- `C10` — 1 Location is the place of birth of 0 to many Person. 
- `C11` — A Person has 1 Location as place of birth
- `B15` — Specialisation
- `C15` — Some components inherit from a parent. In this illustration, the AccountContract is a specialisation (a child) of Contract and inherits from all its  elements.
- `C16` — CashAccountContract inherits AccountContract and indirectly from Contract.

## Introduction drawings

The following list retains all placements, including repeated or compressed artwork. Refer to the cell notes above for the intended reading of the examples.

- Shape 33056 at C17:C38 — Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, DateSigned, Version and Identification. AccountContract specializes Contract and adds ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.
- Shape 33057 at C8:C13 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 33058 at C8:C13 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 33059 at C16:C37 — Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, DateSigned, Version and Identification. AccountContract specializes Contract and adds ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.
- Shape 33060 at C8:C13 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 33061 at C9:C15 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 33062 at C17:C39 — Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, DateSigned, Version and Identification. AccountContract specializes Contract and adds ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.
- Shape 33063 at C9:C15 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 33064 at C8:C13 — Location (PlaceOfBirth, 1) and Person (NativePerson, *).
- Shape 33065 at C18:C35 — [Contract inheritance reconstruction](../../../models/business-component-inheritance/fig-0001.md) (identical original PNG)
