---
template: false
document_kind: "business-model-view"
title: "CorporateAction / Parties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000387"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Parties"
view_id: "src-000387/09-parties"
component_names: ["Account", "CorporateActionAgent", "CorporateActionEvent", "CorporateActionOfferor", "CorporateActionPartyRole", "MarketClaimCounterparty", "Meeting", "MeetingPartyRole", "ProxyAgent", "ProxyAssignerRole"]
source_locations: [{"worksheet": "Parties", "cells": [], "pictures": [{"shape_id": 23585, "store_index": 12, "order": 1, "anchor": "A1:M20", "client_anchor": [2, 0, 0, 0, 0, 12, 64, 19, 128], "sha256": "6796a197a1445ecbb0af270411967ae6d4f0ffa2065c522c5c48d92c3b7bdd23"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "6796a197a1445ecbb0af270411967ae6d4f0ffa2065c522c5c48d92c3b7bdd23", "transcription_sha256": "6c0feb29ede8550aa59ed5017946b99e2a51f3c7f4f4bf0b543541cf787a742d", "mermaid_sha256": "cc92eccf352c55b9e21c1ac1ebbb205aa8f4fe6dac46892b9cb709cdaaf5d2cd", "nodes": 10, "edges": 10, "svg_sha256": "9e35495ed9101202dab3b3b0796373efdf2fe4ce25208aa70b1260b55bd1ebf6", "observation": "Checked four subtypes of CorporateActionPartyRole, both proxy arrows into MeetingPartyRole and the separate account and meeting associations."}]
search_terms: "Corporate Action / Parties"
source_sha256: "8ed2891bd20cab503cdf8d6d1c1e9225a11fc2004a24ff1f313bfbe59a1c5cf3"
---

# CorporateAction / Parties

**src-000387** · `CorporateAction.xls` · worksheet `Parties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 23585 at A1:M20

Worksheet drawing order 1. PNG SHA-256 `6796a197a1445ecbb0af270411967ae6d4f0ffa2065c522c5c48d92c3b7bdd23`.

Components shown in the picture include CorporateActionEvent, CorporateActionPartyRole, Account, Meeting, MeetingPartyRole, MarketClaimCounterparty, CorporateActionAgent, CorporateActionOfferor, ProxyAgent, ProxyAssignerRole.

### Specializations

- **MeetingPartyRole** specializes **CorporateActionPartyRole**.
- **MarketClaimCounterparty** specializes **CorporateActionPartyRole**.
- **CorporateActionAgent** specializes **CorporateActionPartyRole**.
- **CorporateActionOfferor** specializes **CorporateActionPartyRole**.
- **ProxyAgent** specializes **MeetingPartyRole**.
- **ProxyAssignerRole** specializes **MeetingPartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CorporateActionEvent` | `*` | `CorporateActionEvent` | `CorporateActionPartyRole` | `1` | `CorporateActionPartyRole` |
| A2 | `CorporateActionPartyRole` | `1` | `-` | `Account` | `*` | `Account` |
| A3 | `CorporateActionEvent` | `0..1` | `CorporateEvent` | `Meeting` | `*` | `RelatedMeeting` |
| A4 | `Meeting` | `*` | `Meeting` | `MeetingPartyRole` | `*` | `PartyRole` |

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CorporateActionEvent"]
class C1["CorporateActionPartyRole"]
class C2["Account"]
class C3["Meeting"]
class C4["MeetingPartyRole"]
class C5["MarketClaimCounterparty"]
class C6["CorporateActionAgent"]
class C7["CorporateActionOfferor"]
class C8["ProxyAgent"]
class C9["ProxyAssignerRole"]
C1 <|-- C4
C1 <|-- C5
C1 <|-- C6
C1 <|-- C7
C4 <|-- C8
C4 <|-- C9
C0 "*" -- "1" C1 : A1
C1 "1" -- "*" C2 : A2
C0 "0..1" -- "*" C3 : A3
C3 "*" -- "*" C4 : A4
```

### Render comparison

Checked four subtypes of CorporateActionPartyRole, both proxy arrows into MeetingPartyRole and the separate account and meeting associations.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| CorporateActionAgent | Corporate Action Agent | [bc-36bf819dd202d071818f](../../../business-components/bc-36bf819dd202d071818f.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionOfferor | Corporate Action Offeror | [bc-0686ead0a0dced1a709d](../../../business-components/bc-0686ead0a0dced1a709d.md) |
| CorporateActionPartyRole | Corporate Action Party Role | [bc-e216d859d52586666309](../../../business-components/bc-e216d859d52586666309.md) |
| MarketClaimCounterparty | Market Claim Counterparty | [bc-65db25b45e896a2cca88](../../../business-components/bc-65db25b45e896a2cca88.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingPartyRole | Meeting Party Role | [bc-ca441742863cbfd3027c](../../../business-components/bc-ca441742863cbfd3027c.md) |
| ProxyAgent | Proxy Agent | [bc-0d3f000647e765d5c2af](../../../business-components/bc-0d3f000647e765d5c2af.md) |
| ProxyAssignerRole | Proxy Assigner Role | [bc-a09aec55ee216f40175f](../../../business-components/bc-a09aec55ee216f40175f.md) |
