---
template: false
document_kind: "business-model-view"
title: "CorporateAction / EventParameters"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "EventParameters"
view_id: "src-000387/03-event-parameters"
component_names: ["BiddingConditions", "ClassAction", "ContactPoint", "CorporateActionEvent", "CorporateActionEventRegistration", "CorporateActionFeesAndCharges", "CorporateActionPrice", "CorporateActionStatus", "CurrencyExchange", "Issuance", "Lottery", "MarketClaim", "Meeting", "SecuritiesModification", "SecuritiesQuantity", "Security", "SuspensionPeriod", "Tax"]
source_locations: [{"worksheet": "EventParameters", "cells": [], "pictures": [{"shape_id": 17441, "store_index": 6, "order": 1, "anchor": "A1:W38", "client_anchor": [2, 0, 0, 0, 0, 22, 112, 37, 64], "sha256": "60712e22d89b39fa11270b4f895f7042eb36ea44ceb52a471c65c30d9811e95c"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "60712e22d89b39fa11270b4f895f7042eb36ea44ceb52a471c65c30d9811e95c", "transcription_sha256": "8f965e0d2974e4263ae2a2c09e466f963f10c08f64aed6e03226c9debcb18885", "mermaid_sha256": "00a55709ceb240d967b6580624878b5a24caa3ae441d83dcbcaf3f6acfcce072", "nodes": 18, "edges": 21, "svg_sha256": "841e80d78b43c61ff16b3381aae22139b3009d1b3911cd97dc5170d57589873b", "observation": "Traced the event branches and three separate SecuritiesQuantity edges A10–A12. The event-end multiplicities crowd together at preview size. A20 and A21 retain uncertain ends from the source."}]
search_terms: "Corporate Action / Event Parameters"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / EventParameters

**src-000387** · `CorporateAction.xls` · worksheet `EventParameters` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 17441 at A1:W38

Worksheet drawing order 1. PNG SHA-256 `60712e22d89b39fa11270b4f895f7042eb36ea44ceb52a471c65c30d9811e95c`.

Components shown in the picture include CorporateActionEvent, ClassAction, CorporateActionEventRegistration, SuspensionPeriod, BiddingConditions, Lottery, CorporateActionFeesAndCharges, Issuance, CorporateActionStatus, Tax, SecuritiesQuantity, CorporateActionPrice, CurrencyExchange, MarketClaim, Meeting, ContactPoint, Security, SecuritiesModification.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionEvent` | `0..1` | `-` | `ClassAction` | `*` | `RelatedClassAction` |
| A2 | `CorporateActionEvent` | `0..1` | `-` | `CorporateActionEventRegistration` | `*` | `CorporateActionEventRegistration` |
| A3 | `CorporateActionEvent` | `0..1` | `-` | `SuspensionPeriod` | `0..1` | `SuspensionPeriod` |
| A4 | `CorporateActionEvent` | `0..1` | `-` | `BiddingConditions` | `0..1` | `BiddingConditions` |
| A5 | `CorporateActionEvent` | `0..1` | `-` | `Lottery` | `0..1` | `Lottery` |
| A6 | `CorporateActionEvent` | `0..1` | `-` | `CorporateActionFeesAndCharges` | `0..1` | `CorporateActionCharge` |
| A7 | `CorporateActionEvent` | `1` | `-` | `Issuance` | `*` | `Issuance` |
| A8 | `CorporateActionEvent` | `0..1` | `-` | `CorporateActionStatus` | `*` | `CorporateActionStatus` |
| A9 | `CorporateActionEvent` | `1` | `-` | `Tax` | `1` | `TransactionTax` |
| A10 | `CorporateActionEvent` | `1` | `-` | `SecuritiesQuantity` | `*` | `FractionalQuantity` |
| A11 | `CorporateActionEvent` | `1` | `-` | `SecuritiesQuantity` | `*` | `SecuritiesQuantity` |
| A12 | `CorporateActionEvent` | `1` | `-` | `SecuritiesQuantity` | `1` | `SecuritiesQuantitySought` |
| A13 | `CorporateActionEvent` | `0..1` | `-` | `CorporateActionPrice` | `*` | `CorporateActionPrice` |
| A14 | `CorporateActionEvent` | `1` | `-` | `CurrencyExchange` | `*` | `ExchangeRate` |
| A15 | `CorporateActionEvent` | `0..1` | `-` | `MarketClaim` | `*` | `MarketClaim` |
| A16 | `CorporateActionEvent` | `0..1` | `-` | `Meeting` | `*` | `RelatedMeeting` |
| A17 | `CorporateActionEvent` | `0..1` | `-` | `ContactPoint` | `*` | `DocumentationLocation` |
| A18 | `CorporateActionEvent` | `*` | `-` | `Security` | `1` | `UnderlyingSecurity` |
| A19 | `CorporateActionEvent` | `1` | `-` | `SecuritiesModification` | `*` | `SecuritiesModification` |
| A20 | `SecuritiesModification` | `?` | `Modification` | `Security` | `0..1` | `NewSecurityReferenceData` |
| A21 | `ContactPoint` | `1..*` | `MeetingLocation` | `Meeting` | `?` | `ContactPointForMeeting` |

### Picture observations and limitations

- Three distinct connectors lead to SecuritiesQuantity. The diagram gives separate end labels for fractional quantity, securities quantity and securities quantity sought.
- Labels overlap at the SecuritiesModification end towards Security and at the Meeting end towards ContactPoint. The closely placed event-side multiplicities for UnderlyingSecurity and DocumentationLocation warrant verification.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionEvent"]
class C1["ClassAction"]
class C2["CorporateActionEventRegistration"]
class C3["SuspensionPeriod"]
class C4["BiddingConditions"]
class C5["Lottery"]
class C6["CorporateActionFeesAndCharges"]
class C7["Issuance"]
class C8["CorporateActionStatus"]
class C9["Tax"]
class C10["SecuritiesQuantity"]
class C11["CorporateActionPrice"]
class C12["CurrencyExchange"]
class C13["MarketClaim"]
class C14["Meeting"]
class C15["ContactPoint"]
class C16["Security"]
class C17["SecuritiesModification"]
C0 "0..1" -- "*" C1 : A1
C0 "0..1" -- "*" C2 : A2
C0 "0..1" -- "0..1" C3 : A3
C0 "0..1" -- "0..1" C4 : A4
C0 "0..1" -- "0..1" C5 : A5
C0 "0..1" -- "0..1" C6 : A6
C0 "1" -- "*" C7 : A7
C0 "0..1" -- "*" C8 : A8
C0 "1" -- "1" C9 : A9
C0 "1" -- "*" C10 : A10
C0 "1" -- "*" C10 : A11
C0 "1" -- "1" C10 : A12
C0 "0..1" -- "*" C11 : A13
C0 "1" -- "*" C12 : A14
C0 "0..1" -- "*" C13 : A15
C0 "0..1" -- "*" C14 : A16
C0 "0..1" -- "*" C15 : A17
C0 "*" -- "1" C16 : A18
C0 "1" -- "*" C17 : A19
C17 "?" -- "0..1" C16 : A20
C15 "1..*" -- "?" C14 : A21
```

### Render comparison

Traced the event branches and three separate SecuritiesQuantity edges A10–A12. The event-end multiplicities crowd together at preview size. A20 and A21 retain uncertain ends from the source.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| BiddingConditions | Bidding Conditions | [bc-03ea41473db29299a288](../../../business-components/bc-03ea41473db29299a288.md) |
| ClassAction | Class Action | [bc-731391afbc0c819dc0c6](../../../business-components/bc-731391afbc0c819dc0c6.md) |
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionEventRegistration | Corporate Action Event Registration | [bc-1b851a1d6f226428c7ff](../../../business-components/bc-1b851a1d6f226428c7ff.md) |
| CorporateActionFeesAndCharges | Corporate Action Fees And Charges | [bc-c20eb4cfcaa8ad9beb41](../../../business-components/bc-c20eb4cfcaa8ad9beb41.md) |
| CorporateActionPrice | Corporate Action Price | [bc-130d7186377e32f98ab2](../../../business-components/bc-130d7186377e32f98ab2.md) |
| CorporateActionStatus | Corporate Action Status | [bc-9c43c86cfa76912dd4d5](../../../business-components/bc-9c43c86cfa76912dd4d5.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| Issuance | Issuance | [bc-7d8739f474d308a4a300](../../../business-components/bc-7d8739f474d308a4a300.md) |
| Lottery | Lottery | [bc-53c401f05fc5b98979af](../../../business-components/bc-53c401f05fc5b98979af.md), [bc-8676962b006118d93678](../../../business-components/bc-8676962b006118d93678.md) |
| MarketClaim | Market Claim | [bc-54c72c2f7c59fefa51dc](../../../business-components/bc-54c72c2f7c59fefa51dc.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| SecuritiesModification | Securities Modification | [bc-67775b4e3d947006315d](../../../business-components/bc-67775b4e3d947006315d.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| SuspensionPeriod | Suspension Period | [bc-1e32db318414c9d731b6](../../../business-components/bc-1e32db318414c9d731b6.md) |
| Tax | Tax | [bc-b7e53c3a57e16730ee76](../../../business-components/bc-b7e53c3a57e16730ee76.md) |
