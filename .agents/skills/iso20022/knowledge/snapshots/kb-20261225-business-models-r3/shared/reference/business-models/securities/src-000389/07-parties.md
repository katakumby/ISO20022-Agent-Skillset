---
template: false
document_kind: "business-model-view"
title: "ProxyVoting / Parties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000389"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Parties"
view_id: "src-000389/07-parties"
component_names: ["AssignedProxyRole", "MeetingAttendeeRole", "MeetingInitiatorRole", "MeetingPartyRole", "ProxyAssignerRole", "RegistrationBeneficiary", "RightsHolder", "VotingPartyRole"]
source_locations: [{"worksheet": "Parties", "cells": [], "pictures": [{"shape_id": 26650, "store_index": 10, "order": 1, "anchor": "A1:M17", "client_anchor": [2, 0, 0, 0, 0, 12, 624, 16, 102], "sha256": "2f15512403f6975195e36bcc545a4366ae1271aa08ad2c9c0a3250262fe9dea2"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "2f15512403f6975195e36bcc545a4366ae1271aa08ad2c9c0a3250262fe9dea2", "transcription_sha256": "3de4c9015a00b60118b893c15169c8df5ea2f5b12936d001b9dce5287ee92d64", "mermaid_sha256": "dfd779e13bc7b7386f59f510eaad2c2ab5a29e23685856405a76a5ec92b19fae", "nodes": 8, "edges": 7, "svg_sha256": "ae241ba8650556a79ff3522aa4e31c8956e80731fa72823bef3e45ae720ca99e", "observation": "Checked that all seven arrows point directly to MeetingPartyRole, including the separate ProxyAssignerRole and AssignedProxyRole branches."}]
search_terms: "Proxy Voting / Parties"
source_sha256: "54c82ffdae508f007d20af61517f24632b057f0051091bcbe31a610d61ac4ac8"
---

# ProxyVoting / Parties

**src-000389** · `ProxyVoting.xls` · worksheet `Parties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 26650 at A1:M17

Worksheet drawing order 1. PNG SHA-256 `2f15512403f6975195e36bcc545a4366ae1271aa08ad2c9c0a3250262fe9dea2`.

Components shown in the picture include MeetingPartyRole, ProxyAssignerRole, RegistrationBeneficiary, MeetingInitiatorRole, RightsHolder, AssignedProxyRole, VotingPartyRole, MeetingAttendeeRole.

### Specializations

- **ProxyAssignerRole** specializes **MeetingPartyRole**.
- **RegistrationBeneficiary** specializes **MeetingPartyRole**.
- **MeetingInitiatorRole** specializes **MeetingPartyRole**.
- **RightsHolder** specializes **MeetingPartyRole**.
- **AssignedProxyRole** specializes **MeetingPartyRole**.
- **VotingPartyRole** specializes **MeetingPartyRole**.
- **MeetingAttendeeRole** specializes **MeetingPartyRole**.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["MeetingPartyRole"]
class C1["ProxyAssignerRole"]
class C2["RegistrationBeneficiary"]
class C3["MeetingInitiatorRole"]
class C4["RightsHolder"]
class C5["AssignedProxyRole"]
class C6["VotingPartyRole"]
class C7["MeetingAttendeeRole"]
C0 <|-- C1
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
C0 <|-- C5
C0 <|-- C6
C0 <|-- C7
```

### Render comparison

Checked that all seven arrows point directly to MeetingPartyRole, including the separate ProxyAssignerRole and AssignedProxyRole branches.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| AssignedProxyRole | Assigned Proxy Role | [bc-d3b293708d5514904aac](../../../business-components/bc-d3b293708d5514904aac.md) |
| MeetingAttendeeRole | Meeting Attendee Role | [bc-87ebba036ba335729895](../../../business-components/bc-87ebba036ba335729895.md) |
| MeetingInitiatorRole | Meeting Initiator Role | [bc-931a4c861d67a2ffa86f](../../../business-components/bc-931a4c861d67a2ffa86f.md) |
| MeetingPartyRole | Meeting Party Role | [bc-ca441742863cbfd3027c](../../../business-components/bc-ca441742863cbfd3027c.md) |
| ProxyAssignerRole | Proxy Assigner Role | [bc-a09aec55ee216f40175f](../../../business-components/bc-a09aec55ee216f40175f.md) |
| RegistrationBeneficiary | Registration Beneficiary | [bc-d12b24a7cca9926d9cbb](../../../business-components/bc-d12b24a7cca9926d9cbb.md) |
| RightsHolder | Rights Holder | [bc-b66f8272db401d5c17d0](../../../business-components/bc-b66f8272db401d5c17d0.md) |
| VotingPartyRole | Voting Party Role | [bc-2d3978fce7d4dbffb903](../../../business-components/bc-2d3978fce7d4dbffb903.md) |
