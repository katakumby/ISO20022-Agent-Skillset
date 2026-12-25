---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / SettlementParties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "SettlementParties"
view_id: "src-000390/11-settlement-parties"
component_names: ["CentralClearingCounterpartyRole", "ClearingPlace", "DeliverersCustodian", "DeliverersIntermediary", "DeliveringAgent", "DeliveringSettlementParty", "LocalSettlementAgentRole", "PlaceOfSettlement", "ReceiversCustodian", "ReceiversIntermediary", "ReceivingAgent", "ReceivingSettlementParty", "SecuritiesSettlementPartyRole", "SettlementPartyRole"]
source_locations: [{"worksheet": "SettlementParties", "cells": [], "pictures": [{"shape_id": 59433, "store_index": 15, "order": 1, "anchor": "A1:S23", "client_anchor": [2, 0, 0, 0, 0, 18, 752, 22, 192], "sha256": "e42550c4523c5e44f205704b1bdbf7d3f17ea8bb34246333bdc2fa21d0aab516"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "e42550c4523c5e44f205704b1bdbf7d3f17ea8bb34246333bdc2fa21d0aab516", "transcription_sha256": "8e0e82eb4b3a93e41d6822de793c2d76759034c3e8f7eee4f1b3ad3b40843c91", "mermaid_sha256": "03e8fb3bc3c762fe5a7ba444e1eca83fed89aeb0e549905fc5094021fff7f38a", "nodes": 14, "edges": 13, "svg_sha256": "44331136c65b5e7dbfb1f2b7249848e6361e2d0e30537ccae0483797099540f2", "observation": "Checked all three direct SettlementPartyRole children and ten branches pointing to SecuritiesSettlementPartyRole. The original DeliveringSettlementParty package wording is retained in the notes."}]
search_terms: "Settlement And Reconciliation / Settlement Parties"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / SettlementParties

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `SettlementParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 59433 at A1:S23

Worksheet drawing order 1. PNG SHA-256 `e42550c4523c5e44f205704b1bdbf7d3f17ea8bb34246333bdc2fa21d0aab516`.

Components shown in the picture include SettlementPartyRole, CentralClearingCounterpartyRole, ClearingPlace, SecuritiesSettlementPartyRole, ReceivingSettlementParty, DeliveringSettlementParty, PlaceOfSettlement, DeliverersIntermediary, LocalSettlementAgentRole, DeliverersCustodian, ReceiversCustodian, ReceiversIntermediary, DeliveringAgent, ReceivingAgent.

### Specializations

- **CentralClearingCounterpartyRole** specializes **SettlementPartyRole**.
- **ClearingPlace** specializes **SettlementPartyRole**.
- **SecuritiesSettlementPartyRole** specializes **SettlementPartyRole**.
- **ReceivingSettlementParty** specializes **SecuritiesSettlementPartyRole**.
- **DeliveringSettlementParty** specializes **SecuritiesSettlementPartyRole**.
- **PlaceOfSettlement** specializes **SecuritiesSettlementPartyRole**.
- **DeliverersIntermediary** specializes **SecuritiesSettlementPartyRole**.
- **LocalSettlementAgentRole** specializes **SecuritiesSettlementPartyRole**.
- **DeliverersCustodian** specializes **SecuritiesSettlementPartyRole**.
- **ReceiversCustodian** specializes **SecuritiesSettlementPartyRole**.
- **ReceiversIntermediary** specializes **SecuritiesSettlementPartyRole**.
- **DeliveringAgent** specializes **SecuritiesSettlementPartyRole**.
- **ReceivingAgent** specializes **SecuritiesSettlementPartyRole**.

### Picture observations and limitations

- DeliveringSettlementParty carries the package text “from DeliveringAgent” while the neighboring classes display DICO_BusinessComponents.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["SettlementPartyRole"]
class C1["CentralClearingCounterpartyRole"]
class C2["ClearingPlace"]
class C3["SecuritiesSettlementPartyRole"]
class C4["ReceivingSettlementParty"]
class C5["DeliveringSettlementParty"]
class C6["PlaceOfSettlement"]
class C7["DeliverersIntermediary"]
class C8["LocalSettlementAgentRole"]
class C9["DeliverersCustodian"]
class C10["ReceiversCustodian"]
class C11["ReceiversIntermediary"]
class C12["DeliveringAgent"]
class C13["ReceivingAgent"]
C0 <|-- C1
C0 <|-- C2
C0 <|-- C3
C3 <|-- C4
C3 <|-- C5
C3 <|-- C6
C3 <|-- C7
C3 <|-- C8
C3 <|-- C9
C3 <|-- C10
C3 <|-- C11
C3 <|-- C12
C3 <|-- C13
```

### Render comparison

Checked all three direct SettlementPartyRole children and ten branches pointing to SecuritiesSettlementPartyRole. The original DeliveringSettlementParty package wording is retained in the notes.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CentralClearingCounterpartyRole | Central Clearing Counterparty Role | [bc-0843b06238b36c6d4606](../../../business-components/bc-0843b06238b36c6d4606.md) |
| ClearingPlace | Clearing Place | [bc-a246da0ad7c73f2504f3](../../../business-components/bc-a246da0ad7c73f2504f3.md) |
| DeliverersCustodian | Deliverers Custodian | [bc-62980f04bcc07b7626c3](../../../business-components/bc-62980f04bcc07b7626c3.md) |
| DeliverersIntermediary | Deliverers Intermediary | [bc-c1fe0cbd1855dc3bb24d](../../../business-components/bc-c1fe0cbd1855dc3bb24d.md) |
| DeliveringAgent | Delivering Agent | [bc-28c8548dfdaa455ee17d](../../../business-components/bc-28c8548dfdaa455ee17d.md) |
| DeliveringSettlementParty | Delivering Settlement Party | [bc-7ccac02b3681cfb266de](../../../business-components/bc-7ccac02b3681cfb266de.md) |
| LocalSettlementAgentRole | Local Settlement Agent Role | [bc-27332e4997e8f765819f](../../../business-components/bc-27332e4997e8f765819f.md) |
| PlaceOfSettlement | Place Of Settlement | [bc-d95ef3975d0a864f6418](../../../business-components/bc-d95ef3975d0a864f6418.md) |
| ReceiversCustodian | Receivers Custodian | [bc-d48b69d709a36e120129](../../../business-components/bc-d48b69d709a36e120129.md) |
| ReceiversIntermediary | Receivers Intermediary | [bc-66f98e8903444fa4d847](../../../business-components/bc-66f98e8903444fa4d847.md) |
| ReceivingAgent | Receiving Agent | [bc-af2358dc63b592fd1eb3](../../../business-components/bc-af2358dc63b592fd1eb3.md) |
| ReceivingSettlementParty | Receiving Settlement Party | [bc-1a67c92cb4c489d3d59d](../../../business-components/bc-1a67c92cb4c489d3d59d.md) |
| SecuritiesSettlementPartyRole | Securities Settlement Party Role | [bc-3aca4bb23643ed402710](../../../business-components/bc-3aca4bb23643ed402710.md) |
| SettlementPartyRole | Settlement Party Role | [bc-1e2a6234e814cbeb8c17](../../../business-components/bc-1e2a6234e814cbeb8c17.md) |
