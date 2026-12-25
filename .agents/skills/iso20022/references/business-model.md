# Business models

Use this guide for business components, elements, associations, multiplicities and specialization. The workbooks describe static views. Use [business evidence](business.md) for message flows and [schema evidence](schema.md) for XML structure. FX and trade views alone establish no message coverage.

## Find the right view

Use the installed retrieval helper as described in [retrieval](retrieval.md). Pin the first returned snapshot for all subsequent calls. The following examples show arguments after the script path.

| Question | Starting command |
| --- | --- |
| Which workbooks cover this area? | `links shared/reference/business-models/index.md` |
| Which Payments views show PaymentExecution? | `search PaymentExecution --kind business-model-view --under shared/reference/business-models/payments` |
| Where does a term occur across models? | `search "payment execution" --kind business-model-view --all-scopes` |
| Which definition variants exist? | `search PaymentExecution --kind business-concept --all-scopes` |
| Which names link views to existing definitions? | `search PaymentExecution --kind business-model-crosswalk --all-scopes` |

Use `payments`, `securities`, `fx` or `trade` as the final path segment or combine `--domain` with `--all-scopes`. Try the exact source spelling and a spaced form. Use the model index (`business-model-index`) and workbook pages (`business-model-workbook`) for navigation. A sheet title can recur in multiple workbooks.

For reverse lookup, find the row in `shared/reference/business-models/components.md` by name or `bc-*` identifier. Use the search result's `snippet_line` to read nearby rows and retrieve the table header separately. Confirm the exact row. A name match suggests candidates. Check each definition's full component rows, source occurrences and edition before selecting a variant. Preserve ambiguity if the publication is unknown.

## Read and cite

- Read the relevant view's complete relationship table, diagram notes and limitations. Match each role and multiplicity to its own association end. Preserve repeated edges and distinguish specialization from association. Never supply an absent multiplicity or silently reconcile conflicting labels.
- Separate workbook cell notes from diagram transcriptions and derived explanations. A role on a static diagram cannot identify the sender of a specific message. A view can omit components or elements shown elsewhere.
- Cite the packaged path, source ID, workbook, worksheet and original cell range or drawing shape and anchor. If multiple pictures appear on a sheet, identify the one supporting the claim. Run `outline PATH` and pass the full unique heading to `read PATH --section 'Picture 2 — shape 25621 at A1:S23'` for the second RiskEvaluation drawing. Subheadings such as `Association ends` can repeat. Use `metadata` for full locators and qualifications. An unknown publication edition stays unknown.
- State the applicable review status and uncertainty. A reviewed reference applies only to its recorded scope. Use `needs-review` evidence with its limitations and withhold conclusions that require unresolved details. A successful Mermaid render alone cannot verify diagram meaning.

## Trace a concept to a message

For a mixed question, follow both the workbook and the exact message. The steps below trace transaction-level `PmtTpInf` in `pacs.008.001.14`.

1. Resolve the message. In its schema, identify `CdtTrfTxInf` and the transaction type `CreditTransferTransaction73`. Keep the group header separate.
2. Locate the Payments `Execution` view. Read its diagram and worksheet notes separately. Compare the parent rows of `PaymentInitiation` and `PaymentInstruction` with the diagram. Multiple `PaymentExecution` records share that name.
3. For the 2025–2026 Payments Clearing and Settlement workbook, inspect `FullBusinessModel!A3109:F3121` and `Traces!A189:G189`. Run `search "CreditTransferTransaction73 PaymentTypeInformation" --kind extracted-table --source src-000164`. Verify the header, row and trace path to `PaymentExecution.ProcessingInstructions`.
4. Check the Message Definition Report §6.4.2.2, file page 740, for the element name and tag. Check the transaction type at XSD line 546 and the field declaration at line 223 (src-000169). Apply §6.3 C32, file page 714 (src-000163), for the group-header condition. Cite each layer. If the trace or exact message evidence is absent, leave the mapping unconfirmed.
