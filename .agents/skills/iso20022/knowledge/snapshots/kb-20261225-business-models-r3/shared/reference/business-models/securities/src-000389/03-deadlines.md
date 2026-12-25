---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Deadlines"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Deadlines"
view_id: "src-000389/03-deadlines"
component_names: ["AdditionalRightDeadline", "AttendanceConfirmationDeadline", "Deadline", "Meeting", "MeetingDeadline", "MeetingParticipationRegistrationDeadline", "ProxyAppointmentDeadline", "ResolutionProposalDeadline", "SecuritiesBlockingDeadline", "SecuritiesRegistrationDeadline", "VoteDeadline", "VoteRegistrationDeadline", "VoteRevocabilityDeadline", "VoteWithPremiumDeadline"]
source_locations: [{"worksheet": "Deadlines", "cells": ["A28", "A29"], "pictures": [{"shape_id": 21530, "store_index": 6, "order": 1, "anchor": "A1:R28", "client_anchor": [2, 0, 0, 0, 0, 17, 816, 27, 77], "sha256": "10a0e81f6caa4ea535108f16a392b3de725036bd8dc274ab7fa36f325b4c4db3"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "10a0e81f6caa4ea535108f16a392b3de725036bd8dc274ab7fa36f325b4c4db3", "transcription_sha256": "3479b4bfb10118ee9a3621e12d1a5422093e19a1a409946c38ac4d3a006d6c97", "mermaid_sha256": "554a020916321cfda689ec56e39afafaadc1bbd07876a0dc4236c3dbeb7f05be", "nodes": 14, "edges": 13, "svg_sha256": "c0d63eabbbb1c691f8e0b79be9162643ef1fe0a6a94329c11aa6282ec75d3e03", "observation": "Verified the three direct Deadline subclasses, all nine arrows to MeetingDeadline and the separate A1 association to Meeting. Arrowheads cluster on the parent box."}]
search_terms: "Proxy Voting / Deadlines"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Deadlines

**src-000389** · `ProxyVoting.xls` · worksheet `Deadlines` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A28` — A meeting notice only contains a reference to the meeting, the electronic address where the information about the meeting can be found and the different deadlines.
- `A29` — The deadlines depend on the party sending the meeting notice, which may fix its own deadlines.

## Picture 1 — shape 21530 at A1:R28

Worksheet drawing order 1. PNG SHA-256 `10a0e81f6caa4ea535108f16a392b3de725036bd8dc274ab7fa36f325b4c4db3`.

Components shown in the picture include Meeting, Deadline, MeetingDeadline, SecuritiesRegistrationDeadline, SecuritiesBlockingDeadline, VoteWithPremiumDeadline, AdditionalRightDeadline, VoteRegistrationDeadline, ResolutionProposalDeadline, AttendanceConfirmationDeadline, ProxyAppointmentDeadline, VoteRevocabilityDeadline, MeetingParticipationRegistrationDeadline, VoteDeadline.

### Specializations

- **MeetingDeadline** specializes **Deadline**.
- **SecuritiesRegistrationDeadline** specializes **Deadline**.
- **SecuritiesBlockingDeadline** specializes **Deadline**.
- **VoteWithPremiumDeadline** specializes **MeetingDeadline**.
- **AdditionalRightDeadline** specializes **MeetingDeadline**.
- **VoteRegistrationDeadline** specializes **MeetingDeadline**.
- **ResolutionProposalDeadline** specializes **MeetingDeadline**.
- **AttendanceConfirmationDeadline** specializes **MeetingDeadline**.
- **ProxyAppointmentDeadline** specializes **MeetingDeadline**.
- **VoteRevocabilityDeadline** specializes **MeetingDeadline**.
- **MeetingParticipationRegistrationDeadline** specializes **MeetingDeadline**.
- **VoteDeadline** specializes **MeetingDeadline**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Meeting` | `0..1` | `RelatedMeeting` | `Deadline` | `*` | `Deadline` |

### Picture observations and limitations

- The nine lower deadline types descend from MeetingDeadline. SecuritiesRegistrationDeadline and SecuritiesBlockingDeadline branch directly from Deadline.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Meeting"]
class C1["Deadline"]
class C2["MeetingDeadline"]
class C3["SecuritiesRegistrationDeadline"]
class C4["SecuritiesBlockingDeadline"]
class C5["VoteWithPremiumDeadline"]
class C6["AdditionalRightDeadline"]
class C7["VoteRegistrationDeadline"]
class C8["ResolutionProposalDeadline"]
class C9["AttendanceConfirmationDeadline"]
class C10["ProxyAppointmentDeadline"]
class C11["VoteRevocabilityDeadline"]
class C12["MeetingParticipationRegistrationDeadline"]
class C13["VoteDeadline"]
C1 <|-- C2
C1 <|-- C3
C1 <|-- C4
C2 <|-- C5
C2 <|-- C6
C2 <|-- C7
C2 <|-- C8
C2 <|-- C9
C2 <|-- C10
C2 <|-- C11
C2 <|-- C12
C2 <|-- C13
C0 "0..1" -- "*" C1 : A1
```

### Render comparison

Verified the three direct Deadline subclasses, all nine arrows to MeetingDeadline and the separate A1 association to Meeting. Arrowheads cluster on the parent box.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| AdditionalRightDeadline | Additional Right Deadline | [bc-dca5e2d55d190600f92e](../../../business-components/bc-dca5e2d55d190600f92e.md) |
| AttendanceConfirmationDeadline | Attendance Confirmation Deadline | [bc-03ef57ebac6c250f6135](../../../business-components/bc-03ef57ebac6c250f6135.md) |
| Deadline | Deadline | [bc-b392ef37783bee6a19e9](../../../business-components/bc-b392ef37783bee6a19e9.md) |
| Meeting | Meeting | [bc-6f521f6c683dd80a33c2](../../../business-components/bc-6f521f6c683dd80a33c2.md) |
| MeetingDeadline | Meeting Deadline | [bc-f8be5e12e7ff7abbb8dd](../../../business-components/bc-f8be5e12e7ff7abbb8dd.md) |
| MeetingParticipationRegistrationDeadline | Meeting Participation Registration Deadline | [bc-93d37f41cdec41dfbbf7](../../../business-components/bc-93d37f41cdec41dfbbf7.md) |
| ProxyAppointmentDeadline | Proxy Appointment Deadline | [bc-dedb7bd2d53cac635441](../../../business-components/bc-dedb7bd2d53cac635441.md) |
| ResolutionProposalDeadline | Resolution Proposal Deadline | [bc-a6e7ef9a29ee72b20127](../../../business-components/bc-a6e7ef9a29ee72b20127.md) |
| SecuritiesBlockingDeadline | Securities Blocking Deadline | [bc-7983a3da03e3fa6b9d4d](../../../business-components/bc-7983a3da03e3fa6b9d4d.md), [bc-7cd815c63085492b621e](../../../business-components/bc-7cd815c63085492b621e.md) |
| SecuritiesRegistrationDeadline | Securities Registration Deadline | [bc-c2a9c097e236ecc5967c](../../../business-components/bc-c2a9c097e236ecc5967c.md) |
| VoteDeadline | Vote Deadline | [bc-61b5c34f8a3552666d12](../../../business-components/bc-61b5c34f8a3552666d12.md) |
| VoteRegistrationDeadline | Vote Registration Deadline | [bc-a22adca6ab13d258d85a](../../../business-components/bc-a22adca6ab13d258d85a.md) |
| VoteRevocabilityDeadline | Vote Revocability Deadline | [bc-98618f15df0193724027](../../../business-components/bc-98618f15df0193724027.md) |
| VoteWithPremiumDeadline | Vote With Premium Deadline | [bc-65413b39694197514fd4](../../../business-components/bc-65413b39694197514fd4.md) |
