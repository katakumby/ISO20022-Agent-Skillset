---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Meeting"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Meeting"
view_id: "src-000389/02-meeting"
component_names: ["AdditionalRight", "ContactPoint", "IncentivePremium", "Meeting", "MeetingParticipation", "PowerOfAttorneyRequirements", "ProxyAppointmentCondition", "Quorum", "ResolutionProposal", "VotingCondition"]
source_locations: [{"worksheet": "Meeting", "cells": [], "pictures": [{"shape_id": 22554, "store_index": 5, "order": 1, "anchor": "A1:T30", "client_anchor": [2, 0, 0, 0, 0, 19, 656, 29, 141], "sha256": "055851c920fdbedd54f90a89e73bc8a6d1f0af6cf16b1686984e098278fd037b"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "055851c920fdbedd54f90a89e73bc8a6d1f0af6cf16b1686984e098278fd037b", "transcription_sha256": "4a7fe4e1f6a085d991601b828a3b5deb8f939a97364cd17f401638d6062c357d", "mermaid_sha256": "36b04c28a984395cca3e9acdc15dffea745692bf64f2945ffbc82490834ecb88", "nodes": 10, "edges": 11, "svg_sha256": "838e8623376620aea52d3c0066bc571838810375d1128bea315bdc07c12101ab", "observation": "Followed the voting, contact and proxy appointment links A1–A5 and the remaining conditions around Meeting. Meeting-end multiplicities are crowded in the render. VotingCondition labels are also close together in the source."}]
search_terms: "Proxy Voting / Meeting"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Meeting

**src-000389** · `ProxyVoting.xls` · worksheet `Meeting` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 22554 at A1:T30

Worksheet drawing order 1. PNG SHA-256 `055851c920fdbedd54f90a89e73bc8a6d1f0af6cf16b1686984e098278fd037b`.

Components shown in the picture include Meeting, VotingCondition, ContactPoint, ProxyAppointmentCondition, Quorum, AdditionalRight, MeetingParticipation, ResolutionProposal, IncentivePremium, PowerOfAttorneyRequirements.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `VotingCondition` | `0..1` | `ContactPointForVote` | `ContactPoint` | `1..*` | `VoteLocation` |
| A2 | `ContactPoint` | `1` | `NotificationAddress` | `ProxyAppointmentCondition` | `0..1` | `RelatedProxyAppointment` |
| A3 | `Meeting` | `0..1` | `-` | `VotingCondition` | `*` | `VotingCondition` |
| A4 | `Meeting` | `*` | `ContactPointForMeeting` | `ContactPoint` | `1..*` | `MeetingLocation` |
| A5 | `Meeting` | `-` | `-` | `ProxyAppointmentCondition` | `-` | `ProxyAppointmentConditions` |
| A6 | `Meeting` | `0..1` | `-` | `Quorum` | `*` | `Quorum` |
| A7 | `Meeting` | `0..1` | `-` | `AdditionalRight` | `*` | `AdditionalRight` |
| A8 | `Meeting` | `0..1` | `-` | `MeetingParticipation` | `*` | `Participation` |
| A9 | `Meeting` | `0..1` | `-` | `ResolutionProposal` | `*` | `ResolutionProposalConditions` |
| A10 | `Meeting` | `1` | `-` | `IncentivePremium` | `0..1` | `IncentivePremium` |
| A11 | `Meeting` | `-` | `-` | `PowerOfAttorneyRequirements` | `-` | `PowerOfAttorneyRequirements` |

### Picture observations and limitations

- The two multiplicities by VotingCondition are closely spaced. The upper one is beside the contact association and the lower one is beside the meeting association.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Meeting"]
class C1["VotingCondition"]
class C2["ContactPoint"]
class C3["ProxyAppointmentCondition"]
class C4["Quorum"]
class C5["AdditionalRight"]
class C6["MeetingParticipation"]
class C7["ResolutionProposal"]
class C8["IncentivePremium"]
class C9["PowerOfAttorneyRequirements"]
C1 "0..1" -- "1..*" C2 : A1
C2 "1" -- "0..1" C3 : A2
C0 "0..1" -- "*" C1 : A3
C0 "*" -- "1..*" C2 : A4
C0 -- C3 : A5
C0 "0..1" -- "*" C4 : A6
C0 "0..1" -- "*" C5 : A7
C0 "0..1" -- "*" C6 : A8
C0 "0..1" -- "*" C7 : A9
C0 "1" -- "0..1" C8 : A10
C0 -- C9 : A11
```

### Render comparison

Followed the voting, contact and proxy appointment links A1–A5 and the remaining conditions around Meeting. Meeting-end multiplicities are crowded in the render. VotingCondition labels are also close together in the source.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| AdditionalRight | Additional Right | [bc-ee42564fdaf0b96e9c85](../../../business-components/bc-ee42564fdaf0b96e9c85.md) |
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| IncentivePremium | Incentive Premium | [bc-1614c54fc85d25e21980](../../../business-components/bc-1614c54fc85d25e21980.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingParticipation | Meeting Participation | [bc-446f0bc8865109c7070d](../../../business-components/bc-446f0bc8865109c7070d.md) |
| PowerOfAttorneyRequirements | Power Of Attorney Requirements | [bc-38de33c058e46aa46c85](../../../business-components/bc-38de33c058e46aa46c85.md) |
| ProxyAppointmentCondition | Proxy Appointment Condition | [bc-127e5f43c77c5b2af239](../../../business-components/bc-127e5f43c77c5b2af239.md) |
| Quorum | Quorum | [bc-5a59935256b4c88c1728](../../../business-components/bc-5a59935256b4c88c1728.md) |
| ResolutionProposal | Resolution Proposal | [bc-8a28349c6c17f324688a](../../../business-components/bc-8a28349c6c17f324688a.md) |
| VotingCondition | Voting Condition | [bc-04ca2647d98d0f9db2fd](../../../business-components/bc-04ca2647d98d0f9db2fd.md), [bc-88aa5d3801e08ffe9b04](../../../business-components/bc-88aa5d3801e08ffe9b04.md) |
