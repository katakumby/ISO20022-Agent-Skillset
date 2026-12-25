---
template: false
document_kind: "business-model-workbook"
title: "SettlementAndReconciliation.xls business model"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
workbook_counts: {"sheets": 11, "topics": 10, "text_cells": 25, "picture_occurrences": 17, "topic_pictures": 11, "unplaced": 0, "picture_only_topics": 5, "associations": 136, "specializations": 61}
source_locations: [{"worksheet": "Introduction", "cells": ["A1", "A2", "A3", "A5", "A6", "A8", "B9", "C9", "C10", "C11", "B15", "C15", "C16"], "pictures": [{"shape_id": 60549, "store_index": 1, "order": 1, "anchor": "C18:C40", "client_anchor": [2, 2, 341, 17, 67, 2, 341, 39, 189], "sha256": "972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22"}, {"shape_id": 60550, "store_index": 2, "order": 2, "anchor": "C9:C15", "client_anchor": [2, 2, 417, 8, 296, 2, 417, 14, 40], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 60551, "store_index": 1, "order": 3, "anchor": "C17:C39", "client_anchor": [2, 2, 341, 16, 67, 2, 341, 38, 189], "sha256": "972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22"}, {"shape_id": 60552, "store_index": 2, "order": 4, "anchor": "C9:C15", "client_anchor": [2, 2, 417, 8, 0, 2, 417, 14, 27], "sha256": "5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4"}, {"shape_id": 60553, "store_index": 3, "order": 5, "anchor": "C7:C13", "client_anchor": [2, 2, 375, 6, 243, 2, 985, 12, 216], "sha256": "adc299cfce485f20e7cec201f36ec8fed48c1e7bf9487c695f0ecf21a1b1ca1b"}, {"shape_id": 60554, "store_index": 4, "order": 6, "anchor": "C18:C38", "client_anchor": [2, 2, 371, 17, 229, 2, 590, 37, 13], "sha256": "e4188e920a131656ea4c3f2fccb1fee9dc8a98b28988408646e31802bde426c7"}]}]
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
reader: "LibreOffice Calc 26.2.7.3 via UNO, isolated profile, read-only, macros disabled, link updates disabled"
reconciliation: {"sha256": "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a", "visible_sheets": 11, "matching_cells": 25, "placed_pictures": 17, "matching_RGB": 17, "visible_and_printable": 17, "narrow_intro_shapes": 4, "Financing": [{"anchor": "A1", "z": 0, "xywh": [0, 0, 43100, 10530], "source_px": [1358, 398]}, {"anchor": "A18", "z": 1, "xywh": [0, 11642, 82979, 54134], "source_px": [2615, 2046]}], "source_bytes_unchanged": true}
unplaced: []
---

# SettlementAndReconciliation.xls business model

**src-000390** · `SettlementAndReconciliation.xls` · edition unknown · needs-review

[Source register](../../../../../evidence/sources/src-000390.md) · [All models](../../index.md)

## Topic sheets

- [Trade](02-trade.md) · 1 picture(s) · 3 text cell(s)
- [Execution](03-execution.md) · 1 picture(s) · 1 text cell(s)
- [Financing](04-financing.md) · 2 picture(s) · 2 text cell(s)
- [Flows](05-flows.md) · 1 picture(s) · 4 text cell(s)
- [Balance](06-balance.md) · 1 picture(s) · 2 text cell(s)
- [SecurityAttributes](07-security-attributes.md) · 1 picture(s) · 0 text cell(s)
- [SecurityIdentification](08-security-identification.md) · 1 picture(s) · 0 text cell(s)
- [SecuritiesParties](09-securities-parties.md) · 1 picture(s) · 0 text cell(s)
- [TradeParties](10-trade-parties.md) · 1 picture(s) · 0 text cell(s)
- [SettlementParties](11-settlement-parties.md) · 1 picture(s) · 0 text cell(s)

## Introduction

- `A1` — Introduction
- `A2` — This document contains the business components and their elements used to describe Securities Trade Settlement & Reconciliation.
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

- Shape 60549 at C18:C40 — Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, DateSigned, Version and Identification. AccountContract specializes Contract and adds ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.
- Shape 60550 at C9:C15 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 60551 at C17:C39 — Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, DateSigned, Version and Identification. AccountContract specializes Contract and adds ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.
- Shape 60552 at C9:C15 — Compressed association example. Person points to Location, with PlaceOfBirth beside Location.
- Shape 60553 at C7:C13 — Location (PlaceOfBirth, 1) and Person (NativePerson, *).
- Shape 60554 at C18:C38 — [Contract inheritance reconstruction](../../../models/business-component-inheritance/fig-0001.md) (identical original PNG)
