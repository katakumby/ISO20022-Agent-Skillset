"""Generate source-scoped reference pages. Never edit existing business-concept identities."""
from collections import defaultdict, Counter
from pathlib import Path
import json
import posixpath
import re

from diagrams import graph_markdown, key, mermaid
from model_xls import digest, require

MODELS = 'shared/reference/business-models'
INHERITANCE = 'shared/reference/models/business-component-inheritance/fig-0001.md'
EXAMPLE = 'e4188e920a131656ea4c3f2fccb1fee9dc8a98b28988408646e31802bde426c7'
PAYMENTS = 'f75ec6bcfd4b28d0664345c5e1bf81350ed050a3c3adf9159c8b53e7837b20b9'
COLLATERAL = 'e04d022a31bffb1706502d19f81eeb976a1e22b3f89e1ab933717b91a9b5af79'
LIMIT = 'Static model view. Edition unknown. Check individual picture qualifications before using a relationship.'


def load(path):
    return json.loads(path.read_bytes())


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    path.write_bytes(value.encode())


def link(page, target, label):
    return f'[{label}]({posixpath.relpath(target, posixpath.dirname(page))})'


def spaced(name):
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', name)


def page(delta, path, title, kind, body, src=None, **extra):
    meta = dict(template=False, document_kind=kind, title=title, review_status='needs-review',
                domain=src['domain'] if src else 'shared', collection='business_model',
                source_ids=[src['source_id']] if src else [], source_editions=[],
                limitations=[LIMIT] if src else ['Navigation only. Follow source-specific evidence.'])
    meta.update(extra)
    head = ''.join(f'{k}: {json.dumps(v, ensure_ascii=False)}\n' for k,v in meta.items())
    save(delta / path, f'---\n{head}---\n\n# {title}\n\n{body.strip()}\n')


def concept_index(base):
    text = (base/'shared/reference/business-components/index.md').read_text(encoding='utf-8-sig')
    variants = defaultdict(list)
    for name, identity in re.findall(r'^\| \[([^\]]+)\]\(<(bc-[0-9a-f]+)\.md>\)', text, re.M):
        variants[name].append(identity)
    require(sum(map(len,variants.values())) == load(base/'catalog/coverage-summary.json')['business_concepts'],
            'Incomplete component index')
    return variants


def candidates(page_path, name, variants):
    return ', '.join(link(page_path, f'shared/reference/business-components/{v}.md', v)
                     for v in variants.get(name, [])) or 'No exact label in the component index'


def source_record(item, sid, job):
    path = item['path']
    dest = f"{MODELS}/{item['domain']}/{sid}"
    occ = dict(path=path, archive_member=None, sha256=item['sha256'], size_bytes=item['size_bytes'])
    return dict(source_id=sid, sha256=item['sha256'], size_bytes=item['size_bytes'], format='xls',
                occurrences=[occ], publication=None, source_edition=None, message_ids=[],
                edition_basis='No publication edition established from the supplied model.',
                review_status='needs-review', disposition='extracted-needs-review', limitations=[LIMIT],
                collection='business_model', domain=item['domain'], set_path=dest,
                set_title=spaced(Path(path).stem), canonical_output_paths=[dest+'/index.md'], job_ids=[job])


def provenance(delta, src):
    sid = src['source_id']
    path = f'evidence/sources/{sid}.md'
    body = link(path, src['set_path']+'/index.md', 'Workbook views')
    body += '\n\nRegistered source and occurrences\n\n```json\n'+json.dumps(src,ensure_ascii=False,indent=2)+'\n```'
    page(delta, path, sid+' provenance', 'packaged-source-provenance', body, src)


def notes(sheet):
    if not sheet['cells']:
        return 'No cell text on this sheet. Use the picture evidence.'
    return '\n'.join(f'- `{cell}` — {value}' for cell,value in sheet['cells'].items())


