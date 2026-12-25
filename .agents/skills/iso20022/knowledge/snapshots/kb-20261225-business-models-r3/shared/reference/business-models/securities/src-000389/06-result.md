---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Result"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Result"
view_id: "src-000389/06-result"
component_names: ["Meeting", "MeetingParticipation", "MeetingResultDissemination", "MeetingServicing", "MeetingStatus", "MeetingStatusReason", "Resolution", "Vote", "VoteResult"]
source_locations: [{"worksheet": "Result", "cells": ["A29"], "pictures": [{"shape_id": 25626, "store_index": 9, "order": 1, "anchor": "A1:Q28", "client_anchor": [2, 0, 0, 0, 0, 16, 880, 27, 0], "sha256": "a9d95ef0d1c071fe26654e87671754363dfb35d0bdd7a8a2dfcb049f291eaa89"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "a9d95ef0d1c071fe26654e87671754363dfb35d0bdd7a8a2dfcb049f291eaa89", "transcription_sha256": "5a3e0a2dad2c3260ac6a5f36d6fa57c391ef26766f5a6e33d04d137edbc6f914", "mermaid_sha256": "51ff725f9a134f937da8d0e0b66b4b88b85f53990dfd7edd3e802dec82fa6155", "nodes": 9, "edges": 9, "svg_sha256": "dc731bd9d83a3a283e18a4c844125cbeaf85b2c2d25a1c3e161d4b030ef46e79", "observation": "Followed A2–A5 from MeetingServicing through dissemination and VoteResult to Vote and Resolution. A6 connects Resolution directly to Meeting. A2 end labels differ from Servicing."}]
search_terms: "Proxy Voting / Result"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Result

**src-000389** · `ProxyVoting.xls` · worksheet `Result` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A29` — The results of the meeting contain the votes per resolution and information on the level of participation to the meeting.

## Picture 1 — shape 25626 at A1:Q28

Worksheet drawing order 1. PNG SHA-256 `a9d95ef0d1c071fe26654e87671754363dfb35d0bdd7a8a2dfcb049f291eaa89`.

Components shown in the picture include MeetingServicing, Meeting, MeetingStatus, MeetingStatusReason, MeetingResultDissemination, VoteResult, Vote, Resolution, MeetingParticipation.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `MeetingServicing` | `-` | `MeetingServicing` | `Meeting` | `-` | `MeetingSpecification` |
| A2 | `MeetingServicing` | `0..1` | `RelatedServicing` | `MeetingResultDissemination` | `*` | `MeetingResultDissemination` |
| A3 | `MeetingResultDissemination` | `0..1` | `VoteDissemination` | `VoteResult` | `*` | `VoteResult` |
| A4 | `VoteResult` | `0..1` | `Result` | `Vote` | `*` | `Vote` |
| A5 | `Vote` | `1` | `CastVotes` | `Resolution` | `*` | `Resolution` |
| A6 | `Meeting` | `-` | `Meeting` | `Resolution` | `-` | `AgendaItem` |
| A7 | `Meeting` | `-` | `Meeting` | `MeetingParticipation` | `-` | `Participation` |
| A8 | `Meeting` | `-` | `Meeting` | `MeetingStatus` | `-` | `Status` |
| A9 | `MeetingStatus` | `0..1` | `MeetingStatus` | `MeetingStatusReason` | `*` | `Reason` |

### Picture observations and limitations

- The relationship names for MeetingServicing and MeetingResultDissemination appear at opposite ends compared with the Servicing view.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["MeetingServicing"]
class C1["Meeting"]
class C2["MeetingStatus"]
class C3["MeetingStatusReason"]
class C4["MeetingResultDissemination"]
class C5["VoteResult"]
class C6["Vote"]
class C7["Resolution"]
class C8["MeetingParticipation"]
C0 -- C1 : A1
C0 "0..1" -- "*" C4 : A2
C4 "0..1" -- "*" C5 : A3
C5 "0..1" -- "*" C6 : A4
C6 "1" -- "*" C7 : A5
C1 -- C7 : A6
C1 -- C8 : A7
C1 -- C2 : A8
C2 "0..1" -- "*" C3 : A9
```

### Render comparison

Followed A2–A5 from MeetingServicing through dissemination and VoteResult to Vote and Resolution. A6 connects Resolution directly to Meeting. A2 end labels differ from Servicing.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingParticipation | Meeting Participation | [bc-446f0bc8865109c7070d](../../../business-components/bc-446f0bc8865109c7070d.md) |
| MeetingResultDissemination | Meeting Result Dissemination | [bc-a015431e8a1144dc328f](../../../business-components/bc-a015431e8a1144dc328f.md) |
| MeetingServicing | Meeting Servicing | [bc-9c38e058af2f3c270ad2](../../../business-components/bc-9c38e058af2f3c270ad2.md) |
| MeetingStatus | Meeting Status | [bc-74060b8647d009dda8de](../../../business-components/bc-74060b8647d009dda8de.md) |
| MeetingStatusReason | Meeting Status Reason | [bc-01c2d0575f49b31e179c](../../../business-components/bc-01c2d0575f49b31e179c.md) |
| Resolution | Resolution | [bc-ac81de14959705e94589](../../../business-components/bc-ac81de14959705e94589.md) |
| Vote | Vote | [bc-424dfc8d7f2f86d79c7c](../../../business-components/bc-424dfc8d7f2f86d79c7c.md) |
| VoteResult | Vote Result | [bc-c704e4beeded69a968f7](../../../business-components/bc-c704e4beeded69a968f7.md) |
