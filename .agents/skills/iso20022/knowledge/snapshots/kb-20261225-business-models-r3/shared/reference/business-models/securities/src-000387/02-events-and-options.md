---
template: false
document_kind: "business-model-view"
title: "CorporateAction / EventsAndOptions"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "EventsAndOptions"
view_id: "src-000387/02-events-and-options"
component_names: ["ChoiceCorporateAction", "CorporateActionEvent", "CorporateActionOption", "MandatoryCorporateAction", "Organisation", "SecuritiesModification", "Security", "VoluntaryCorporateAction"]
source_locations: [{"worksheet": "EventsAndOptions", "cells": ["A24", "A25", "B25", "A26", "B26", "A27", "B27"], "pictures": [{"shape_id": 16417, "store_index": 5, "order": 1, "anchor": "A1:J24", "client_anchor": [2, 0, 0, 0, 0, 9, 496, 23, 90], "sha256": "ded321a2baf0ee6a6b0cb631f67a745a52b944e5ad0b8c9f4d40b697f208e833"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "ded321a2baf0ee6a6b0cb631f67a745a52b944e5ad0b8c9f4d40b697f208e833", "transcription_sha256": "a75dbefac9ce78e7d18b06e0c5814ebea513015d9f52210f5a59a23a8c1b7ae8", "mermaid_sha256": "12c1b1da477cc7c9659431cb559494a3f3858ad0102b77fe2fe31208f91f9ccf", "nodes": 8, "edges": 7, "svg_sha256": "f81d61a8dff29f7f8bbe7f4b6513af001c5ea6125d6a6d30cc761d94eaaa47aa", "observation": "Checked that the Mandatory and Voluntary arrows point to CorporateActionEvent and Choice points to Mandatory. A4 reaches CorporateActionOption and A2 and A3 distinguish Security from Organisation."}]
search_terms: "Corporate Action / Events And Options"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / EventsAndOptions

**src-000387** · `CorporateAction.xls` · worksheet `EventsAndOptions` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A24` — A Corporate Action Event is classified in 3 different types:
- `A25` — Voluntary
- `B25` — the shareholder elects to participate to the event
- `A26` — Mandatory
- `B26` — participation is mandatory
- `A27` — ChoiceCorporateAction
- `B27` — participation is mandatory but the shareholders can choose among several options

## Picture 1 — shape 16417 at A1:J24

Worksheet drawing order 1. PNG SHA-256 `ded321a2baf0ee6a6b0cb631f67a745a52b944e5ad0b8c9f4d40b697f208e833`.

Components shown in the picture include CorporateActionEvent, MandatoryCorporateAction, VoluntaryCorporateAction, ChoiceCorporateAction, CorporateActionOption, SecuritiesModification, Security, Organisation.

### Specializations

- **MandatoryCorporateAction** specializes **CorporateActionEvent**.
- **VoluntaryCorporateAction** specializes **CorporateActionEvent**.
- **ChoiceCorporateAction** specializes **MandatoryCorporateAction**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionEvent` | `1` | `RelatedCorporateEvent` | `SecuritiesModification` | `*` | `SecuritiesModification` |
| A2 | `SecuritiesModification` | `0..1` | `Modification` | `Security` | `0..1` | `NewSecurityReferenceData` |
| A3 | `SecuritiesModification` | `1` | `SecuritiesModification` | `Organisation` | `1` | `NewOrganisationInformation` |
| A4 | `ChoiceCorporateAction` | `0..1` | `RelatedChoiceCorporateAction` | `CorporateActionOption` | `*` | `CorporateActionOptionDefinition` |

### Picture observations and limitations

- ChoiceCorporateAction branches from MandatoryCorporateAction in the drawing. The option association is drawn specifically from ChoiceCorporateAction.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionEvent"]
class C1["MandatoryCorporateAction"]
class C2["VoluntaryCorporateAction"]
class C3["ChoiceCorporateAction"]
class C4["CorporateActionOption"]
class C5["SecuritiesModification"]
class C6["Security"]
class C7["Organisation"]
C0 <|-- C1
C0 <|-- C2
C1 <|-- C3
C0 "1" -- "*" C5 : A1
C5 "0..1" -- "0..1" C6 : A2
C5 "1" -- "1" C7 : A3
C3 "0..1" -- "*" C4 : A4
```

### Render comparison

Checked that the Mandatory and Voluntary arrows point to CorporateActionEvent and Choice points to Mandatory. A4 reaches CorporateActionOption and A2 and A3 distinguish Security from Organisation.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| ChoiceCorporateAction | Choice Corporate Action | [bc-87d32835f3d3f0c24130](../../../business-components/bc-87d32835f3d3f0c24130.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionOption | Corporate Action Option | [bc-7e0e3887362514d352fa](../../../business-components/bc-7e0e3887362514d352fa.md), [bc-8e1bf225c7608bf4fb65](../../../business-components/bc-8e1bf225c7608bf4fb65.md) |
| MandatoryCorporateAction | Mandatory Corporate Action | [bc-73acdc1add436402eaca](../../../business-components/bc-73acdc1add436402eaca.md) |
| Organisation | Organisation | [bc-d939fac35ba476430c40](../../../business-components/bc-d939fac35ba476430c40.md), [bc-e87b148e457a6eb09145](../../../business-components/bc-e87b148e457a6eb09145.md) |
| SecuritiesModification | Securities Modification | [bc-67775b4e3d947006315d](../../../business-components/bc-67775b4e3d947006315d.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| VoluntaryCorporateAction | Voluntary Corporate Action | [bc-c9cbc6f271224aeca8e0](../../../business-components/bc-c9cbc6f271224aeca8e0.md) |
