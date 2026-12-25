---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / SecurityAttributes"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "SecurityAttributes"
view_id: "src-000390/07-security-attributes"
component_names: ["Asset", "BasicSecuritiesRegistration", "ComponentSecurity", "Dividend", "Leg", "Rating", "Sector", "SecuritiesConversion", "SecuritiesPricing", "SecuritiesRestriction", "Security", "VariableInterest"]
source_locations: [{"worksheet": "SecurityAttributes", "cells": [], "pictures": [{"shape_id": 55337, "store_index": 11, "order": 1, "anchor": "A1:Q28", "client_anchor": [2, 0, 0, 0, 0, 16, 944, 27, 243], "sha256": "8f160acf209d65780f9dc389e0af7cf10baf6d7a9f319a09beefddf81b390f72"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "8f160acf209d65780f9dc389e0af7cf10baf6d7a9f319a09beefddf81b390f72", "transcription_sha256": "10cee03b1af0de2407133cd5e3f6d3d474b0e56f5fb599880fd03ae20c3e7d89", "mermaid_sha256": "e4e1150c2b41687a9807a411649234d588667e4f2f375c9855c787460c8c4036", "nodes": 12, "edges": 11, "svg_sha256": "17311a93e495488442e9cb0605b98cdf95c8106accbb05602051d87f56461e25", "observation": "Verified the arrow from Security to Asset and nine associations from Security including Sector, Dividend and ComponentSecurity. Several multiplicities overlap beneath Security. Consult the table for each end."}]
search_terms: "Settlement And Reconciliation / Security Attributes"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / SecurityAttributes

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `SecurityAttributes` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 55337 at A1:Q28

Worksheet drawing order 1. PNG SHA-256 `8f160acf209d65780f9dc389e0af7cf10baf6d7a9f319a09beefddf81b390f72`.

Components shown in the picture include Leg, Asset, SecuritiesConversion, Rating, Security, SecuritiesRestriction, SecuritiesPricing, Dividend, VariableInterest, Sector, BasicSecuritiesRegistration, ComponentSecurity.

### Specializations

- **Security** specializes **Asset**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Leg` | `*` | `LegAdditionalInformation` | `Asset` | `0..1` | `RelatedAsset` |
| A2 | `Security` | `0..1` | `-` | `Rating` | `*` | `Rating` |
| A3 | `Security` | `1` | `SecurityIdentification` | `SecuritiesConversion` | `*` | `Conversion` |
| A4 | `Security` | `0..1` | `-` | `SecuritiesRestriction` | `*` | `Restriction` |
| A5 | `Security` | `*` | `-` | `Dividend` | `*` | `Dividend` |
| A6 | `Security` | `0..1` | `-` | `ComponentSecurity` | `*` | `ComponentSecurity` |
| A7 | `Security` | `0..1` | `-` | `BasicSecuritiesRegistration` | `*` | `Registration` |
| A8 | `Security` | `1` | `-` | `Sector` | `1` | `Sector` |
| A9 | `Security` | `1` | `RelatedVariableInterest` | `VariableInterest` | `0..1` | `BenchmarkReference` |
| A10 | `Security` | `*` | `-` | `SecuritiesPricing` | `*` | `Pricing` |

### Picture observations and limitations

- Security is a specialization of Asset. Several of the associations have a role label at only one end.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Leg"]
class C1["Asset"]
class C2["SecuritiesConversion"]
class C3["Rating"]
class C4["Security"]
class C5["SecuritiesRestriction"]
class C6["SecuritiesPricing"]
class C7["Dividend"]
class C8["VariableInterest"]
class C9["Sector"]
class C10["BasicSecuritiesRegistration"]
class C11["ComponentSecurity"]
C1 <|-- C4
C0 "*" -- "0..1" C1 : A1
C4 "0..1" -- "*" C3 : A2
C4 "1" -- "*" C2 : A3
C4 "0..1" -- "*" C5 : A4
C4 "*" -- "*" C7 : A5
C4 "0..1" -- "*" C11 : A6
C4 "0..1" -- "*" C10 : A7
C4 "1" -- "1" C9 : A8
C4 "1" -- "0..1" C8 : A9
C4 "*" -- "*" C6 : A10
```

### Render comparison

Verified the arrow from Security to Asset and nine associations from Security including Sector, Dividend and ComponentSecurity. Several multiplicities overlap beneath Security. Consult the table for each end.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Asset | Asset | [bc-87860832834678110ffe](../../../business-components/bc-87860832834678110ffe.md), [bc-b6605fb2de1fb99567ff](../../../business-components/bc-b6605fb2de1fb99567ff.md), [bc-ce11847d7df25ab37c5a](../../../business-components/bc-ce11847d7df25ab37c5a.md) |
| BasicSecuritiesRegistration | Basic Securities Registration | [bc-6e889f70f6c2b1265ebd](../../../business-components/bc-6e889f70f6c2b1265ebd.md) |
| ComponentSecurity | Component Security | [bc-3d3231fd42b14eff4d9b](../../../business-components/bc-3d3231fd42b14eff4d9b.md) |
| Dividend | Dividend | [bc-8b9f113a5fc8f5f4111d](../../../business-components/bc-8b9f113a5fc8f5f4111d.md) |
| Leg | Leg | [bc-f30183a07f20e611f9a6](../../../business-components/bc-f30183a07f20e611f9a6.md) |
| Rating | Rating | [bc-8deeeff20fda2adea3f0](../../../business-components/bc-8deeeff20fda2adea3f0.md) |
| Sector | Sector | [bc-7e97f40ef370c143d404](../../../business-components/bc-7e97f40ef370c143d404.md) |
| SecuritiesConversion | Securities Conversion | [bc-6cba2571ac467da74105](../../../business-components/bc-6cba2571ac467da74105.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| SecuritiesRestriction | Securities Restriction | [bc-0ba0f341f66d1b810033](../../../business-components/bc-0ba0f341f66d1b810033.md), [bc-6d090022e2c11622c5e0](../../../business-components/bc-6d090022e2c11622c5e0.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| VariableInterest | Variable Interest | [bc-eb256a646170ab59deca](../../../business-components/bc-eb256a646170ab59deca.md) |
