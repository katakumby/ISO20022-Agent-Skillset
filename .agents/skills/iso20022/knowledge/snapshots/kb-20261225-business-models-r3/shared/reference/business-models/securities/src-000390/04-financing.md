---
template: false
document_kind: "business-model-view"
title: "SettlementAndReconciliation / Financing"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000390"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "Financing"
view_id: "src-000390/04-financing"
component_names: ["Adjustment", "Agreement", "Asset", "AssetHolding", "Collateral", "CorporateActionEvent", "CorporateActionEventRegistration", "CurrencyExchange", "Debt", "Derivative", "ForeignExchangeTrade", "HaircutValuation", "Index", "Interest", "InterestCalculation", "InterestManagement", "InvestmentAccount", "InvestmentFund", "InvestmentFundClass", "Issuance", "LotBreakdown", "ObligationFulfilment", "Option", "PairOff", "SafekeepingPlace", "SecuritiesAccount", "SecuritiesBalance", "SecuritiesConversion", "SecuritiesFinancing", "SecuritiesFinancingAgreement", "SecuritiesLending", "SecuritiesOrder", "SecuritiesOrderExecutionInstruction", "SecuritiesPricing", "SecuritiesQuantity", "SecuritiesTrade", "SecuritiesTradeExecution", "SecuritiesTradeIdentification", "SecuritiesTransfer", "Security", "SourceOfPrice", "Tax", "TradingMarket", "VariableInterest"]
source_locations: [{"worksheet": "Financing", "cells": ["L5", "L7"], "pictures": [{"shape_id": 51243, "store_index": 7, "order": 1, "anchor": "A1:K15", "client_anchor": [2, 0, 0, 0, 0, 10, 752, 14, 230], "sha256": "18eb898586d5407f0d0ffac3772065f0af6392025bd428a46c7a9e42951adb10"}, {"shape_id": 51244, "store_index": 8, "order": 2, "anchor": "A18:AB120", "client_anchor": [2, 0, 0, 17, 0, 27, 672, 119, 77], "sha256": "45215e3275549acdb4fafb849c2e7d0e970da2075f37b08344dd69ac18abe2d1"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "18eb898586d5407f0d0ffac3772065f0af6392025bd428a46c7a9e42951adb10", "transcription_sha256": "648396d5df29f6ba0535e9f0e7de3ca7277a6e4d2637c3059c03a12444649a19", "mermaid_sha256": "15892650571933512f475dccad383f3e53df591e7760f623a8fae9107f9add20", "nodes": 9, "edges": 9, "svg_sha256": "6ccc3281294da3c2d191292594d611c5185620967be4ccbbbe7bc40d658beef1", "observation": "Verified arrows toward SecuritiesFinancing and Agreement, paired leg links A5 and A6 to SecuritiesTrade, and A7 to SecuritiesTradeExecution. Use the role table to distinguish the two legs."}, {"image_sha256": "45215e3275549acdb4fafb849c2e7d0e970da2075f37b08344dd69ac18abe2d1", "transcription_sha256": "20ebb5c46c862591bd896b8691439540216849ba0a09fca235ff88f1a15afc93", "mermaid_sha256": "84fc1fbef67fa1d5d4b8c38b943b3ce470311d4c26dc6f0e050f1df86abc6f23", "nodes": 40, "edges": 57, "svg_sha256": "47444fee1373bc2dc5df1ee47db9ed4b038e589ed51779ef04ac8fd866e90d3c", "observation": "Checked PairOff and Option generalizations, the investment account chain and the AssetHolding branches. Dense crossing lines around SecuritiesQuantity and SecuritiesPricing require the association table. SecuritiesFinancing attributes are in the notes. Only selected paths were traced visually."}]
search_terms: "Settlement And Reconciliation / Financing"
source_sha256: "b61b7b66b4b4ef508c88886e7504876973f94d8a0ec7d90e0c72359181b2c89a"
---

# SettlementAndReconciliation / Financing

**src-000390** · `SettlementAndReconciliation.xls` · worksheet `Financing` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

- `L5` — A financing trade can be a repurchase agreement, a reverse repurchase agreement, securities lending and borrowing.  
- `L7` — A securities financing process leads to "two" trades: an opening trade and the closing one.

## Picture 1 — shape 51243 at A1:K15

Worksheet drawing order 1. PNG SHA-256 `18eb898586d5407f0d0ffac3772065f0af6392025bd428a46c7a9e42951adb10`.

Components shown in the picture include Interest, InterestCalculation, InterestManagement, SecuritiesFinancing, SecuritiesLending, Agreement, SecuritiesFinancingAgreement, SecuritiesTrade, SecuritiesTradeExecution.

### Specializations

- **SecuritiesLending** specializes **SecuritiesFinancing**.
- **SecuritiesFinancingAgreement** specializes **Agreement**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `Interest` | `*` | `Interest` | `SecuritiesFinancing` | `*` | `SecuritiesFinancing` |
| A2 | `Interest` | `-` | `Interest` | `InterestCalculation` | `-` | `InterestCalculation` |
| A3 | `InterestCalculation` | `-` | `InterestCalculation` | `InterestManagement` | `-` | `RelatedInterestManagement` |
| A4 | `SecuritiesFinancing` | `0..1` | `SecuritiesFinancingTrade` | `SecuritiesFinancingAgreement` | `1` | `FinancingAgreement` |
| A5 | `SecuritiesFinancing` | `0..1` | `SecuritiesFinancingOpeningData` | `SecuritiesTrade` | `0..1` | `OpeningLegExecution` |
| A6 | `SecuritiesFinancing` | `0..1` | `SecuritiesFinancingClosingData` | `SecuritiesTrade` | `0..1` | `ClosingLegExecution` |
| A7 | `SecuritiesTrade` | `1` | `RelatedTrade` | `SecuritiesTradeExecution` | `*` | `TradingExecution` |

### Picture observations and limitations

- Opening and closing data connect to SecuritiesTrade through separately labeled green and red associations.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["Interest"]
class C1["InterestCalculation"]
class C2["InterestManagement"]
class C3["SecuritiesFinancing"]
class C4["SecuritiesLending"]
class C5["Agreement"]
class C6["SecuritiesFinancingAgreement"]
class C7["SecuritiesTrade"]
class C8["SecuritiesTradeExecution"]
C3 <|-- C4
C5 <|-- C6
C0 "*" -- "*" C3 : A1
C0 -- C1 : A2
C1 -- C2 : A3
C3 "0..1" -- "1" C6 : A4
C3 "0..1" -- "0..1" C7 : A5
C3 "0..1" -- "0..1" C7 : A6
C7 "1" -- "*" C8 : A7
```

### Render comparison

Verified arrows toward SecuritiesFinancing and Agreement, paired leg links A5 and A6 to SecuritiesTrade, and A7 to SecuritiesTradeExecution. Use the role table to distinguish the two legs.

## Picture 2 — shape 51244 at A18:AB120

Worksheet drawing order 2. PNG SHA-256 `45215e3275549acdb4fafb849c2e7d0e970da2075f37b08344dd69ac18abe2d1`.

Components shown in the picture include InvestmentFund, InvestmentFundClass, InvestmentAccount, Security, SecuritiesTransfer, SecuritiesAccount, SafekeepingPlace, SecuritiesBalance, SecuritiesQuantity, SecuritiesOrderExecutionInstruction, SecuritiesOrder, Adjustment, SecuritiesTradeIdentification, SecuritiesTrade, SecuritiesTradeExecution, ObligationFulfilment, PairOff, Tax, SourceOfPrice, TradingMarket, Issuance, LotBreakdown, CorporateActionEvent, CorporateActionEventRegistration, SecuritiesPricing, SecuritiesConversion, CurrencyExchange, ForeignExchangeTrade, VariableInterest, Index, Derivative, Option, Asset, AssetHolding, HaircutValuation, Collateral, SecuritiesFinancing, InterestCalculation, Debt, Interest.

### Specializations

- **PairOff** specializes **ObligationFulfilment**.
- **Option** specializes **Derivative**.

### Association ends

Each multiplicity belongs to the end next to it. A dash means no label transcribed. A question mark indicates uncertainty. Row order implies no direction or sequence.

| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |
|---|---|---|---|---|---|---|
| A1 | `InvestmentFund` | `-` | `-` | `InvestmentFundClass` | `-` | `-` |
| A2 | `InvestmentFundClass` | `-` | `InvestmentFundClass` | `InvestmentAccount` | `-` | `-` |
| A3 | `InvestmentAccount` | `-` | `-` | `SecuritiesAccount` | `-` | `-` |
| A4 | `Security` | `-` | `-` | `SecuritiesTransfer` | `-` | `-` |
| A5 | `Security` | `-` | `SecurityIdentification` | `SecuritiesQuantity` | `-` | `-` |
| A6 | `SecuritiesTransfer` | `-` | `-` | `Tax` | `-` | `TransferTax` |
| A7 | `SecuritiesTransfer` | `-` | `-` | `SecuritiesAccount` | `-` | `Account` |
| A8 | `SecuritiesTransfer` | `-` | `-` | `SecuritiesQuantity` | `-` | `TransferredQuantity` |
| A9 | `SecuritiesAccount` | `-` | `-` | `SafekeepingPlace` | `-` | `-` |
| A10 | `SecuritiesAccount` | `-` | `-` | `SecuritiesBalance` | `-` | `-` |
| A11 | `SafekeepingPlace` | `-` | `-` | `SecuritiesBalance` | `-` | `-` |
| A12 | `SecuritiesAccount` | `-` | `OrderingAccount` | `SecuritiesOrder` | `-` | `-` |
| A13 | `SecuritiesBalance` | `-` | `AvailableQuantityBalance` | `SecuritiesQuantity` | `-` | `AvailableQuantity` |
| A14 | `SecuritiesBalance` | `-` | `AggregateQuantityBalance` | `SecuritiesQuantity` | `-` | `AggregateQuantity` |
| A15 | `PairOff` | `-` | `-` | `SecuritiesQuantity` | `-` | `-` |
| A16 | `SecuritiesOrderExecutionInstruction` | `-` | `ExecutionInstructions` | `SecuritiesOrder` | `-` | `-` |
| A17 | `Adjustment` | `-` | `-` | `SecuritiesOrder` | `-` | `-` |
| A18 | `SecuritiesOrder` | `-` | `-` | `SecuritiesQuantity` | `-` | `OrderedQuantity` |
| A19 | `SecuritiesOrder` | `-` | `-` | `SecuritiesTrade` | `-` | `OrderExecution` |
| A20 | `SecuritiesTradeIdentification` | `-` | `SecuritiesTradeRelatedIdentifications` | `SecuritiesTrade` | `-` | `IdentifiedTrade` |
| A21 | `SecuritiesTrade` | `-` | `-` | `SecuritiesTradeExecution` | `-` | `TradingExecution` |
| A22 | `SecuritiesTradeExecution` | `-` | `-` | `SecuritiesPricing` | `-` | `DealPrice` |
| A23 | `SecuritiesOrder` | `-` | `Order` | `SecuritiesPricing` | `-` | `OrderPrice` |
| A24 | `SecuritiesOrder` | `-` | `-` | `TradingMarket` | `-` | `PlaceOfTrade` |
| A25 | `SourceOfPrice` | `-` | `-` | `TradingMarket` | `-` | `MarketIdentification` |
| A26 | `LotBreakdown` | `-` | `QuoteLot` | `TradingMarket` | `-` | `QuoteLotMarket` |
| A27 | `LotBreakdown` | `-` | `RoundLot` | `TradingMarket` | `-` | `RoundLotMarket` |
| A28 | `LotBreakdown` | `-` | `-` | `SecuritiesPricing` | `-` | `LotPrice` |
| A29 | `TradingMarket` | `-` | `MinimumTradedQuantityMarket` | `SecuritiesQuantity` | `-` | `MinimumTradedNominalQuantity` |
| A30 | `TradingMarket` | `-` | `MaximumTradedQuantityMarket` | `SecuritiesQuantity` | `-` | `MaximumTradedNominalQuantity` |
| A31 | `TradingMarket` | `-` | `IssuePlace` | `Issuance` | `-` | `-` |
| A32 | `Issuance` | `-` | `-` | `SecuritiesQuantity` | `-` | `Minimum` |
| A33 | `Issuance` | `-` | `-` | `SecuritiesPricing` | `-` | `OriginalIssueDiscount` |
| A34 | `Issuance` | `-` | `-` | `CorporateActionEvent` | `-` | `EventInformation` |
| A35 | `CorporateActionEvent` | `-` | `-` | `CorporateActionEventRegistration` | `-` | `-` |
| A36 | `CorporateActionEvent` | `-` | `-` | `CurrencyExchange` | `-` | `ExchangeRate` |
| A37 | `SecuritiesPricing` | `-` | `ConversionPrice` | `SecuritiesConversion` | `-` | `-` |
| A38 | `SecuritiesConversion` | `-` | `CurrencyExchangeForSecuritiesConversion` | `CurrencyExchange` | `-` | `ConversionUnitCurrency` |
| A39 | `CurrencyExchange` | `-` | `AgreedRate` | `ForeignExchangeTrade` | `-` | `CurrencyExchangeForForeignExchangeTrade` |
| A40 | `CurrencyExchange` | `-` | `ExchangeRate` | `AssetHolding` | `-` | `-` |
| A41 | `CurrencyExchange` | `-` | `-` | `Tax` | `-` | `-` |
| A42 | `Tax` | `-` | `InterestTax` | `Interest` | `-` | `-` |
| A43 | `VariableInterest` | `-` | `-` | `Index` | `-` | `-` |
| A44 | `Index` | `-` | `-` | `SecuritiesPricing` | `-` | `-` |
| A45 | `VariableInterest` | `-` | `-` | `InterestCalculation` | `-` | `-` |
| A46 | `InterestCalculation` | `-` | `NextInterest` | `Debt` | `-` | `DebtInstrument` |
| A47 | `InterestCalculation` | `-` | `-` | `Interest` | `-` | `-` |
| A48 | `Interest` | `-` | `-` | `SecuritiesFinancing` | `-` | `-` |
| A49 | `Interest` | `-` | `-` | `AssetHolding` | `-` | `-` |
| A50 | `SecuritiesFinancing` | `-` | `-` | `SecuritiesPricing` | `-` | `EndPrice` |
| A51 | `Derivative` | `-` | `-` | `SecuritiesPricing` | `-` | `ExercisePrice` |
| A52 | `Derivative` | `-` | `-` | `Asset` | `-` | `UnderlyingAsset` |
| A53 | `Asset` | `-` | `-` | `AssetHolding` | `-` | `AssetValue` |
| A54 | `AssetHolding` | `-` | `-` | `HaircutValuation` | `-` | `Haircut` |
| A55 | `AssetHolding` | `-` | `-` | `Collateral` | `-` | `-` |

### Picture observations and limitations

- The second Financing image is a wide network of components. Most connectors omit multiplicities. InterestTax is printed well above the outer Tax to Interest connector. The labels around CurrencyExchange and the two quantity links to TradingMarket merit visual verification.
- SecuritiesFinancing elements of type CurrencyAndAmount are DealAmount, ForfeitRepurchaseAmount, OpeningSettlementAmount, PremiumAmount, TerminationAmountPerPieceOfCollateral and TerminationTransactionAmount.
- SecuritiesFinancing elements of type ISODateTime are OpeningSettlementDate, RateChangeDateTime, TerminationDateTime and EarliestCallBackDate.
- SecuritiesFinancing elements of type YesNoIndicator are InterestPayment, MaturityDateModification [0..1], RevaluationIndicator, ReturnLegInstruction and SpreadTransaction.
- SecuritiesFinancing elements RepurchaseRate and StockLoanMargin use PercentageRate. Identification and VariableRateSupport use Max35Text. TotalNumberOfCollateralInstructions and TransactionCallDelay use Max3NumericText. RepurchaseType uses RepurchaseTypeCode. Type uses SecuritiesTransactionTypeV2Code.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["InvestmentFund"]
class C1["InvestmentFundClass"]
class C2["InvestmentAccount"]
class C3["Security"]
class C4["SecuritiesTransfer"]
class C5["SecuritiesAccount"]
class C6["SafekeepingPlace"]
class C7["SecuritiesBalance"]
class C8["SecuritiesQuantity"]
class C9["SecuritiesOrderExecutionInstruction"]
class C10["SecuritiesOrder"]
class C11["Adjustment"]
class C12["SecuritiesTradeIdentification"]
class C13["SecuritiesTrade"]
class C14["SecuritiesTradeExecution"]
class C15["ObligationFulfilment"]
class C16["PairOff"]
class C17["Tax"]
class C18["SourceOfPrice"]
class C19["TradingMarket"]
class C20["Issuance"]
class C21["LotBreakdown"]
class C22["CorporateActionEvent"]
class C23["CorporateActionEventRegistration"]
class C24["SecuritiesPricing"]
class C25["SecuritiesConversion"]
class C26["CurrencyExchange"]
class C27["ForeignExchangeTrade"]
class C28["VariableInterest"]
class C29["Index"]
class C30["Derivative"]
class C31["Option"]
class C32["Asset"]
class C33["AssetHolding"]
class C34["HaircutValuation"]
class C35["Collateral"]
class C36["SecuritiesFinancing"]
class C37["InterestCalculation"]
class C38["Debt"]
class C39["Interest"]
C15 <|-- C16
C30 <|-- C31
C0 -- C1 : A1
C1 -- C2 : A2
C2 -- C5 : A3
C3 -- C4 : A4
C3 -- C8 : A5
C4 -- C17 : A6
C4 -- C5 : A7
C4 -- C8 : A8
C5 -- C6 : A9
C5 -- C7 : A10
C6 -- C7 : A11
C5 -- C10 : A12
C7 -- C8 : A13
C7 -- C8 : A14
C16 -- C8 : A15
C9 -- C10 : A16
C11 -- C10 : A17
C10 -- C8 : A18
C10 -- C13 : A19
C12 -- C13 : A20
C13 -- C14 : A21
C14 -- C24 : A22
C10 -- C24 : A23
C10 -- C19 : A24
C18 -- C19 : A25
C21 -- C19 : A26
C21 -- C19 : A27
C21 -- C24 : A28
C19 -- C8 : A29
C19 -- C8 : A30
C19 -- C20 : A31
C20 -- C8 : A32
C20 -- C24 : A33
C20 -- C22 : A34
C22 -- C23 : A35
C22 -- C26 : A36
C24 -- C25 : A37
C25 -- C26 : A38
C26 -- C27 : A39
C26 -- C33 : A40
C26 -- C17 : A41
C17 -- C39 : A42
C28 -- C29 : A43
C29 -- C24 : A44
C28 -- C37 : A45
C37 -- C38 : A46
C37 -- C39 : A47
C39 -- C36 : A48
C39 -- C33 : A49
C36 -- C24 : A50
C30 -- C24 : A51
C30 -- C32 : A52
C32 -- C33 : A53
C33 -- C34 : A54
C33 -- C35 : A55
```

### Render comparison

Checked PairOff and Option generalizations, the investment account chain and the AssetHolding branches. Dense crossing lines around SecuritiesQuantity and SecuritiesPricing require the association table. SecuritiesFinancing attributes are in the notes. Only selected paths were traced visually.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| Adjustment | Adjustment | [bc-04aa963ac0863527945c](../../../business-components/bc-04aa963ac0863527945c.md) |
| Agreement | Agreement | [bc-ec362d290bd9bb2d6fcb](../../../business-components/bc-ec362d290bd9bb2d6fcb.md) |
| Asset | Asset | [bc-87860832834678110ffe](../../../business-components/bc-87860832834678110ffe.md), [bc-b6605fb2de1fb99567ff](../../../business-components/bc-b6605fb2de1fb99567ff.md), [bc-ce11847d7df25ab37c5a](../../../business-components/bc-ce11847d7df25ab37c5a.md) |
| AssetHolding | Asset Holding | [bc-819d0dd13d9ea80017da](../../../business-components/bc-819d0dd13d9ea80017da.md) |
| Collateral | Collateral | [bc-f860830f445fb695af77](../../../business-components/bc-f860830f445fb695af77.md) |
| CorporateActionEvent | Corporate Action Event | [bc-648c01dd074600c5fc56](../../../business-components/bc-648c01dd074600c5fc56.md), [bc-75065c4d72b4fc93dbd7](../../../business-components/bc-75065c4d72b4fc93dbd7.md), [bc-9a03dfa9ef86b81a3985](../../../business-components/bc-9a03dfa9ef86b81a3985.md), [bc-9b9747a4637220eff0d2](../../../business-components/bc-9b9747a4637220eff0d2.md) |
| CorporateActionEventRegistration | Corporate Action Event Registration | [bc-1b851a1d6f226428c7ff](../../../business-components/bc-1b851a1d6f226428c7ff.md) |
| CurrencyExchange | Currency Exchange | [bc-34731f533c7e6210a4f1](../../../business-components/bc-34731f533c7e6210a4f1.md), [bc-6d0ca75e01a4ac88622b](../../../business-components/bc-6d0ca75e01a4ac88622b.md) |
| Debt | Debt | [bc-2a294c399ae2b508abad](../../../business-components/bc-2a294c399ae2b508abad.md), [bc-dda11c63c9c9363eec9e](../../../business-components/bc-dda11c63c9c9363eec9e.md) |
| Derivative | Derivative | [bc-193a5b9ad6608bdde1d6](../../../business-components/bc-193a5b9ad6608bdde1d6.md) |
| ForeignExchangeTrade | Foreign Exchange Trade | [bc-4fe7cfd8b88443732a3c](../../../business-components/bc-4fe7cfd8b88443732a3c.md), [bc-d3692c712ecbaad3209b](../../../business-components/bc-d3692c712ecbaad3209b.md) |
| HaircutValuation | Haircut Valuation | [bc-6e97e5b07d0fc3567005](../../../business-components/bc-6e97e5b07d0fc3567005.md) |
| Index | Index | [bc-6368285532019d13cc36](../../../business-components/bc-6368285532019d13cc36.md) |
| Interest | Interest | [bc-5a1033f0a369596d5a63](../../../business-components/bc-5a1033f0a369596d5a63.md) |
| InterestCalculation | Interest Calculation | [bc-38534959a5f65ef56096](../../../business-components/bc-38534959a5f65ef56096.md) |
| InterestManagement | Interest Management | [bc-eb328ab8997398f9cfcc](../../../business-components/bc-eb328ab8997398f9cfcc.md) |
| InvestmentAccount | Investment Account | [bc-18c510d816a88eb4a3fe](../../../business-components/bc-18c510d816a88eb4a3fe.md) |
| InvestmentFund | Investment Fund | [bc-3b17b2e699d0b8c29f95](../../../business-components/bc-3b17b2e699d0b8c29f95.md) |
| InvestmentFundClass | Investment Fund Class | [bc-1089e9d8af2a0cd64ee7](../../../business-components/bc-1089e9d8af2a0cd64ee7.md) |
| Issuance | Issuance | [bc-7d8739f474d308a4a300](../../../business-components/bc-7d8739f474d308a4a300.md) |
| LotBreakdown | Lot Breakdown | [bc-08236811cf351f1681e6](../../../business-components/bc-08236811cf351f1681e6.md) |
| ObligationFulfilment | Obligation Fulfilment | [bc-7f3fc59307f3e665e407](../../../business-components/bc-7f3fc59307f3e665e407.md) |
| Option | Option | [bc-e34a3405c754ea8c7155](../../../business-components/bc-e34a3405c754ea8c7155.md) |
| PairOff | Pair Off | [bc-8b5c2deb20538dd935f7](../../../business-components/bc-8b5c2deb20538dd935f7.md) |
| SafekeepingPlace | Safekeeping Place | [bc-894cef4becec0f8593f7](../../../business-components/bc-894cef4becec0f8593f7.md), [bc-d7537dec2f3ab540e9a6](../../../business-components/bc-d7537dec2f3ab540e9a6.md) |
| SecuritiesAccount | Securities Account | [bc-2ec6ceb3eba4a954f1a0](../../../business-components/bc-2ec6ceb3eba4a954f1a0.md) |
| SecuritiesBalance | Securities Balance | [bc-be8dc03e8889f0ff1fc6](../../../business-components/bc-be8dc03e8889f0ff1fc6.md) |
| SecuritiesConversion | Securities Conversion | [bc-6cba2571ac467da74105](../../../business-components/bc-6cba2571ac467da74105.md) |
| SecuritiesFinancing | Securities Financing | [bc-057d47f429d728ea65d4](../../../business-components/bc-057d47f429d728ea65d4.md) |
| SecuritiesFinancingAgreement | Securities Financing Agreement | [bc-743f466f4aa6023d981f](../../../business-components/bc-743f466f4aa6023d981f.md) |
| SecuritiesLending | Securities Lending | [bc-1779c4567adb37c82c68](../../../business-components/bc-1779c4567adb37c82c68.md) |
| SecuritiesOrder | Securities Order | [bc-c938575f0889cb96215f](../../../business-components/bc-c938575f0889cb96215f.md), [bc-e970e1551622c18cea65](../../../business-components/bc-e970e1551622c18cea65.md) |
| SecuritiesOrderExecutionInstruction | Securities Order Execution Instruction | [bc-3022af57ae5e62e2b52c](../../../business-components/bc-3022af57ae5e62e2b52c.md) |
| SecuritiesPricing | Securities Pricing | [bc-7300499c86791ac12ffd](../../../business-components/bc-7300499c86791ac12ffd.md) |
| SecuritiesQuantity | Securities Quantity | [bc-8cbba10ca914faa6cd02](../../../business-components/bc-8cbba10ca914faa6cd02.md), [bc-eb3fa0c6a18cb359935a](../../../business-components/bc-eb3fa0c6a18cb359935a.md) |
| SecuritiesTrade | Securities Trade | [bc-cacdabc7b3d47e9b7b24](../../../business-components/bc-cacdabc7b3d47e9b7b24.md) |
| SecuritiesTradeExecution | Securities Trade Execution | [bc-854b1f66f9a7836895cf](../../../business-components/bc-854b1f66f9a7836895cf.md) |
| SecuritiesTradeIdentification | Securities Trade Identification | [bc-bd0cd42d14c188c2ad1a](../../../business-components/bc-bd0cd42d14c188c2ad1a.md) |
| SecuritiesTransfer | Securities Transfer | [bc-17225eaf2b81671def32](../../../business-components/bc-17225eaf2b81671def32.md), [bc-8137c6561b8000e1a45e](../../../business-components/bc-8137c6561b8000e1a45e.md) |
| Security | Security | [bc-4f8addc5d017fd073013](../../../business-components/bc-4f8addc5d017fd073013.md) |
| SourceOfPrice | Source Of Price | [bc-eff806a915d8a016ae85](../../../business-components/bc-eff806a915d8a016ae85.md) |
| Tax | Tax | [bc-b7e53c3a57e16730ee76](../../../business-components/bc-b7e53c3a57e16730ee76.md) |
| TradingMarket | Trading Market | [bc-e6d979e9ac91f3dfb08c](../../../business-components/bc-e6d979e9ac91f3dfb08c.md) |
| VariableInterest | Variable Interest | [bc-eb256a646170ab59deca](../../../business-components/bc-eb256a646170ab59deca.md) |
