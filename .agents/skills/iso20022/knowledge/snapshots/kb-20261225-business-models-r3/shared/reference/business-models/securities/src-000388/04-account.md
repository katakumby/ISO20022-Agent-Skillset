---
template: false
document_kind: "business-model-view"
title: "Funds / Account"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000388"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Account"
view_id: "src-000388/04-account"
component_names: ["Account", "AccountContract", "AccountService", "CRSStatus", "CashAccount", "FATCAStatus", "InvestmentAccount", "InvestmentAccountContract", "InvestmentAccountPartyRole", "InvestmentAccountService", "InvestmentFundTax", "InvestmentPlan", "Reinvestment", "SecuritiesAccount", "SidePocket"]
source_locations: [{"worksheet": "Account", "cells": ["A27", "A28", "A29"], "pictures": [{"shape_id": 23607, "store_index": 7, "order": 1, "anchor": "A1:V25", "client_anchor": [2, 0, 0, 0, 0, 21, 528, 24, 154], "sha256": "90f7ef3e23a8279434c48806968f4054ec4a4a9f601fca33baf27812dfc07de7"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "90f7ef3e23a8279434c48806968f4054ec4a4a9f601fca33baf27812dfc07de7", "transcription_sha256": "f6fc6685bd5200f4e2c9311ecaef2c11d0b4712578adc5789e7babc838c153b0", "mermaid_sha256": "050cbf670556fce4fa08c8db3c921ed9f0e0d8351ddc2c95df5e3291f2e7818c", "nodes": 15, "edges": 19, "svg_sha256": "874e7ae590652bc528e95f359dbe3df5f96c4da23798cbee60532bb7aa5e6f96", "observation": "Traced the account, service and contract specializations and both tax-status links A13 and A14. The reconstruction omits the unexplained red outline of CRSStatus."}]
search_terms: "Funds / Account"
source_sha256: "6fce587cd53bfa62ff38b533b9e3a3e6d6ba0a4fea4e6033fed117a8412ab288"
---

# Funds / Account

**src-000388** · `Funds.xls` · worksheet `Account` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `A27` — An investment account contract is a specialisation of an account contract. 
- `A28` — The contract specifies services/parameters relative to the use of the account such as the frequency of statements.
- `A29` — An investment account contains a cash component and a securities component.

## Picture 1 — shape 23607 at A1:V25

Worksheet drawing order 1. PNG SHA-256 `90f7ef3e23a8279434c48806968f4054ec4a4a9f601fca33baf27812dfc07de7`.

Components shown in the picture include AccountContract, AccountService, Account, CashAccount, InvestmentAccount, SecuritiesAccount, InvestmentAccountContract, InvestmentAccountService, Reinvestment, InvestmentPlan, SidePocket, InvestmentFundTax, InvestmentAccountPartyRole, CRSStatus, FATCAStatus.

### Specializations

- **InvestmentAccountContract** specializes **AccountContract**.
- **InvestmentAccountService** specializes **AccountService**.
- **CashAccount** specializes **Account**.
- **InvestmentAccount** specializes **Account**.
- **SecuritiesAccount** specializes **Account**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `AccountContract` | `-` | `-` | `Account` | `-` | `-` |
| A2 | `AccountContract` | `-` | `-` | `AccountService` | `-` | `-` |
| A3 | `AccountService` | `-` | `-` | `Account` | `-` | `-` |
| A4 | `InvestmentAccountContract` | `-` | `-` | `InvestmentAccountService` | `-` | `-` |
| A5 | `InvestmentAccountContract` | `-` | `-` | `InvestmentAccount` | `-` | `-` |
| A6 | `InvestmentAccountService` | `-` | `-` | `Reinvestment` | `-` | `-` |
| A7 | `InvestmentAccountService` | `-` | `-` | `InvestmentPlan` | `-` | `SystematicInvestmentPlan` |
| A8 | `InvestmentAccount` | `-` | `-` | `CashAccount` | `-` | `-` |
| A9 | `InvestmentAccount` | `-` | `-` | `SecuritiesAccount` | `-` | `-` |
| A10 | `InvestmentAccount` | `-` | `-` | `SidePocket` | `-` | `-` |
| A11 | `InvestmentAccount` | `-` | `-` | `InvestmentFundTax` | `-` | `-` |
| A12 | `InvestmentAccount` | `-` | `-` | `InvestmentAccountPartyRole` | `-` | `-` |
| A13 | `InvestmentAccountPartyRole` | `-` | `InvestmentAccountParty` | `CRSStatus` | `-` | `-` |
| A14 | `InvestmentAccountPartyRole` | `-` | `-` | `FATCAStatus` | `-` | `-` |

### Picture observations and limitations

- Both tax status boxes are linked to InvestmentAccountPartyRole. The red outline on CRSStatus has no explanation in this view. Multiplicities are absent.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["AccountContract"]
class C1["AccountService"]
class C2["Account"]
class C3["CashAccount"]
class C4["InvestmentAccount"]
class C5["SecuritiesAccount"]
class C6["InvestmentAccountContract"]
class C7["InvestmentAccountService"]
class C8["Reinvestment"]
class C9["InvestmentPlan"]
class C10["SidePocket"]
class C11["InvestmentFundTax"]
class C12["InvestmentAccountPartyRole"]
class C13["CRSStatus"]
class C14["FATCAStatus"]
C0 <|-- C6
C1 <|-- C7
C2 <|-- C3
C2 <|-- C4
C2 <|-- C5
C0 -- C2 : A1
C0 -- C1 : A2
C1 -- C2 : A3
C6 -- C7 : A4
C6 -- C4 : A5
C7 -- C8 : A6
C7 -- C9 : A7
C4 -- C3 : A8
C4 -- C5 : A9
C4 -- C10 : A10
C4 -- C11 : A11
C4 -- C12 : A12
C12 -- C13 : A13
C12 -- C14 : A14
```

### Render comparison

Traced the account, service and contract specializations and both tax-status links A13 and A14. The reconstruction omits the unexplained red outline of CRSStatus.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AccountContract | Account Contract | [bc-03c0b70277540f9041e5](../../../business-components/bc-03c0b70277540f9041e5.md) |
| AccountService | Account Service | [bc-b7a729d4f1171206124a](../../../business-components/bc-b7a729d4f1171206124a.md) |
| CRSStatus | CRS Status | [bc-fa222efef62c7bf51854](../../../business-components/bc-fa222efef62c7bf51854.md) |
| CashAccount | Cash Account | [bc-4fda8c00d9da8ef77776](../../../business-components/bc-4fda8c00d9da8ef77776.md), [bc-e21b6d430ffd51b4fbe4](../../../business-components/bc-e21b6d430ffd51b4fbe4.md) |
| FATCAStatus | FATCA Status | [bc-a9a64ea1aac707d0a931](../../../business-components/bc-a9a64ea1aac707d0a931.md) |
| InvestmentAccount | Investment Account | [bc-18c510d816a88eb4a3fe](../../../business-components/bc-18c510d816a88eb4a3fe.md) |
| InvestmentAccountContract | Investment Account Contract | [bc-db7ef811ed610b537148](../../../business-components/bc-db7ef811ed610b537148.md) |
| InvestmentAccountPartyRole | Investment Account Party Role | [bc-88a7a2e52bcf3799ad8f](../../../business-components/bc-88a7a2e52bcf3799ad8f.md) |
| InvestmentAccountService | Investment Account Service | [bc-f222f67b3f4b17a64420](../../../business-components/bc-f222f67b3f4b17a64420.md) |
| InvestmentFundTax | Investment Fund Tax | [bc-4199ad0e94d2c9c14946](../../../business-components/bc-4199ad0e94d2c9c14946.md) |
| InvestmentPlan | Investment Plan | [bc-3e6c5f3d5f23fafb2fe9](../../../business-components/bc-3e6c5f3d5f23fafb2fe9.md) |
| Reinvestment | Reinvestment | [bc-6c4680c5443bc215934d](../../../business-components/bc-6c4680c5443bc215934d.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SidePocket | Side Pocket | [bc-19b0c48c5a47daa2e3bd](../../../business-components/bc-19b0c48c5a47daa2e3bd.md) |