def bridge(page_path):
    root = 'domains/payments/reference/'
    publication = root+'message-sets/payments-clearing-and-settlement/2025-2026/'
    def ref(target, label):
        return link(page_path, target, label)
    return '\n'.join([
        '## Worked trace to pacs.008.001.14', '',
        'This comparison uses separate, needs-review evidence. The undated drawing alone cannot '
        'establish that a specific publication uses the same component definition.', '',
        '1. Compare the parent rows for '+
        ref('shared/reference/business-components/bc-81af1f576d0a62b0b06d.md','PaymentInitiation')+' and '+
        ref('shared/reference/business-components/bc-9f8c7b115d0de238dc20.md','PaymentInstruction')+
        '. Both give PaymentExecution as parent, consistent with the specialization arrows.',
        '2. For the 2025–2026 Payments Clearing and Settlement workbook, '+
        ref('shared/reference/business-components/bc-628fc27edc74d7c3213b.md',
            'src-000164, FullBusinessModel!A3109:F3121')+
        ' includes ProcessingInstructions. Compare the other same-name candidates separately.',
        '3. '+ref(publication+'workbooks/src-000164/sheets/03-traces/tbl-0030.md',
                  'src-000164, Traces!A189:G189')+
        ' maps CreditTransferTransaction73.PaymentTypeInformation to PaymentExecution.ProcessingInstructions.',
        '4. Check the transaction context in '+
        ref(publication+'documents/src-000163/sections/section-00534.md','src-000163, file pp. 729–730')+
        ' and the tag in '+ref(publication+'documents/src-000163/sections/section-00536.md',
                             '§6.4.2.2, file p. 740')+'. '+
        ref(root+'messages/pacs.008.001.14/types/type-0078.md','src-000169, XSD line 546')+
        ' assigns CreditTransferTransaction73 to `CdtTrfTxInf`. '+
        ref(root+'messages/pacs.008.001.14/types/type-0033.md','src-000169, XSD line 223')+
        ' allows zero or one `PmtTpInf` per transaction.',
        '5. Apply '+ref(publication+'documents/src-000163/sections/section-00522.md',
                        'src-000163, §6.3 C32 PaymentTypeInformationRule, file p. 714')+
        '. When `GrpHdr/PmtTpInf` is present, `CdtTrfTxInf/PmtTpInf` must be absent '
        'from every transaction. The diagram does not establish this message constraint.', ''])


def view(delta, src, path, name, sheet, graphs, reviews, variants):
    workbook = Path(src['occurrences'][0]['path']).name
    pics = sheet['pictures']
    involved = sorted({n for p in pics for n in graphs[key(name,p)]['nodes']})
    title = f'{Path(workbook).stem} / {name}'
    body = [f"**{src['source_id']}** · `{workbook}` · worksheet `{name}` · edition unknown · needs-review",
            '', '[Workbook and notation](index.md) · [Component lookup](../../components.md)', '',
            '## Worksheet notes', '', notes(sheet), '']
    checks = []
    for pic in pics:
        section = key(name,pic)
        graph = graphs[section]
        diagram = digest(mermaid(graph).encode())
        review = reviews.get(Path(workbook).stem+'/'+section, {})
        require(review.get('image_sha256') == pic['sha256'] and review.get('mermaid_sha256') == diagram
                and review.get('observation') and re.fullmatch('[a-f0-9]{64}',review.get('svg_sha256',''))
                and review.get('nodes') == len(graph['nodes'])
                and review.get('edges') == len(graph['associations']) + len(graph['inheritance'])
                and review.get('transcription_sha256') == digest(json.dumps(graph,sort_keys=True).encode()),
                f'Review required for {workbook} {section}')
        checks.append(review)
        body += [f"## Picture {pic['order']} — shape {pic['shape_id']} at {pic['anchor']}", '',
                 f"Worksheet drawing order {pic['order']}. PNG SHA-256 `{pic['sha256']}`.", '',
                 'Components shown in the picture include '+', '.join(graph['nodes'])+'.', '']
        if src['sha256'] == COLLATERAL and name == 'RiskEvaluation' and len(pics)==2:
            body += ['The second drawing covers the first at A1 in the Calc rendering. '
                     'Preserve the two sets of labels separately.', '']
        body += [graph_markdown(graph), '### Render comparison', '', review['observation'], '']
    if src['sha256'] == PAYMENTS and name == 'Execution':
        body += [bridge(path)]
    body += ['## Definition candidates', '',
             'These links match exact labels. A name match alone cannot establish identity or message usage.',
             '', '| Diagram label | Search terms | Component records |','|---|---|---|']
    body += [f'| {n} | {spaced(n)} | {candidates(path,n,variants)} |' for n in involved]
    page(delta,path,title,'business-model-view','\n'.join(body),src, worksheet=name,
         view_id=src['source_id']+'/'+Path(path).stem, component_names=involved,
         source_locations=[dict(worksheet=name, cells=list(sheet['cells']), pictures=pics)],
         diagram_kind='classDiagram', origin='source-reconstruction', render_status='passed',
         picture_checks=checks, search_terms=spaced(title), source_sha256=src['sha256'])


