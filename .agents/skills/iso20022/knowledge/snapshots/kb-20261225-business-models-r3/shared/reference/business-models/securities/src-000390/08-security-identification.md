---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / SecurityIdentification"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "SecurityIdentification"
view_id: "src-000390/08-security-identification"
component_names: ["DateTimePeriod", "GenericIdentification", "ISINIdentifier", "LocalName", "SecuritiesIdentification", "Security", "TradingMarket"]
source_locations: [{"worksheet": "SecurityIdentification", "cells": [], "pictures": [{"shape_id": 56361, "store_index": 12, "order": 1, "anchor": "A1:M23", "client_anchor": [2, 0, 0, 0, 0, 12, 112, 22, 26], "sha256": "27c876e4ac9e53b99e8ba35d0fe8b2cd0d20362d6dba1737fdcdceb43e1b903a"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "27c876e4ac9e53b99e8ba35d0fe8b2cd0d20362d6dba1737fdcdceb43e1b903a", "transcription_sha256": "0ca3a137a7272f6fc683ac47b8f21b4db82fc9549d050b71a1379daa49b40c64", "mermaid_sha256": "affdfd423e8ff4f5658131c59b1fcb35866e0c644d057d59a901945d4e5de568", "nodes": 7, "edges": 8, "svg_sha256": "19abbd335cf50d4f9e8dccc9de4da6cb6abe0eb0ff959199c9ed2349532868b8", "observation": "Checked the A8 identification loop and separate market connections A6 and A7. The source arrow toward ISINIdentifier appears as an undirected A2 link in Mermaid. The direction is retained in the notes."}]
search_terms: "Settlement And Reconciliation / Security Identification"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / SecurityIdentification

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `SecurityIdentification` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 56361 at A1:M23

Worksheet drawing order 1. PNG SHA-256 `27c876e4ac9e53b99e8ba35d0fe8b2cd0d20362d6dba1737fdcdceb43e1b903a`.

Components shown in the picture include GenericIdentification, ISINIdentifier, DateTimePeriod, LocalName, SecuritiesIdentification, Security, TradingMarket.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `GenericIdentification` | `1` | `GenericIdentification` | `SecuritiesIdentification` | `1` | `RelatedSecuritiesIdentification` |
| A2 | `SecuritiesIdentification` | `-` | `-` | `ISINIdentifier` | `-` | `SecurityIdentification` |
| A3 | `DateTimePeriod` | `*` | `ValidityPeriod` | `SecuritiesIdentification` | `1` | `RelatedSecuritiesIdentification` |
| A4 | `LocalName` | `1` | `Name` | `SecuritiesIdentification` | `0..1` | `RelatedSecurity` |
| A5 | `Security` | `1..*` | `IdentifiedSecurity` | `SecuritiesIdentification` | `*` | `Identification` |
| A6 | `SecuritiesIdentification` | `?` | `ListedSecurityTradingIdentification` | `TradingMarket` | `*` | `ApplicableTradingMarket` |
| A7 | `Security` | `-` | `TradedSecurity` | `TradingMarket` | `-` | `TradingMarket` |
| A8 | `SecuritiesIdentification` | `1` | `PrimeIdentification` | `SecuritiesIdentification` | `1..*` | `RelatedOtherIdentification` |

### Picture observations and limitations

- The directed line points toward ISINIdentifier, labeled DICO_SimpleTypes. GenericIdentification is labeled DICO_BusinessComponentsDataTypes. The loop connects the prime identification to other identifications.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["GenericIdentification"]
class C1["ISINIdentifier"]
class C2["DateTimePeriod"]
class C3["LocalName"]
class C4["SecuritiesIdentification"]
class C5["Security"]
class C6["TradingMarket"]
C0 "1" -- "1" C4 : A1
C4 -- C1 : A2
C2 "*" -- "1" C4 : A3
C3 "1" -- "0..1" C4 : A4
C5 "1..*" -- "*" C4 : A5
C4 "?" -- "*" C6 : A6
C5 -- C6 : A7
C4 "1" -- "1..*" C4 : A8
```

### Render comparison

Checked the A8 identification loop and separate market connections A6 and A7. The source arrow toward ISINIdentifier appears as an undirected A2 link in Mermaid. The direction is retained in the notes.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| GenericIdentification | Generic Identification | [bc-52a5f70d1af9b4453d6c](../../../business-components/bc-52a5f70d1af9b4453d6c.md) |
| ISINIdentifier | ISIN Identifier | No exact label in the component index |
| LocalName | Local Name | [bc-27430e4340ce33e67420](../../../business-components/bc-27430e4340ce33e67420.md) |
| SecuritiesIdentification | Securities Identification | [bc-c64cae8a077d4eaad41e](../../../business-components/bc-c64cae8a077d4eaad41e.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| TradingMarket | Trading Market | [bc-e6d979e9ac91f3dfb08c](../../../business-components/bc-e6d979e9ac91f3dfb08c.md) |
