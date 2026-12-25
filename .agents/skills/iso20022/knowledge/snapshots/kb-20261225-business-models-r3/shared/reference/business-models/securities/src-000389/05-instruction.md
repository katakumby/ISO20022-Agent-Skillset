---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Instruction"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Instruction"
view_id: "src-000389/05-instruction"
component_names: ["AttendanceCard", "ContactPoint", "InstructionForMeeting", "Meeting", "MeetingAttendance", "MeetingServicing", "ProxyAppointment", "Resolution", "SecuritiesAccount", "SecuritiesBalance", "Vote", "VoteInstructionRequest"]
source_locations: [{"worksheet": "Instruction", "cells": ["A39", "A40", "A41", "A42", "A43", "A44", "A45"], "pictures": [{"shape_id": 24601, "store_index": 8, "order": 1, "anchor": "A1:E38", "client_anchor": [2, 0, 0, 0, 0, 4, 848, 37, 154], "sha256": "dc230aa163436128cfc808cb1f4d0ed32863f37a5738fcf86edbed1aaa4e9301"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "dc230aa163436128cfc808cb1f4d0ed32863f37a5738fcf86edbed1aaa4e9301", "transcription_sha256": "c2f8403eefdf4dcc0bae723de4410b6f92078dfb94b23f8b575dedaaf4c08812", "mermaid_sha256": "836e12434c012a9b40928cec5bf3f813dc6d3576ee6b58093b1039d29bd659d4", "nodes": 12, "edges": 12, "svg_sha256": "ccba91059637aa5a418417de3d96ad88ddf3c229759509d6fe26878bd9dc25d1", "observation": "Checked both links A6 and A7 into VoteInstructionRequest, the voting and attendance branches, and the unlabelled multiplicity on the ProxyAppointment end of A3."}]
search_terms: "Proxy Voting / Instruction"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Instruction

**src-000389** · `ProxyVoting.xls` · worksheet `Instruction` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A39` — A meeting instruction can contain 6 types of instructions:
- `A40` — Information on the attendees
- `A41` — Assignment of a proxy, with or without voting instructions
- `A42` — Instruction on how to vote
- `A43` — Registration of the securities
- `A44` — Blocking of the securities
- `A45` — Participation registration

## Picture 1 — shape 24601 at A1:E38

Worksheet drawing order 1. PNG SHA-256 `dc230aa163436128cfc808cb1f4d0ed32863f37a5738fcf86edbed1aaa4e9301`.

Components shown in the picture include MeetingServicing, Meeting, InstructionForMeeting, ProxyAppointment, SecuritiesAccount, MeetingAttendance, VoteInstructionRequest, SecuritiesBalance, AttendanceCard, Vote, ContactPoint, Resolution.

### Specializations

No generalization transcribed in this picture.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `MeetingServicing` | `0..1` | `MeetingServicing` | `Meeting` | `1..*` | `MeetingSpecification` |
| A2 | `MeetingServicing` | `0..1` | `RelatedServicing` | `InstructionForMeeting` | `*` | `MeetingInstruction` |
| A3 | `InstructionForMeeting` | `0..1` | `RelatedMeetingInstruction` | `ProxyAppointment` | `-` | `ProxyAppointment` |
| A4 | `InstructionForMeeting` | `0..1` | `RelatedMeetingInstruction` | `SecuritiesAccount` | `1` | `SafekeepingAccount` |
| A5 | `InstructionForMeeting` | `0..1` | `RelatedMeeting` | `MeetingAttendance` | `*` | `MeetingAttendance` |
| A6 | `InstructionForMeeting` | `0..1` | `MeetingInstruction` | `VoteInstructionRequest` | `*` | `VoteInstruction` |
| A7 | `ProxyAppointment` | `0..1` | `RelatedProxyAppointment` | `VoteInstructionRequest` | `*` | `Vote` |
| A8 | `SecuritiesAccount` | `0..1` | `SecuritiesAccount` | `SecuritiesBalance` | `*` | `SecuritiesBalance` |
| A9 | `MeetingAttendance` | `0..1` | `MeetingAttendance` | `AttendanceCard` | `-` | `AttendanceCard` |
| A10 | `AttendanceCard` | `0..1` | `DeliveredAttendanceCard` | `ContactPoint` | `*` | `DeliveryPlace` |
| A11 | `VoteInstructionRequest` | `0..1` | `VoteRequest` | `Vote` | `0..1` | `VotePerResolution` |
| A12 | `Vote` | `1` | `CastVotes` | `Resolution` | `*` | `Resolution` |

### Picture observations and limitations

- The VoteInstructionRequest can be reached from both InstructionForMeeting and ProxyAppointment. The picture does not show a multiplicity at the ProxyAppointment end towards InstructionForMeeting.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["MeetingServicing"]
class C1["Meeting"]
class C2["InstructionForMeeting"]
class C3["ProxyAppointment"]
class C4["SecuritiesAccount"]
class C5["MeetingAttendance"]
class C6["VoteInstructionRequest"]
class C7["SecuritiesBalance"]
class C8["AttendanceCard"]
class C9["Vote"]
class C10["ContactPoint"]
class C11["Resolution"]
C0 "0..1" -- "1..*" C1 : A1
C0 "0..1" -- "*" C2 : A2
C2 "0..1" -- C3 : A3
C2 "0..1" -- "1" C4 : A4
C2 "0..1" -- "*" C5 : A5
C2 "0..1" -- "*" C6 : A6
C3 "0..1" -- "*" C6 : A7
C4 "0..1" -- "*" C7 : A8
C5 "0..1" -- C8 : A9
C8 "0..1" -- "*" C10 : A10
C6 "0..1" -- "0..1" C9 : A11
C9 "1" -- "*" C11 : A12
```

### Render comparison

Checked both links A6 and A7 into VoteInstructionRequest, the voting and attendance branches, and the unlabelled multiplicity on the ProxyAppointment end of A3.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| AttendanceCard | Attendance Card | [bc-06ab96c9ae628afc22a4](../../../business-components/bc-06ab96c9ae628afc22a4.md) |
| ContactPoint | Contact Point | [bc-b6707064065ec00ce205](../../../business-components/bc-b6707064065ec00ce205.md) |
| InstructionForMeeting | Instruction For Meeting | [bc-1168baba1ba305d6574f](../../../business-components/bc-1168baba1ba305d6574f.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingAttendance | Meeting Attendance | [bc-f8f062409f756eba2a73](../../../business-components/bc-f8f062409f756eba2a73.md) |
| MeetingServicing | Meeting Servicing | [bc-9c38e058af2f3c270ad2](../../../business-components/bc-9c38e058af2f3c270ad2.md) |
| ProxyAppointment | Proxy Appointment | [bc-09ddd38ae6e7c99b35d9](../../../business-components/bc-09ddd38ae6e7c99b35d9.md) |
| Resolution | Resolution | [bc-ac81de14959705e94589](../../../business-components/bc-ac81de14959705e94589.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SecuritiesBalance | Securities Balance | [bc-be8dc03e8889f0ff1fc6](../../../business-components/bc-be8dc03e8889f0ff1fc6.md) |
| Vote | Vote | [bc-424dfc8d7f2f86d79c7c](../../../business-components/bc-424dfc8d7f2f86d79c7c.md) |
| VoteInstructionRequest | Vote Instruction Request | [bc-d531accc79792c79c8c0](../../../business-components/bc-d531accc79792c79c8c0.md) |
