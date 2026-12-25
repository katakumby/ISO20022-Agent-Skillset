---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / SecuritiesParties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "SecuritiesParties"
view_id: "src-000390/09-securities-parties"
component_names: ["ChequeIssue", "ContactPoint", "Country", "DateTimePeriod", "ElectronicAddress", "MailingInstructions", "OrganisationIdentification", "OrganisationName", "Party", "PartyIdentificationInformation", "PartyName", "PersonIdentification", "PersonName", "PhoneAddress", "PhysicalDelivery", "PostalAddress"]
source_locations: [{"worksheet": "SecuritiesParties", "cells": [], "pictures": [{"shape_id": 57385, "store_index": 13, "order": 1, "anchor": "A1:W26", "client_anchor": [2, 0, 0, 0, 0, 22, 832, 25, 26], "sha256": "2c5205dde94e5902195b884e75d543a154c414f9c7da6952019ebc98a28a1a04"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "2c5205dde94e5902195b884e75d543a154c414f9c7da6952019ebc98a28a1a04", "transcription_sha256": "599b0df54e781738daa70aab49807cbc3c18d02ac7e159566f408b138378919b", "mermaid_sha256": "c20acc98ea833fde7b87ea5bc59d88286e3b54ac9a44e31b98e7726dc01ff907", "nodes": 16, "edges": 17, "svg_sha256": "94db5aaff0263387465da0e4c54c0f057d3362ed4820fa3f7632af848fdada3e", "observation": "Checked the three ContactPoint specializations, both identification and name hierarchies, and the five PostalAddress links. The original PostalAddress role labels for A7–A9 remain hard to assign."}]
search_terms: "Settlement And Reconciliation / Securities Parties"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / SecuritiesParties

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `SecuritiesParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 57385 at A1:W26

Worksheet drawing order 1. PNG SHA-256 `2c5205dde94e5902195b884e75d543a154c414f9c7da6952019ebc98a28a1a04`.

Components shown in the picture include ContactPoint, Party, PhoneAddress, PostalAddress, ElectronicAddress, PartyIdentificationInformation, PartyName, DateTimePeriod, PhysicalDelivery, MailingInstructions, Country, ChequeIssue, PersonIdentification, OrganisationIdentification, OrganisationName, PersonName.

### Specializations

- **PhoneAddress** specializes **ContactPoint**.
- **PostalAddress** specializes **ContactPoint**.
- **ElectronicAddress** specializes **ContactPoint**.
- **PersonIdentification** specializes **PartyIdentificationInformation**.
- **OrganisationIdentification** specializes **PartyIdentificationInformation**.
- **PersonName** specializes **PartyName**.
- **OrganisationName** specializes **PartyName**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `ContactPoint` | `-` | `ContactPoint` | `Party` | `-` | `RelatedParty` |
| A2 | `Party` | `-` | `IdentifiedParty` | `PartyIdentificationInformation` | `-` | `Identification` |
| A3 | `PartyIdentificationInformation` | `-` | `PartyIdentification` | `PartyName` | `-` | `PartyName` |
| A4 | `OrganisationIdentification` | `-` | `Organisation` | `OrganisationName` | `-` | `OrganisationName` |
| A5 | `PersonIdentification` | `-` | `Identification` | `PersonName` | `-` | `PersonName` |
| A6 | `PostalAddress` | `-` | `RelatedPostalAddress` | `DateTimePeriod` | `-` | `ValidityPeriod` |
| A7 | `PostalAddress` | `-` | `?` | `PhysicalDelivery` | `-` | `PhysicalDelivery` |
| A8 | `PostalAddress` | `-` | `?` | `MailingInstructions` | `-` | `MailingInstructions` |
| A9 | `PostalAddress` | `-` | `?` | `Country` | `-` | `Country` |
| A10 | `PostalAddress` | `-` | `DeliverTo` | `ChequeIssue` | `-` | `ChequeIssue` |

### Picture observations and limitations

- The labels Address and RelatedPostalAddress overlap other text on or near PostalAddress. Their precise assignments to the downward connectors need checking.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["ContactPoint"]
class C1["Party"]
class C2["PhoneAddress"]
class C3["PostalAddress"]
class C4["ElectronicAddress"]
class C5["PartyIdentificationInformation"]
class C6["PartyName"]
class C7["DateTimePeriod"]
class C8["PhysicalDelivery"]
class C9["MailingInstructions"]
class C10["Country"]
class C11["ChequeIssue"]
class C12["PersonIdentification"]
class C13["OrganisationIdentification"]
class C14["OrganisationName"]
class C15["PersonName"]
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
C5 <|-- C12
C5 <|-- C13
C6 <|-- C15
C6 <|-- C14
C0 -- C1 : A1
C1 -- C5 : A2
C5 -- C6 : A3
C13 -- C14 : A4
C12 -- C15 : A5
C3 -- C7 : A6
C3 -- C8 : A7
C3 -- C9 : A8
C3 -- C10 : A9
C3 -- C11 : A10
```

### Render comparison

Checked the three ContactPoint specializations, both identification and name hierarchies, and the five PostalAddress links. The original PostalAddress role labels for A7–A9 remain hard to assign.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| ChequeIssue | Cheque Issue | [bc-6c53c6ee480b33313279](../../../business-components/bc-6c53c6ee480b33313279.md) |
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| Country | Country | [bc-c919e6aa7e814d1b3308](../../../business-components/bc-c919e6aa7e814d1b3308.md) |
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| ElectronicAddress | Electronic Address | [bc-d0633ac76274da53ca8e](../../../business-components/bc-d0633ac76274da53ca8e.md) |
| MailingInstructions | Mailing Instructions | [bc-1f2d8f201dc0b4ee22c2](../../../business-components/bc-1f2d8f201dc0b4ee22c2.md) |
| OrganisationIdentification | Organisation Identification | [bc-2d36a612f791ed8b82bb](../../../business-components/bc-2d36a612f791ed8b82bb.md) |
| OrganisationName | Organisation Name | [bc-94f276122ba7ec0f582b](../../../business-components/bc-94f276122ba7ec0f582b.md) |
| Party | Party | [bc-a14a594dc47958ea5273](../../../business-components/bc-a14a594dc47958ea5273.md) |
| PartyIdentificationInformation | Party Identification Information | [bc-388f466e73d406c114c3](../../../business-components/bc-388f466e73d406c114c3.md), [bc-96b43f368fbd43460ca2](../../../business-components/bc-96b43f368fbd43460ca2.md) |
| PartyName | Party Name | [bc-4da9749e07c804a1b489](../../../business-components/bc-4da9749e07c804a1b489.md) |
| PersonIdentification | Person Identification | [bc-4fa3427f0a75217abf57](../../../business-components/bc-4fa3427f0a75217abf57.md), [bc-91a5d9ebe4b64b30a1ea](../../../business-components/bc-91a5d9ebe4b64b30a1ea.md) |
| PersonName | Person Name | [bc-ce96637841107f789d63](../../../business-components/bc-ce96637841107f789d63.md) |
| PhoneAddress | Phone Address | [bc-ef5a8eb0790f0cd484d7](../../../business-components/bc-ef5a8eb0790f0cd484d7.md) |
| PhysicalDelivery | Physical Delivery | [bc-f5b6c323376e27f15cdb](../../../business-components/bc-f5b6c323376e27f15cdb.md) |
| PostalAddress | Postal Address | [bc-d3a5828362027d35d596](../../../business-components/bc-d3a5828362027d35d596.md) |
