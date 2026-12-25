# Business model refresh

Use this workflow for local `raw-input/business_model/Business_Model_{Payments,Securities,FX,Trade}/*.xls` files. It works with the research-core installation in this checkout. The message and publication workflow uses different tools.

## Prerequisites and scope

Use Python 3.10+ with SQLite FTS5 and `olefile` (tested with 0.47). Materialize the registered Git LFS index before staging. The active snapshot supplies the definitions. Staging checks the source registers of all retained snapshots to preserve source IDs after rollback. Run one stage operation at a time in each checkout. Research never needs the workbook reader. The commands below assume the repository root and use the Bash variables shown.

```bash
tool=.agents/skills/iso20022-refresh/scripts
skill=.agents/skills/iso20022
python3 -B -X utf8 "$tool/business_models.py" --root . scan
python3 -B -X utf8 "$tool/business_models.py" --root . scan --domain payments
```

Choose the requested domain or repeated `--file raw-input/business_model/Business_Model_Payments/Payments.xls` values. Use `--all` for the whole collection. A scan writes nothing. Inspect new, registered, revised and additional occurrences, the selected hashes, base ID and deferred files. Use the same scope and the returned fingerprint for extraction. If all selected occurrences are registered, there is nothing to publish.

```bash
python3 -B -X utf8 "$tool/business_models.py" --root . extract --domain payments --fingerprint "$fingerprint"
```

Use the returned `selection` path as `selection` below. Under `work/business-models/<fingerprint>/` the selection pins the base manifest, register and inputs. Each distinct new workbook has a checksum-named JSON inventory. Byte-identical files share the first selected occurrence’s transcription and source ID. Match the OfficeArt picture reference, order, shape ID, client anchor and SHA-256 to `assets/<hash>.png`. Inspect the PNG and placed source together. Retain every occurrence of repeated artwork. Record overlapping and unplaced images separately. The reader rejects unsupported cell types, workbook structures and drawing formats. Extend it with tests if those occur.

## Review new evidence

Preserve prior review records before updating a workbook. Compare sheet order, text cells, drawing order and decoded pixels using an independent reader with macros and links disabled. Record the results against the actual source checksum in `scripts/models/reconciliation.json`. Check placement and visibility in a worksheet rendering. Record limitations. Introductory examples are recognized by exact PNG hashes in `model_pages.py`. Inspect any new example before extending this list.

For each selected new or revised source, author `scripts/models/<workbook stem>.txt` from the exact figures. Its first line is `sha256 <workbook digest>`. Use one section per topic picture, matching the original worksheet spelling and one-based drawing order. The format is illustrated by the following excerpt.

```text
[Execution--1]
+ PaymentExecution Payment PaymentInitiation PaymentInstruction
PaymentInitiation < PaymentExecution
PaymentInstruction < PaymentExecution
Payment * Payment -- PaymentExecution 1..* PaymentExecution
! The generalization is distinct from the Previous and Next association.
```

List every displayed node with `+`. Each association end uses component, multiplicity and local role, in that order. A dash means no visible label and a question mark means unresolved. Preserve multiple edges and self-associations. Record attributes, directional arrows, differences in labels, uncertainty and any omitted graphical detail in observation lines beginning with `!`. No semantic conclusion follows solely from a name match.

```bash
python3 -B -X utf8 "$tool/business_models.py" --root . diagrams --selection "$selection"
MODEL_PREVIEWS=1 node "$tool/render_models.cjs" "$input_dir" "$render_dir" "$mermaid_bundle" "$browser_executable"
```

Use the returned Mermaid directory for `input_dir`, a fresh review directory for `render_dir`, local Playwright, a local Mermaid browser bundle and a Chromium-compatible executable. The supplied records used Mermaid 12.3.0. The renderer checks node and edge counts. Match the `diagram-inputs.json` picture keys to the rendered `report.json` by Mermaid SHA-256. Compare every preview against the placed original and the two-ended table. Store each actual observation and the input, transcription, Mermaid and SVG digests with node and edge counts in `scripts/models/review.json`. Keep the renderer and browser identity. Review is specific to those hashes. Do not copy previous evidence to changed diagrams.

## Stage and release

Set `candidate` to an unused portable ID and `base` to the scan's snapshot ID. Allow space for a complete independent snapshot. Staging preserves earlier versions, reuses registered byte identities, rejects stale inputs and leaves the active pointer untouched. It adds workbook and view pages along with the component lookup, source pages, coverage and export records. Changed bytes at an existing path keep separate IDs. The source publication edition stays unknown unless supported. New views remain `needs-review` even after mechanical verification.

```bash
python3 -B -X utf8 "$tool/business_models.py" --root . stage --selection "$selection" --snapshot "$candidate"
python3 -B -X utf8 "$tool/business_models.py" --root . verify --snapshot "$candidate"
python3 -B -X utf8 "$tool/test_models.py" -v
python3 -B -X utf8 "$tool/check_models.py" --skill "$skill" --snapshot "$candidate"
```

Inspect the staged report beside the selection, including counts, links and unresolved evidence. Sample independent lookups against the pinned candidate. Check the [research guide](../../iso20022/references/business-model.md) for the distinction between diagrams, definitions and exact traces. The tests include the original nine-file regression baseline. Update the baseline deliberately when revising those sources. Rebind any optional original-source evidence pack to the new source register after verifying its contents. Keep Git LFS enabled for `index.sqlite`.

For an authorized release, activate only after validation. The helper rechecks search, inputs, both snapshots and the parent fingerprint before switching the pointer atomically. Keep the parent for pinned readers.

```bash
python3 -B -X utf8 "$tool/business_models.py" --root . activate --selection "$selection" --snapshot "$candidate" --expected-base "$base"
python3 -B -X utf8 "$skill/scripts/kb.py" info
```

For rollback use `rollback --snapshot "$base" --expected-base "$candidate"` with the same maintenance tool and root. Verify the active pointer after a switch. If activation failed, inspect the active pointer, retained snapshots and report before resuming. Never overwrite an existing snapshot. A stale selection needs a new scan. A stale publication lock requires confirmation that no writer remains.
