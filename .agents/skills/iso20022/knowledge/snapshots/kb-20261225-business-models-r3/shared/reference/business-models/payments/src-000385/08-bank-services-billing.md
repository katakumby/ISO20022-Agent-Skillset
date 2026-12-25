---
template: false
document_kind: "business-model-view"
title: "Payments / Bank Services Billing"
review_status: "needs-review"
domain: "payments"
collection: "business_model"
source_ids: ["src-000385"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Bank Services Billing"
view_id: "src-000385/08-bank-services-billing"
component_names: ["Account", "AccountOwnerRole", "AccountPartyRole", "AccountService", "AccountServicerRole", "Balance", "BankOperation", "BankTransaction", "CashAccount", "CashAccountContract", "CashAccountService", "CashEntry", "Charges", "CurrencyExchange", "DateTimePeriod", "Entry", "Tax"]
source_locations: [{"worksheet": "Bank Services Billing", "cells": [], "pictures": [{"shape_id": 34820, "store_index": 11, "order": 1, "anchor": "A1:Y31", "client_anchor": [2, 0, 0, 0, 0, 24, 256, 30, 160], "sha256": "934f7442b074bbfadcdeb7362c1317632d856d9ade5cfc0be7b3ba8f6fcb4d1b"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "934f7442b074bbfadcdeb7362c1317632d856d9ade5cfc0be7b3ba8f6fcb4d1b", "transcription_sha256": "36a84d097ce65796b1855bba3713c766983e5ff941cd9b184cbca772296df9da", "mermaid_sha256": "d31b85670a1e29e9f48156e70b02884b323a58ac65153220dbf869c12f0a491e", "nodes": 17, "edges": 20, "svg_sha256": "b3005a7b46dffb4894db0d43583ef18037e3b3dc56691a60dee9736858bef960", "observation": "Checked account and service hierarchies, the Entry and Balance branches and absence of multiplicity labels."}]
search_terms: "Payments / Bank Services Billing"
source_sha256: "f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9"
---

# Payments / Bank Services Billing

**src-000385** · `Payments.xls` · worksheet `Bank Services Billing` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 34820 at A1:Y31

Worksheet drawing order 1. PNG SHA-256 `934f7442b074bbfadcdeb7362c1317632d856d9ade5cfc0be7b3ba8f6fcb4d1b`.

Components shown in the picture include Tax, CurrencyExchange, Account, AccountPartyRole, CashAccount, AccountServicerRole, AccountOwnerRole, Charges, AccountService, CashAccountService, CashAccountContract, DateTimePeriod, BankOperation, BankTransaction, Entry, Balance, CashEntry.

### Specializations

- **CashAccount** specializes **Account**.
- **AccountServicerRole** specializes **AccountPartyRole**.
- **AccountOwnerRole** specializes **AccountPartyRole**.
- **CashAccountService** specializes **AccountService**.
- **BankOperation** specializes **CashAccountService**.
- **CashEntry** specializes **Entry**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Tax` | `-` | `-` | `CurrencyExchange` | `-` | `-` |
| A2 | `CurrencyExchange` | `-` | `-` | `Account` | `-` | `-` |
| A3 | `Tax` | `-` | `-` | `CashAccount` | `-` | `TaxAccount` |
| A4 | `Account` | `-` | `-` | `AccountPartyRole` | `-` | `PartyRole` |
| A5 | `Account` | `-` | `-` | `DateTimePeriod` | `-` | `ReportedPeriod` |
| A6 | `Account` | `-` | `-` | `Entry` | `-` | `-` |
| A7 | `Account` | `-` | `-` | `Balance` | `-` | `-` |
| A8 | `Charges` | `-` | `AccountAdministrationCharge` | `AccountService` | `-` | `Services` |
| A9 | `CashAccount` | `-` | `-` | `CashAccountService` | `-` | `-` |
| A10 | `CashAccount` | `-` | `-` | `CashAccountContract` | `-` | `-` |
| A11 | `CashAccountService` | `-` | `Services` | `CashAccountContract` | `-` | `-` |
| A12 | `BankOperation` | `-` | `-` | `BankTransaction` | `-` | `OperationType` |
| A13 | `BankTransaction` | `-` | `-` | `Entry` | `-` | `-` |
| A14 | `Entry` | `-` | `BalanceEntry` | `Balance` | `-` | `-` |

### Picture observations and limitations

- No multiplicities are shown. OperationType has a minus sign and DateTimePeriod carries the DICO_BusinessComponentsDataTypes package label.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Tax"]
class C1["CurrencyExchange"]
class C2["Account"]
class C3["AccountPartyRole"]
class C4["CashAccount"]
class C5["AccountServicerRole"]
class C6["AccountOwnerRole"]
class C7["Charges"]
class C8["AccountService"]
class C9["CashAccountService"]
class C10["CashAccountContract"]
class C11["DateTimePeriod"]
class C12["BankOperation"]
class C13["BankTransaction"]
class C14["Entry"]
class C15["Balance"]
class C16["CashEntry"]
C2 <|-- C4
C3 <|-- C5
C3 <|-- C6
C8 <|-- C9
C9 <|-- C12
C14 <|-- C16
C0 -- C1 : A1
C1 -- C2 : A2
C0 -- C4 : A3
C2 -- C3 : A4
C2 -- C11 : A5
C2 -- C14 : A6
C2 -- C15 : A7
C7 -- C8 : A8
C4 -- C9 : A9
C4 -- C10 : A10
C9 -- C10 : A11
C12 -- C13 : A12
C13 -- C14 : A13
C14 -- C15 : A14
```

### Render comparison

Checked account and service hierarchies, the Entry and Balance branches and absence of multiplicity labels.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Account | Account | [bc-4e495b8419942b04fd71](../../../business-components/bc-4e495b8419942b04fd71.md) |
| AccountOwnerRole | Account Owner Role | [bc-b2f06e2fe55728412fe2](../../../business-components/bc-b2f06e2fe55728412fe2.md) |
| AccountPartyRole | Account Party Role | [bc-f77adea4d77cfc2842af](../../../business-components/bc-f77adea4d77cfc2842af.md) |
| AccountService | Account Service | [bc-b7a729d4f1171206124a](../../../business-components/bc-b7a729d4f1171206124a.md) |
| AccountServicerRole | Account Servicer Role | [bc-11b811aa7b53717bee35](../../../business-components/bc-11b811aa7b53717bee35.md) |
| Balance | Balance | [bc-e26eac9ccf22d3001504](../../../business-components/bc-e26eac9ccf22d3001504.md) |
| BankOperation | Bank Operation | [bc-1ce292b5acd3a5feb72d](../../../business-components/bc-1ce292b5acd3a5feb72d.md) |
| BankTransaction | Bank Transaction | [bc-8e2f6685d0a8b5db2dd1](../../../business-components/bc-8e2f6685d0a8b5db2dd1.md) |
| CashAccount | Cash Account | [bc-4fda8c00d9da8ef77776](../../../business-components/bc-4fda8c00d9da8ef77776.md), [bc-e21b6d430ffd51b4fbe4](../../../business-components/bc-e21b6d430ffd51b4fbe4.md) |
| CashAccountContract | Cash Account Contract | [bc-6085a708e86cb7bb5db9](../../../business-components/bc-6085a708e86cb7bb5db9.md) |
| CashAccountService | Cash Account Service | [bc-3a5ad9cdde28e2bf11c9](../../../business-components/bc-3a5ad9cdde28e2bf11c9.md) |
| CashEntry | Cash Entry | [bc-a8cf407e691b4bb8d6b9](../../../business-components/bc-a8cf407e691b4bb8d6b9.md) |
| Charges | Charges | [bc-813965e3665c8b53be80](../../../business-components/bc-813965e3665c8b53be80.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| DateTimePeriod | Date Time Period | [bc-420f6b7b61cb1a61affe](../../../business-components/bc-420f6b7b61cb1a61affe.md) |
| Entry | Entry | [bc-7f7726e117bc259f0899](../../../business-components/bc-7f7726e117bc259f0899.md) |
| Tax | Tax | [bc-b7e53c3a57e16730ee76](../../../business-components/bc-b7e53c3a57e16730ee76.md) |
