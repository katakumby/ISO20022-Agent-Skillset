---
template: false
document_kind: "business-model-view"
title: "Funds / Parties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000388"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Parties"
view_id: "src-000388/06-parties"
component_names: ["Account", "AccountPartyRole", "AdministratorRole", "Auditor", "FundAccountantRole", "FundAdministratorRole", "FundManagerRole", "FundPromoter", "Grantor", "InvestmentAccount", "InvestmentAccountPartyRole", "InvestmentFundPartyRole", "Investor", "LegalGuardianRole", "Nominee", "PlacementAgent", "Role", "Settlor", "TrusteeRole"]
source_locations: [{"worksheet": "Parties", "cells": [], "pictures": [{"shape_id": 18474, "store_index": 9, "order": 1, "anchor": "A6:U36", "client_anchor": [2, 0, 0, 5, 0, 20, 336, 35, 26], "sha256": "5c6ba891b2ade4dc54b6c3aaf2b174eb5bf7082d1c41e1eef7ffd7183c26defd"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "5c6ba891b2ade4dc54b6c3aaf2b174eb5bf7082d1c41e1eef7ffd7183c26defd", "transcription_sha256": "5567b44c7c2802c7843a3dbf69a3b20f1f9ccc2c007c9df4ebfb752691600866", "mermaid_sha256": "2330e91134683fbb7df31b58cba90f63420937d71eabaed25c4bb0f9bd7eb05d", "nodes": 19, "edges": 18, "svg_sha256": "d5607dd7d9030e74bcea070ff1f1346c2d37b6cc8916bcfbc5feded7c80b078d", "observation": "Compared both branches under Role, FundPromoter under FundManagerRole and the two distinct administrator roles. A1 connects AccountPartyRole with Account."}]
search_terms: "Funds / Parties"
source_sha256: "6fce587cd53bfa62ff38b533b9e3a3e6d6ba0a4fea4e6033fed117a8412ab288"
---

# Funds / Parties

**src-000388** · `Funds.xls` · worksheet `Parties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 18474 at A6:U36

Worksheet drawing order 1. PNG SHA-256 `5c6ba891b2ade4dc54b6c3aaf2b174eb5bf7082d1c41e1eef7ffd7183c26defd`.

Components shown in the picture include Role, InvestmentFundPartyRole, AccountPartyRole, Account, InvestmentAccountPartyRole, InvestmentAccount, Auditor, Settlor, FundAdministratorRole, FundAccountantRole, FundManagerRole, PlacementAgent, Grantor, FundPromoter, LegalGuardianRole, Investor, Nominee, TrusteeRole, AdministratorRole.

### Specializations

- **InvestmentFundPartyRole** specializes **Role**.
- **AccountPartyRole** specializes **Role**.
- **Auditor** specializes **InvestmentFundPartyRole**.
- **Settlor** specializes **InvestmentFundPartyRole**.
- **FundAdministratorRole** specializes **InvestmentFundPartyRole**.
- **FundAccountantRole** specializes **InvestmentFundPartyRole**.
- **FundManagerRole** specializes **InvestmentFundPartyRole**.
- **PlacementAgent** specializes **InvestmentFundPartyRole**.
- **Grantor** specializes **InvestmentFundPartyRole**.
- **FundPromoter** specializes **FundManagerRole**.
- **InvestmentAccountPartyRole** specializes **AccountPartyRole**.
- **InvestmentAccount** specializes **Account**.
- **LegalGuardianRole** specializes **InvestmentAccountPartyRole**.
- **Investor** specializes **InvestmentAccountPartyRole**.
- **Nominee** specializes **InvestmentAccountPartyRole**.
- **TrusteeRole** specializes **InvestmentAccountPartyRole**.
- **AdministratorRole** specializes **InvestmentAccountPartyRole**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `AccountPartyRole` | `*` | `PartyRole` | `Account` | `*` | `Account` |

### Picture observations and limitations

- The hierarchy distinguishes FundAdministratorRole under InvestmentFundPartyRole from AdministratorRole under InvestmentAccountPartyRole.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Role"]
class C1["InvestmentFundPartyRole"]
class C2["AccountPartyRole"]
class C3["Account"]
class C4["InvestmentAccountPartyRole"]
class C5["InvestmentAccount"]
class C6["Auditor"]
class C7["Settlor"]
class C8["FundAdministratorRole"]
class C9["FundAccountantRole"]
class C10["FundManagerRole"]
class C11["PlacementAgent"]
class C12["Grantor"]
class C13["FundPromoter"]
class C14["LegalGuardianRole"]
class C15["Investor"]
class C16["Nominee"]
class C17["TrusteeRole"]
class C18["AdministratorRole"]
C0 <|-- C1
C0 <|-- C2
C1 <|-- C6
C1 <|-- C7
C1 <|-- C8
C1 <|-- C9
C1 <|-- C10
C1 <|-- C11
C1 <|-- C12
C10 <|-- C13
C2 <|-- C4
C3 <|-- C5
C4 <|-- C14
C4 <|-- C15
C4 <|-- C16
C4 <|-- C17
C4 <|-- C18
C2 "*" -- "*" C3 : A1
```

### Render comparison

Compared both branches under Role, FundPromoter under FundManagerRole and the two distinct administrator roles. A1 connects AccountPartyRole with Account.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AccountPartyRole | Account Party Role | [bc-f77adea4d77cfc2842af](../../../business-components/bc-f77adea4d77cfc2842af.md) |
| AdministratorRole | Administrator Role | [bc-0d8c7bb06531c1efdbbe](../../../business-components/bc-0d8c7bb06531c1efdbbe.md) |
| Auditor | Auditor | [bc-22672dbd78b67a1437be](../../../business-components/bc-22672dbd78b67a1437be.md) |
| FundAccountantRole | Fund Accountant Role | [bc-9e5384054ecc297435fa](../../../business-components/bc-9e5384054ecc297435fa.md) |
| FundAdministratorRole | Fund Administrator Role | [bc-9efc3150d917a9e1dd5f](../../../business-components/bc-9efc3150d917a9e1dd5f.md) |
| FundManagerRole | Fund Manager Role | [bc-eda45adbf7d94f20bafe](../../../business-components/bc-eda45adbf7d94f20bafe.md) |
| FundPromoter | Fund Promoter | [bc-7642d70b935d2dc55ca8](../../../business-components/bc-7642d70b935d2dc55ca8.md) |
| Grantor | Grantor | [bc-f231db61cb61db0fcfeb](../../../business-components/bc-f231db61cb61db0fcfeb.md) |
| InvestmentAccount | Investment Account | [bc-18c510d816a88eb4a3fe](../../../business-components/bc-18c510d816a88eb4a3fe.md) |
| InvestmentAccountPartyRole | Investment Account Party Role | [bc-88a7a2e52bcf3799ad8f](../../../business-components/bc-88a7a2e52bcf3799ad8f.md) |
| InvestmentFundPartyRole | Investment Fund Party Role | [bc-e4bd116330e51170346b](../../../business-components/bc-e4bd116330e51170346b.md) |
| Investor | Investor | [bc-95b9d52dee168fbd0945](../../../business-components/bc-95b9d52dee168fbd0945.md) |
| LegalGuardianRole | Legal Guardian Role | [bc-bb3701235f319c12c371](../../../business-components/bc-bb3701235f319c12c371.md) |
| Nominee | Nominee | [bc-91f50d756699df390445](../../../business-components/bc-91f50d756699df390445.md) |
| PlacementAgent | Placement Agent | [bc-23de6e777e6d9eb12403](../../../business-components/bc-23de6e777e6d9eb12403.md) |
| Role | Role | [bc-24d2c7b28ac86769b1c4](../../../business-components/bc-24d2c7b28ac86769b1c4.md) |
| Settlor | Settlor | [bc-98d6a3c8d82fa54ce00a](../../../business-components/bc-98d6a3c8d82fa54ce00a.md) |
| TrusteeRole | Trustee Role | [bc-90db5e9bfc2c04238911](../../../business-components/bc-90db5e9bfc2c04238911.md) |
