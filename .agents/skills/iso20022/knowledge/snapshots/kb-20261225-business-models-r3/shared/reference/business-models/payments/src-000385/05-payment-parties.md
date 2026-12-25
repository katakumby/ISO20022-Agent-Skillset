---
template: false
document_kind: "business-model-view"
title: "Payments / PaymentParties"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "PaymentParties"
view_id: "src-000385/05-payment-parties"
component_names: ["CashClearingSystem", "CashSettlementInstructionPartyRole", "CreditorAgentRole", "CreditorRole", "DebtorAgentRole", "DebtorRole", "ForwardingAgentRole", "InitiatingPartyRole", "InstructedAgentRole", "InstructedReimbursementAgent", "InstructingAgentRole", "InstructingReimbursementAgent", "IntermediaryAgentRole", "PaymentObligationPartyRole", "PaymentPartyRole", "Role", "SettlementInstructionSystemRole", "SettlementPartyRole", "ThirdReimbursementAgent", "UltimateCreditorRole", "UltimateDebtorRole"]
source_locations: [{"worksheet": "PaymentParties", "cells": [], "pictures": [{"shape_id": 28698, "store_index": 8, "order": 1, "anchor": "A1:V40", "client_anchor": [2, 0, 0, 0, 0, 21, 287, 39, 181], "sha256": "0e23187b5aee65082979015d35541675b3a1b1a895f023b739b4a584c47a1c82"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "0e23187b5aee65082979015d35541675b3a1b1a895f023b739b4a584c47a1c82", "transcription_sha256": "caf08badf39a41eefced1e99e31db3ad494575889d24ed199aceb5b400cb2875", "mermaid_sha256": "5662737390ecd1ab88189655c205841412cf6ce732f4d2bcddcb6d6f1a52ee03", "nodes": 21, "edges": 20, "svg_sha256": "87e3e50acc7114eeee4e88ab17a8f72f26b8e7baad75aae65f1640dee39e9533", "observation": "Compared the three Role branches, the nine direct PaymentPartyRole children, the ultimate parties and the system association. The wide reconstruction separates crossing branches."}]
search_terms: "Payments / Payment Parties"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / PaymentParties

**src-000385** · `Payments.xls` · worksheet `PaymentParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 28698 at A1:V40

Worksheet drawing order 1. PNG SHA-256 `0e23187b5aee65082979015d35541675b3a1b1a895f023b739b4a584c47a1c82`.

Components shown in the picture include Role, PaymentPartyRole, SettlementPartyRole, DebtorRole, InitiatingPartyRole, CreditorRole, DebtorAgentRole, IntermediaryAgentRole, CreditorAgentRole, InstructingAgentRole, ForwardingAgentRole, InstructedAgentRole, PaymentObligationPartyRole, UltimateDebtorRole, UltimateCreditorRole, CashSettlementInstructionPartyRole, InstructingReimbursementAgent, InstructedReimbursementAgent, ThirdReimbursementAgent, CashClearingSystem, SettlementInstructionSystemRole.

### Specializations

- **PaymentPartyRole** specializes **Role**.
- **PaymentObligationPartyRole** specializes **Role**.
- **SettlementPartyRole** specializes **Role**.
- **DebtorRole** specializes **PaymentPartyRole**.
- **InitiatingPartyRole** specializes **PaymentPartyRole**.
- **CreditorRole** specializes **PaymentPartyRole**.
- **DebtorAgentRole** specializes **PaymentPartyRole**.
- **IntermediaryAgentRole** specializes **PaymentPartyRole**.
- **CreditorAgentRole** specializes **PaymentPartyRole**.
- **InstructingAgentRole** specializes **PaymentPartyRole**.
- **ForwardingAgentRole** specializes **PaymentPartyRole**.
- **InstructedAgentRole** specializes **PaymentPartyRole**.
- **UltimateDebtorRole** specializes **PaymentObligationPartyRole**.
- **UltimateCreditorRole** specializes **PaymentObligationPartyRole**.
- **CashSettlementInstructionPartyRole** specializes **SettlementPartyRole**.
- **InstructingReimbursementAgent** specializes **CashSettlementInstructionPartyRole**.
- **InstructedReimbursementAgent** specializes **CashSettlementInstructionPartyRole**.
- **ThirdReimbursementAgent** specializes **CashSettlementInstructionPartyRole**.
- **SettlementInstructionSystemRole** specializes **CashSettlementInstructionPartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `CashClearingSystem` | `*` | `System` | `SettlementInstructionSystemRole` | `0..1` | `SystemRole` |

### Picture observations and limitations

- The long Role branch to PaymentObligationPartyRole crosses other boxes. Keep the ultimate parties separate from direct debtor and creditor roles. The hierarchy assigns no sender or receiver for a particular message.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Role"]
class C1["PaymentPartyRole"]
class C2["SettlementPartyRole"]
class C3["DebtorRole"]
class C4["InitiatingPartyRole"]
class C5["CreditorRole"]
class C6["DebtorAgentRole"]
class C7["IntermediaryAgentRole"]
class C8["CreditorAgentRole"]
class C9["InstructingAgentRole"]
class C10["ForwardingAgentRole"]
class C11["InstructedAgentRole"]
class C12["PaymentObligationPartyRole"]
class C13["UltimateDebtorRole"]
class C14["UltimateCreditorRole"]
class C15["CashSettlementInstructionPartyRole"]
class C16["InstructingReimbursementAgent"]
class C17["InstructedReimbursementAgent"]
class C18["ThirdReimbursementAgent"]
class C19["CashClearingSystem"]
class C20["SettlementInstructionSystemRole"]
C0 <|-- C1
C0 <|-- C12
C0 <|-- C2
C1 <|-- C3
C1 <|-- C4
C1 <|-- C5
C1 <|-- C6
C1 <|-- C7
C1 <|-- C8
C1 <|-- C9
C1 <|-- C10
C1 <|-- C11
C12 <|-- C13
C12 <|-- C14
C2 <|-- C15
C15 <|-- C16
C15 <|-- C17
C15 <|-- C18
C15 <|-- C20
C19 "*" -- "0..1" C20 : A1
```

### Render comparison

Compared the three Role branches, the nine direct PaymentPartyRole children, the ultimate parties and the system association. The wide reconstruction separates crossing branches.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CashClearingSystem | Cash Clearing System | [bc-490fd8fed8aa516d2ec2](../../../business-components/bc-490fd8fed8aa516d2ec2.md) |
| CashSettlementInstructionPartyRole | Cash Settlement Instruction Party Role | [bc-e2e020dbd1c46b8d10e9](../../../business-components/bc-e2e020dbd1c46b8d10e9.md) |
| CreditorAgentRole | Creditor Agent Role | [bc-2eba91d660e970713dae](../../../business-components/bc-2eba91d660e970713dae.md) |
| CreditorRole | Creditor Role | [bc-0e59b89057beeaa0af47](../../../business-components/bc-0e59b89057beeaa0af47.md) |
| DebtorAgentRole | Debtor Agent Role | [bc-3e45e6a5734cbc88a016](../../../business-components/bc-3e45e6a5734cbc88a016.md) |
| DebtorRole | Debtor Role | [bc-91855d4eb4e9bd4ce23a](../../../business-components/bc-91855d4eb4e9bd4ce23a.md) |
| ForwardingAgentRole | Forwarding Agent Role | [bc-69523596f90ea7f9fc96](../../../business-components/bc-69523596f90ea7f9fc96.md) |
| InitiatingPartyRole | Initiating Party Role | [bc-7bb5641190082eeaa117](../../../business-components/bc-7bb5641190082eeaa117.md) |
| InstructedAgentRole | Instructed Agent Role | [bc-65f2ce4359ac76b5acc3](../../../business-components/bc-65f2ce4359ac76b5acc3.md) |
| InstructedReimbursementAgent | Instructed Reimbursement Agent | [bc-2e92e522c0c5d556fd1e](../../../business-components/bc-2e92e522c0c5d556fd1e.md) |
| InstructingAgentRole | Instructing Agent Role | [bc-62029f7a8f9557e225c8](../../../business-components/bc-62029f7a8f9557e225c8.md) |
| InstructingReimbursementAgent | Instructing Reimbursement Agent | [bc-550ad949888c3860f122](../../../business-components/bc-550ad949888c3860f122.md) |
| IntermediaryAgentRole | Intermediary Agent Role | [bc-2e7b4a2af79c8ecdbf64](../../../business-components/bc-2e7b4a2af79c8ecdbf64.md) |
| PaymentObligationPartyRole | Payment Obligation Party Role | [bc-3b789ee6fae33e9c93b9](../../../business-components/bc-3b789ee6fae33e9c93b9.md) |
| PaymentPartyRole | Payment Party Role | [bc-33076d1b4c725e29a920](../../../business-components/bc-33076d1b4c725e29a920.md) |
| Role | Role | [bc-24d2c7b28ac86769b1c4](../../../business-components/bc-24d2c7b28ac86769b1c4.md) |
| SettlementInstructionSystemRole | Settlement Instruction System Role | [bc-f8902b4cbdacdafef59c](../../../business-components/bc-f8902b4cbdacdafef59c.md) |
| SettlementPartyRole | Settlement Party Role | [bc-1e2a6234e814cbeb8c17](../../../business-components/bc-1e2a6234e814cbeb8c17.md) |
| ThirdReimbursementAgent | Third Reimbursement Agent | [bc-c63393de61bfaf64b6e4](../../../business-components/bc-c63393de61bfaf64b6e4.md) |
| UltimateCreditorRole | Ultimate Creditor Role | [bc-b695eb3b0d28cd00eb13](../../../business-components/bc-b695eb3b0d28cd00eb13.md) |
| UltimateDebtorRole | Ultimate Debtor Role | [bc-ed844b00fad87afc424a](../../../business-components/bc-ed844b00fad87afc424a.md) |
