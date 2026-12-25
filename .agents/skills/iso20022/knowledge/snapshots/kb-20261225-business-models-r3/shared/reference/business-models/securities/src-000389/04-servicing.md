---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Servicing"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Servicing"
view_id: "src-000389/04-servicing"
component_names: ["ContactPoint", "InstructionForMeeting", "IssuerMeeting", "Meeting", "MeetingParticipation", "MeetingResultDissemination", "MeetingServicing", "ProxyAppointment", "ProxyAppointmentCondition", "Quorum", "Resolution"]
source_locations: [{"worksheet": "Servicing", "cells": ["A36"], "pictures": [{"shape_id": 23578, "store_index": 7, "order": 1, "anchor": "A1:J36", "client_anchor": [2, 0, 0, 0, 0, 9, 832, 35, 13], "sha256": "b9f89ab9cecbdbf1b1193c93b8319185bf298e0ba6eb7cdc1fdf3b826653cdf4"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "b9f89ab9cecbdbf1b1193c93b8319185bf298e0ba6eb7cdc1fdf3b826653cdf4", "transcription_sha256": "12bbe2dd33a25469c26fa4c0cd1b5c0ce23fcd5942ae21e80b514414866e95fe", "mermaid_sha256": "3987331e2cda021c8a5c8903ff49b198d5ed8235d9d054980ca00d856ca6aa32", "nodes": 11, "edges": 10, "svg_sha256": "6a2b03c742de8924e7d84b3b13c5a33a8cae03cf9043c904b5a2c254cbc3f05b", "observation": "Checked IssuerMeeting pointing to Meeting, A8 reaching ProxyAppointment and A9 reaching MeetingResultDissemination. Use the source-specific table for the A9 end labels, which differ from Result."}]
search_terms: "Proxy Voting / Servicing"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Servicing

**src-000389** · `ProxyVoting.xls` · worksheet `Servicing` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A36` — The meeting entitlement is calculated in relation with a specific meeting by an account servicer which provides to the account owner with the balance for one security per safekeeping place at a specific date.

## Picture 1 — shape 23578 at A1:J36

Worksheet drawing order 1. PNG SHA-256 `b9f89ab9cecbdbf1b1193c93b8319185bf298e0ba6eb7cdc1fdf3b826653cdf4`.

Components shown in the picture include Quorum, MeetingParticipation, ContactPoint, ProxyAppointmentCondition, Resolution, Meeting, IssuerMeeting, InstructionForMeeting, MeetingServicing, ProxyAppointment, MeetingResultDissemination.

### Specializations

- **IssuerMeeting** specializes **Meeting**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Quorum` | `-` | `Quorum` | `Meeting` | `-` | `Meeting` |
| A2 | `MeetingParticipation` | `-` | `Participation` | `Meeting` | `-` | `Meeting` |
| A3 | `ContactPoint` | `-` | `MeetingLocation` | `Meeting` | `-` | `ContactPointForMeeting` |
| A4 | `ContactPoint` | `-` | `NotificationAddress` | `ProxyAppointmentCondition` | `-` | `RelatedProxyAppointment` |
| A5 | `Resolution` | `-` | `AgendaItem` | `Meeting` | `-` | `Meeting` |
| A6 | `Meeting` | `-` | `MeetingSpecification` | `MeetingServicing` | `-` | `MeetingServicing` |
| A7 | `InstructionForMeeting` | `-` | `MeetingInstruction` | `MeetingServicing` | `-` | `RelatedServicing` |
| A8 | `InstructionForMeeting` | `0..1` | `RelatedMeetingInstruction` | `ProxyAppointment` | `*` | `ProxyAppointment` |
| A9 | `MeetingServicing` | `0..1` | `MeetingResultDissemination` | `MeetingResultDissemination` | `*` | `RelatedServicing` |

### Picture observations and limitations

- The role labels beside MeetingServicing and MeetingResultDissemination are reversed relative to the Result view. Preserve each placement in its source context.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Quorum"]
class C1["MeetingParticipation"]
class C2["ContactPoint"]
class C3["ProxyAppointmentCondition"]
class C4["Resolution"]
class C5["Meeting"]
class C6["IssuerMeeting"]
class C7["InstructionForMeeting"]
class C8["MeetingServicing"]
class C9["ProxyAppointment"]
class C10["MeetingResultDissemination"]
C5 <|-- C6
C0 -- C5 : A1
C1 -- C5 : A2
C2 -- C5 : A3
C2 -- C3 : A4
C4 -- C5 : A5
C5 -- C8 : A6
C7 -- C8 : A7
C7 "0..1" -- "*" C9 : A8
C8 "0..1" -- "*" C10 : A9
```

### Render comparison

Checked IssuerMeeting pointing to Meeting, A8 reaching ProxyAppointment and A9 reaching MeetingResultDissemination. Use the source-specific table for the A9 end labels, which differ from Result.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| InstructionForMeeting | Instruction For Meeting | [bc-1168baba1ba305d6574f](../../../business-components/bc-1168baba1ba305d6574f.md) |
| IssuerMeeting | Issuer Meeting | [bc-6d69e9472e91dec998d9](../../../business-components/bc-6d69e9472e91dec998d9.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingParticipation | Meeting Participation | [bc-446f0bc8865109c7070d](../../../business-components/bc-446f0bc8865109c7070d.md) |
| MeetingResultDissemination | Meeting Result Dissemination | [bc-a015431e8a1144dc328f](../../../business-components/bc-a015431e8a1144dc328f.md) |
| MeetingServicing | Meeting Servicing | [bc-9c38e058af2f3c270ad2](../../../business-components/bc-9c38e058af2f3c270ad2.md) |
| ProxyAppointment | Proxy Appointment | [bc-09ddd38ae6e7c99b35d9](../../../business-components/bc-09ddd38ae6e7c99b35d9.md) |
| ProxyAppointmentCondition | Proxy Appointment Condition | [bc-127e5f43c77c5b2af239](../../../business-components/bc-127e5f43c77c5b2af239.md) |
| Quorum | Quorum | [bc-5a59935256b4c88c1728](../../../business-components/bc-5a59935256b4c88c1728.md) |
| Resolution | Resolution | [bc-ac81de14959705e94589](../../../business-components/bc-ac81de14959705e94589.md) |