def workbook(delta, src, evidence, graphs, reviews, variants, reconciliation):
    sid, folder = src['source_id'], src['set_path']
    path = folder+'/index.md'
    book = Path(src['occurrences'][0]['path']).name
    intro = evidence['sheets']['Introduction']
    body = [f"**{sid}** · `{book}` · edition unknown · needs-review", '',
            link(path, f'evidence/sources/{sid}.md','Source register')+' · [All models](../../index.md)',
            '', '## Topic sheets', '']
    for i, (name,sheet) in enumerate(evidence['sheets'].items(),1):
        if name == 'Introduction':
            continue
        slug = re.sub(r'[^a-z0-9]+','-',spaced(name).lower()).strip('-')
        target = f'{folder}/{i:02}-{slug}.md'
        view(delta,src,target,name,sheet,graphs,reviews,variants)
        body.append(f"- {link(path,target,name)} · {len(sheet['pictures'])} picture(s) · {len(sheet['cells'])} text cell(s)")
    body += ['', '## Introduction', '', notes(intro), '', '## Introduction drawings', '',
             'The following list retains all placements, including repeated or compressed artwork. '
             'Refer to the cell notes above for the intended reading of the examples.', '']
    for p in intro['pictures']:
        ident = p['sha256']
        if ident == EXAMPLE:
            desc = link(path,INHERITANCE,'Contract inheritance reconstruction')+' (identical original PNG)'
        elif ident == 'adc299cfce485f20e7cec201f36ec8fed48c1e7bf9487c695f0ecf21a1b1ca1b':
            desc = 'Location (PlaceOfBirth, 1) and Person (NativePerson, *).'
        elif ident == '5ae5376bccbab2308274aca186a92ffe1914acc21a6544cf8a8cfb033f4641f4':
            desc = 'Compressed association example. Person points to Location, with PlaceOfBirth beside Location.'
        elif ident == '972702f184ad68fec34354b328dab6fd9ab9469f25914b532f345b95c6b6ba22':
            desc = ('Compressed inheritance example. Contract shows Description, ValidFrom, ValidUntil, '
                    'DateSigned, Version and Identification. AccountContract specializes Contract and adds '
                    'ClosingDate and LiveDate. CashAccountContract specializes AccountContract. Description, Version and Identification use Max35Text. ValidFrom, ValidUntil and DateSigned use ISODate. ClosingDate and LiveDate use ISODateTime.')
        else:
            raise ValueError(f'Unreviewed introductory drawing {ident}')
        body.append(f"- Shape {p['shape_id']} at {p['anchor']} — {desc}")
    if evidence['unplaced']:
        body += ['', '## Unplaced artwork', '',
                 'No worksheet placement was established. Withhold semantic conclusions.']
        body.extend(f"- Store entry {p['store_index']} · PNG SHA-256 `{p['sha256']}`" for p in evidence['unplaced'])
    counts = dict(sheets=len(evidence['sheets']), topics=len(evidence['sheets'])-1,
                  text_cells=sum(len(s['cells']) for s in evidence['sheets'].values()),
                  picture_occurrences=sum(len(s['pictures']) for s in evidence['sheets'].values()),
                  topic_pictures=len(graphs), unplaced=len(evidence['unplaced']),
                  picture_only_topics=sum(not s['cells'] for s in evidence['sheets'].values()),
                  associations=sum(len(g['associations']) for g in graphs.values()),
                  specializations=sum(len(g['inheritance']) for g in graphs.values()))
    check = reconciliation['workbooks'].get(book,{})
    require(check.get('sha256') == src['sha256'] and check.get('matching_cells') == counts['text_cells']
            and check.get('placed_pictures') == check.get('matching_RGB') == counts['picture_occurrences']
            and check.get('visible_sheets') == counts['sheets'] and check.get('source_bytes_unchanged'),
            f'Independent worksheet check needed for {book}')
    page(delta,path,book+' business model','business-model-workbook','\n'.join(body),src,
         workbook_counts=counts, source_locations=[dict(worksheet='Introduction',cells=list(intro['cells']),
         pictures=intro['pictures'])], source_sha256=src['sha256'], reader=reconciliation['reader'],
         reconciliation=check, unplaced=evidence['unplaced'])
    provenance(delta,src)
    return counts


