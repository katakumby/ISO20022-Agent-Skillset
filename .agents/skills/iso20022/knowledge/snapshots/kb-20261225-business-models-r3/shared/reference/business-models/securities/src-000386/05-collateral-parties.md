---
template: false
document_kind: "business-model-view"
title: "Collateral / CollateralParties"
review_status: "needs-review"
domain: "securities"
collection: "business_model"
source_ids: ["src-000386"]
source_editions: []
limitations: ["Static model view. Edition unknown. Check individual picture qualifications before using a relationship."]
worksheet: "CollateralParties"
view_id: "src-000386/05-collateral-parties"
component_names: ["CollateralPartyRole", "GiverRole", "ServicingPartyRole", "TakerRole", "TripartyAgent"]
source_locations: [{"worksheet": "CollateralParties", "cells": [], "pictures": [{"shape_id": 19482, "store_index": 9, "order": 1, "anchor": "A1:A13", "client_anchor": [2, 0, 0, 0, 0, 0, 993, 12, 77], "sha256": "e3195570c9d5623c9c9b2f02a9a2a92a243175e6fab512a30ed090f944931697"}]}]
diagram_kind: "classDiagram"
origin: "source-reconstruction"
render_status: "passed"
picture_checks: [{"image_sha256": "e3195570c9d5623c9c9b2f02a9a2a92a243175e6fab512a30ed090f944931697", "transcription_sha256": "77917dca38847ce834107c4e20c18817fd761e39e716a85fcfe72a559e324ce8", "mermaid_sha256": "69bd931132dab9db3cae70269aed3a9ecdb68fb934db0ef07e622a7936788e94", "nodes": 5, "edges": 4, "svg_sha256": "752e89b0af89e2e67d84ba1cccec463b7ddb2450c6208911767a930503f46dd7", "observation": "Checked that GiverRole, ServicingPartyRole, TripartyAgent and TakerRole all point to CollateralPartyRole with hollow triangles."}]
search_terms: "Collateral / Collateral Parties"
source_sha256: "e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79"
---

# Collateral / CollateralParties

**src-000386** · `Collateral.xls` · worksheet `CollateralParties` · edition unknown · needs-review

[Workbook and notation](index.md) · [Component lookup](../../components.md)

## Worksheet notes

No cell text on this sheet. Use the picture evidence.

## Picture 1 — shape 19482 at A1:A13

Worksheet drawing order 1. PNG SHA-256 `e3195570c9d5623c9c9b2f02a9a2a92a243175e6fab512a30ed090f944931697`.

Components shown in the picture include CollateralPartyRole, GiverRole, ServicingPartyRole, TripartyAgent, TakerRole.

### Specializations

- **GiverRole** specializes **CollateralPartyRole**.
- **ServicingPartyRole** specializes **CollateralPartyRole**.
- **TripartyAgent** specializes **CollateralPartyRole**.
- **TakerRole** specializes **CollateralPartyRole**.

### Mermaid reconstruction

Numbers refer to this picture’s association rows. Hollow triangles point to the parent. The layout and colors are derived. Consult the table for role labels.

```mermaid
classDiagram
direction TB
class C0["CollateralPartyRole"]
class C1["GiverRole"]
class C2["ServicingPartyRole"]
class C3["TripartyAgent"]
class C4["TakerRole"]
C0 <|-- C1
C0 <|-- C2
C0 <|-- C3
C0 <|-- C4
```

### Render comparison

Checked that GiverRole, ServicingPartyRole, TripartyAgent and TakerRole all point to CollateralPartyRole with hollow triangles.

## Definition candidates

These links match exact labels. A name match alone cannot establish identity or message usage.

| Diagram label | Search terms | Component records |
|---|---|---|
| CollateralPartyRole | Collateral Party Role | [bc-ad89ab2aa9a3deccfa45](../../../business-components/bc-ad89ab2aa9a3deccfa45.md) |
| GiverRole | Giver Role | [bc-8bfaf1b7d6adee5557d2](../../../business-components/bc-8bfaf1b7d6adee5557d2.md) |
| ServicingPartyRole | Servicing Party Role | [bc-8f191eed850ae56e0712](../../../business-components/bc-8f191eed850ae56e0712.md) |
| TakerRole | Taker Role | [bc-925137f28cb367a647fe](../../../business-components/bc-925137f28cb367a647fe.md) |
| TripartyAgent | Triparty Agent | [bc-e3119fd249a8eb0243b1](../../../business-components/bc-e3119fd249a8eb0243b1.md) |
