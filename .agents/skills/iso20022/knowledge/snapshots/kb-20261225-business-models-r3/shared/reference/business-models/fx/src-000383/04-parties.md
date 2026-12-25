---
template: false
document_kind: "business-model-view"
title: "Treasury / Parties"
review_status: "needs-review"
domain: "fx"
collection: "business_model"
source_ids: ["src-000383"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Parties"
view_id: "src-000383/04-parties"
component_names: ["InformationPartyRole", "InvestmentFund", "QuotingInstitution", "Role", "SettlementPartyRole", "System", "SystemMemberRole", "SystemPartyRole", "ThirdPartyRole", "TradePartyRole", "TradingBranch", "TreasurySettlementPartyRole", "TreasurySettlementSystem", "TreasurySettlementSystemRole", "TreasuryTradePartyRole", "TreasuryTradingParty"]
source_locations: [{"worksheet": "Parties", "cells": ["A30", "A31"], "pictures": [{"shape_id": 22555, "store_index": 7, "order": 1, "anchor": "A1:U30", "client_anchor": [2, 0, 0, 0, 0, 20, 992, 29, 13], "sha256": "22a618a7b6b63078cca07dd84981de9678dca8d849f35a884c09b5ffa57cfd0f"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "22a618a7b6b63078cca07dd84981de9678dca8d849f35a884c09b5ffa57cfd0f", "transcription_sha256": "e44ad2048efc250c7585ce7e0a2677a6d044696244d98c3f0a7cc0197d2e4c57", "mermaid_sha256": "5e1dcfab9770f30f404fe8840fe72feb30bb9609628c573919d442df18b68a4a", "nodes": 16, "edges": 16, "svg_sha256": "e8309faff78d0902d35336e326d131ef88675acc21b7e84351aa5f5f1570f54a", "observation": "Traced the four Role branches, trading and settlement subtypes, System specialization and A1–A3 endpoints. The four arrowheads at Role are crowded."}]
search_terms: "Treasury / Parties"
source_sha256: "7aabd2e51ab81897c0c4aeea773274ebdd8cb6a7a1ffa544be3de5f11d7d0ed7"
---

# Treasury / Parties

**src-000383** · `Treasury.xls` · worksheet `Parties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A30` — A treasury trade is agreed between trading parties
- `A31` — It is then settled through Financial Institutions but can also be settled through a System (leading to an ultimate settlement through a financial institution)

## Picture 1 — shape 22555 at A1:U30

Worksheet drawing order 1. PNG SHA-256 `22a618a7b6b63078cca07dd84981de9678dca8d849f35a884c09b5ffa57cfd0f`.

Components shown in the picture include Role, InformationPartyRole, TradePartyRole, SystemPartyRole, System, SettlementPartyRole, QuotingInstitution, TreasuryTradePartyRole, ThirdPartyRole, SystemMemberRole, TreasurySettlementSystem, TreasuryTradingParty, InvestmentFund, TreasurySettlementPartyRole, TradingBranch, TreasurySettlementSystemRole.

### Specializations

- **InformationPartyRole** specializes **Role**.
- **TradePartyRole** specializes **Role**.
- **SystemPartyRole** specializes **Role**.
- **SettlementPartyRole** specializes **Role**.
- **QuotingInstitution** specializes **InformationPartyRole**.
- **TreasuryTradePartyRole** specializes **TradePartyRole**.
- **ThirdPartyRole** specializes **SystemPartyRole**.
- **SystemMemberRole** specializes **SystemPartyRole**.
- **TreasurySettlementSystem** specializes **System**.
- **TreasuryTradingParty** specializes **TreasuryTradePartyRole**.
- **TreasurySettlementPartyRole** specializes **SettlementPartyRole**.
- **TradingBranch** specializes **TreasuryTradingParty**.
- **TreasurySettlementSystemRole** specializes **TreasurySettlementPartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `SystemPartyRole` | `*` | `PartyRole` | `System` | `1..*` | `RelatedSystem` |
| A2 | `TreasuryTradingParty` | `1` | `TreasuryTradingParty` | `InvestmentFund` | `*` | `InvestmentFund` |
| A3 | `TreasurySettlementSystem` | `*` | `System` | `TreasurySettlementSystemRole` | `0..1` | `SystemRole` |

### Picture observations and limitations

- The TreasuryTradingParty end of the InvestmentFund association has a minus sign.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Role"]
class C1["InformationPartyRole"]
class C2["TradePartyRole"]
class C3["SystemPartyRole"]
class C4["System"]
class C5["SettlementPartyRole"]
class C6["QuotingInstitution"]
class C7["TreasuryTradePartyRole"]
class C8["ThirdPartyRole"]
class C9["SystemMemberRole"]
class C10["TreasurySettlementSystem"]
class C11["TreasuryTradingParty"]
class C12["InvestmentFund"]
class C13["TreasurySettlementPartyRole"]
class C14["TradingBranch"]
class C15["TreasurySettlementSystemRole"]
C0 <|-- C1
C0 <|-- C2
C0 <|-- C3
C0 <|-- C5
C1 <|-- C6
C2 <|-- C7
C3 <|-- C8
C3 <|-- C9
C4 <|-- C10
C7 <|-- C11
C5 <|-- C13
C11 <|-- C14
C13 <|-- C15
C3 "*" -- "1..*" C4 : A1
C11 "1" -- "*" C12 : A2
C10 "*" -- "0..1" C15 : A3
```

### Render comparison

Traced the four Role branches, trading and settlement subtypes, System specialization and A1–A3 endpoints. The four arrowheads at Role are crowded.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| InformationPartyRole | Information Party Role | [bc-752211ae868d193b210d](../../../business-components/bc-752211ae868d193b210d.md) |
| InvestmentFund | Investment Fund | [bc-3b17b2e699d0b8c29f95](../../../business-components/bc-3b17b2e699d0b8c29f95.md) |
| QuotingInstitution | Quoting Institution | [bc-8947a8c67abb8f42d754](../../../business-components/bc-8947a8c67abb8f42d754.md) |
| Role | Role | [bc-24d2c7b28ac86769b1c4](../../../business-components/bc-24d2c7b28ac86769b1c4.md) |
| SettlementPartyRole | Settlement Party Role | [bc-1e2a6234e814cbeb8c17](../../../business-components/bc-1e2a6234e814cbeb8c17.md) |
| System | System | [bc-f68b7e24501e8aa531fa](../../../business-components/bc-f68b7e24501e8aa531fa.md) |
| SystemMemberRole | System Member Role | [bc-1dfe102510f50102d0a0](../../../business-components/bc-1dfe102510f50102d0a0.md) |
| SystemPartyRole | System Party Role | [bc-2ae3edd86aaf19e171cd](../../../business-components/bc-2ae3edd86aaf19e171cd.md) |
| ThirdPartyRole | Third Party Role | [bc-1f88b4d680618d9667c5](../../../business-components/bc-1f88b4d680618d9667c5.md) |
| TradePartyRole | Trade Party Role | [bc-e302e2b3356eb321bc29](../../../business-components/bc-e302e2b3356eb321bc29.md) |
| TradingBranch | Trading Branch | [bc-44db91de28ecb92a1778](../../../business-components/bc-44db91de28ecb92a1778.md) |
| TreasurySettlementPartyRole | Treasury Settlement Party Role | [bc-3692541745be2bcff35c](../../../business-components/bc-3692541745be2bcff35c.md) |
| TreasurySettlementSystem | Treasury Settlement System | [bc-d5d0033788f54ba3e9a9](../../../business-components/bc-d5d0033788f54ba3e9a9.md) |
| TreasurySettlementSystemRole | Treasury Settlement System Role | [bc-eae851791b5691b5a12f](../../../business-components/bc-eae851791b5691b5a12f.md) |
| TreasuryTradePartyRole | Treasury Trade Party Role | [bc-2a92af2c06f132631796](../../../business-components/bc-2a92af2c06f132631796.md) |
| TreasuryTradingParty | Treasury Trading Party | [bc-6debfc11b82713d6eb4d](../../../business-components/bc-6debfc11b82713d6eb4d.md) |
