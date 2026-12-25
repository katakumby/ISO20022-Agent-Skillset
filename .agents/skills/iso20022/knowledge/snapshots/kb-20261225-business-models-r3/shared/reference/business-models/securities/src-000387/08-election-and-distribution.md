---
template: false
document_kind: "business-model-view"
title: "CorporateAction / ElectionAndDistribution"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "ElectionAndDistribution"
view_id: "src-000387/08-election-and-distribution"
component_names: ["CorporateActionDistribution", "CorporateActionElection", "CorporateActionEvent", "CorporateActionProceedsDeliveryInstruction", "CorporateActionServicing", "PaymentObligation", "SecuritiesDeliveryObligation", "TaxVoucher"]
source_locations: [{"worksheet": "ElectionAndDistribution", "cells": ["A22", "A23"], "pictures": [{"shape_id": 22560, "store_index": 11, "order": 1, "anchor": "A1:S21", "client_anchor": [2, 0, 0, 0, 0, 18, 976, 20, 64], "sha256": "50b806002c346f9b145b32e877a76c5268b7d8a3de3430df7be4d7d6a121f13c"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "50b806002c346f9b145b32e877a76c5268b7d8a3de3430df7be4d7d6a121f13c", "transcription_sha256": "170c818364e3818b10f4ae3c9aaabcca0af5ee5bf0ad4c167ef4656c009db996", "mermaid_sha256": "ff5f8319698644c9728d62cc175cf68c73945b5facdc71a21d6981425d86e767", "nodes": 8, "edges": 7, "svg_sha256": "89ce391e57e76d1d4531897d5461d4f35b59740422bd68ed551fb7a80025ac96", "observation": "Followed A1–A5 from election through servicing and distribution to TaxVoucher and the delivery instruction. A6 and A7 distinguish securities and payment obligations with different instruction-end multiplicities."}]
search_terms: "Corporate Action / Election And Distribution"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / ElectionAndDistribution

**src-000387** · `CorporateAction.xls` · worksheet `ElectionAndDistribution` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A22` — The account owner elects its choice.
- `A23` — When a distribution takes place, it may lead to a movement of cash and/or securities.

## Picture 1 — shape 22560 at A1:S21

Worksheet drawing order 1. PNG SHA-256 `50b806002c346f9b145b32e877a76c5268b7d8a3de3430df7be4d7d6a121f13c`.

Components shown in the picture include CorporateActionElection, CorporateActionServicing, CorporateActionEvent, CorporateActionDistribution, CorporateActionProceedsDeliveryInstruction, TaxVoucher, SecuritiesDeliveryObligation, PaymentObligation.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionElection` | `*` | `CorporateActionElection` | `CorporateActionServicing` | `0..1` | `RelatedServicing` |
| A2 | `CorporateActionServicing` | `*` | `Services` | `CorporateActionEvent` | `*` | `Event` |
| A3 | `CorporateActionServicing` | `0..1` | `RelatedServicing` | `CorporateActionDistribution` | `*` | `CorporateActionDistribution` |
| A4 | `CorporateActionDistribution` | `0..1` | `Distribution` | `TaxVoucher` | `1` | `TaxVoucher` |
| A5 | `CorporateActionDistribution` | `1` | `RelatedDistribution` | `CorporateActionProceedsDeliveryInstruction` | `*` | `CorporateActionProceedsDeliveryInstruction` |
| A6 | `CorporateActionProceedsDeliveryInstruction` | `0..1` | `RelatedCorporateAction` | `SecuritiesDeliveryObligation` | `*` | `SecuritiesProceedsMovement` |
| A7 | `CorporateActionProceedsDeliveryInstruction` | `1` | `RelatedCorporateAction` | `PaymentObligation` | `*` | `CashProceedsMovement` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionElection"]
class C1["CorporateActionServicing"]
class C2["CorporateActionEvent"]
class C3["CorporateActionDistribution"]
class C4["CorporateActionProceedsDeliveryInstruction"]
class C5["TaxVoucher"]
class C6["SecuritiesDeliveryObligation"]
class C7["PaymentObligation"]
C0 "*" -- "0..1" C1 : A1
C1 "*" -- "*" C2 : A2
C1 "0..1" -- "*" C3 : A3
C3 "0..1" -- "1" C5 : A4
C3 "1" -- "*" C4 : A5
C4 "0..1" -- "*" C6 : A6
C4 "1" -- "*" C7 : A7
```

### Render comparison

Followed A1–A5 from election through servicing and distribution to TaxVoucher and the delivery instruction. A6 and A7 distinguish securities and payment obligations with different instruction-end multiplicities.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CorporateActionDistribution | Corporate Action Distribution | [bc-f371fbd458438de6240f](../../../business-components/bc-f371fbd458438de6240f.md) |
| CorporateActionElection | Corporate Action Election | [bc-214db61e201fbc40644b](../../../business-components/bc-214db61e201fbc40644b.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionProceedsDeliveryInstruction | Corporate Action Proceeds Delivery Instruction | [bc-891d3baa18dc03757d71](../../../business-components/bc-891d3baa18dc03757d71.md) |
| CorporateActionServicing | Corporate Action Servicing | [bc-92131eba5c74bd43c091](../../../business-components/bc-92131eba5c74bd43c091.md) |
| PaymentObligation | Payment Obligation | [bc-d83c0d0966ac36c135c0](../../../business-components/bc-d83c0d0966ac36c135c0.md) |
| SecuritiesDeliveryObligation | Securities Delivery Obligation | [bc-4cc4908fe927e458115a](../../../business-components/bc-4cc4908fe927e458115a.md) |
| TaxVoucher | Tax Voucher | [bc-6ed358f7b4b5fd0e83a1](../../../business-components/bc-6ed358f7b4b5fd0e83a1.md) |