def navigation(base, delta, variants, sources):
    """Derive indexes from all retained model pages, including older source versions."""
    master = MODELS+'/index.md'
    reverse = MODELS+'/components.md'
    rows = ['[Component lookup](components.md)', '',
            'These workbooks describe static business model views. Each drawing is scoped to its '
            'workbook. Editions are unknown. Check the relationship tables and recorded uncertainties.', '',
            '| Domain | Workbook | Source | Topics | Topic pictures | Picture-only sheets |',
            '|---|---|---|---|---|---|']
    matches = defaultdict(list)
    totals = Counter()
    for src in sources:
        folder = src['set_path']
        file = folder+'/index.md'
        store = delta if (delta/file).is_file() else base
        def fields(path):
            front = path.read_text(encoding='utf-8').split('---\n',2)[1]
            return {k: json.loads(v) for k,v in (line.split(':',1) for line in front.splitlines())}
        counts = fields(store/file)['workbook_counts']
        totals.update(counts)
        name = Path(src['occurrences'][0]['path']).stem
        rows.append('| {} | {} | {} | {} | {} | {} |'.format(
            src['domain'],link(master,file,name),src['source_id'],counts['topics'],
            counts['topic_pictures'],counts['picture_only_topics']))
        for path in sorted((store/folder).glob('[0-9]*.md')):
            view_data = fields(path)
            label = f"{name} / {view_data['worksheet']} ({src['source_id']})"
            for node in view_data['component_names']:
                matches[node].append(link(reverse,folder+'/'+path.name,label))
    page(delta,master,'Business model workbooks','business-model-index','\n'.join(rows))
    records = ['[Workbook index](index.md)', '',
               'Each row groups identical diagram labels for navigation. Compare the individual definitions '
               'and publications before claiming an equivalence or a message mapping.', '',
               '| Component | Same-name definition candidates | Views |', '|---|---|---|']
    for node in sorted(matches):
        records.append(f"| {node} | {candidates(reverse,node,variants)} | {', '.join(matches[node])} |")
    page(delta,reverse,'Business model component lookup','business-model-crosswalk','\n'.join(records))
    return dict(workbooks=len(sources),distinct_diagram_labels=len(matches),
                names_with_candidates=sum(bool(variants.get(n)) for n in matches),
                names_with_multiple_candidates=sum(len(variants.get(n,[]))>1 for n in matches),**totals)


def catalog(base, delta, register, added, variants, job, date, renderer):
    model_sources = [s for s in register['sources'] if s.get('collection') == 'business_model']
    counts = navigation(base,delta,variants,model_sources)
    register['updated'] = date
    save(delta/'catalog/sources.json',register)
    metadata = load(base/'catalog/source-metadata.json')
    coverage = load(base/'catalog/coverage-summary.json')
    for src in model_sources:
        if src['source_id'] in added:
            metadata[src['source_id']] = {k: src[k] for k in ('source_edition','edition_basis','set_path','limitations')}
            coverage['workbook_extraction'].append(dict(source_id=src['source_id'],format='xls',
                                                        counts=added[src['source_id']]))
    save(delta/'catalog/source-metadata.json',metadata)
    if 'business_models' not in coverage:
        coverage['input_collections'] += 1
        toc = (base/'catalog/README.md').read_bytes()
        new = b'- [Business model views](../shared/reference/business-models/index.md) and [component lookup](../shared/reference/business-models/components.md).'
        newline = b'\r\n' if b'\r\n' in toc else b'\n'
        heading = b'## Find a reference'+newline+newline
        require(heading in toc, 'Cannot locate catalog navigation')
        save(delta/'catalog/README.md',toc.replace(heading,heading+new+newline,1).decode())
    kinds = coverage['reference_kind_counts']
    for k,n in [('business-model-workbook',counts['workbooks']), ('business-model-view',counts['topics']),
                ('business-model-crosswalk',1), ('business-model-index',1)]:
        increment = n - kinds.get(k,0)
        coverage['pages'] += increment
        coverage['review_status_counts']['needs-review'] += increment
        kinds[k] = n
    coverage.update(date=date,business_models=counts,unique_sources=len(register['sources']),
                    source_occurrences=sum(len(s['occurrences']) for s in register['sources']),
                    all_supplied_sources_processed_to_recorded_limits=False)
    coverage['business_model_limits'] = ('Counts include retained versions. Model domains do not add message definitions. '
                                         'Legacy extraction and diagram assessments retain their historical scope. '
                                         'Review overlapping labels and unplaced pictures separately.')
    save(delta/'catalog/coverage-summary.json',coverage)
    ledger = load(base/'evidence/export-map.json')
    ledger.setdefault('business_model_updates',[]).append(dict(
        job=job, date=date, base_snapshot_id=load(base/'manifest.json')['snapshot_id'],
        source_ids=[s['source_id'] for s in model_sources if job in s['job_ids']],
        source_register_sha256=digest((delta/'catalog/sources.json').read_bytes()),
        renderer=renderer, changed_paths={p.relative_to(delta).as_posix():digest(p.read_bytes())
                                         for p in sorted(delta.rglob('*')) if p.is_file()}))
    save(delta/'evidence/export-map.json',ledger)
    return counts
