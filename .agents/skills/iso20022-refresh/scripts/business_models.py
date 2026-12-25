"""Scoped local business model refresh. Read-only scan, fingerprinted selection, staged release."""
from argparse import ArgumentParser
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import posixpath
import re
import sqlite3
import sys
import struct

import check_models
import diagrams
import model_pages as pages
from model_pages import load, save, digest, require
import model_xls
import snapshot

DATA = Path(__file__).resolve().with_name('models')
DOMAINS = ('payments', 'securities', 'fx', 'trade')
RAW = 'raw-input/business_model'


def current(skill):
    pointer = load(skill/'knowledge/active.json')
    require(pointer['format_version'] == 1, 'Invalid pointer')
    return skill/'knowledge/snapshots'/snapshot._identifier(pointer['snapshot_id'])


def scan(root, base, domains=(), files=()):
    register = load(base/snapshot.SOURCES)['sources']
    known = {s['sha256']:s for s in register}
    seen = {o['path'] for s in register for o in s['occurrences']}
    candidates, deferred = [], []
    raw = root/RAW
    require(raw.is_dir() and not raw.is_symlink() and raw.resolve() == raw, 'Invalid local raw input')
    for f in sorted(raw.rglob('*')):
        require(not f.is_symlink(), 'Redirected input')
        if not f.is_file() or f.suffix.lower() != '.xls':
            continue
        rel = f.relative_to(root).as_posix()
        domain = f.parent.name.removeprefix('Business_Model_').lower()
        if (domains and domain not in domains) or (files and rel not in files):
            deferred.append(rel)
            continue
        require(f.parent.parent==raw and domain in DOMAINS and f.parent.name.startswith('Business_Model_'),
                f'Cannot route {rel}')
        data = f.read_bytes()
        sha = digest(data)
        prior = known.get(sha)
        if prior:
            state = 'registered' if any(o['path']==rel for o in prior['occurrences']) else 'additional-occurrence'
        else:
            state = 'revision' if rel in seen else 'new'
        candidates.append(dict(path=rel, domain=domain, sha256=sha, size_bytes=len(data), state=state,
                               source_id=prior['source_id'] if prior else None))
    require(candidates and set(files or ()) <= {c['path'] for c in candidates}
            and set(domains or ()) <= {c['domain'] for c in candidates}, 'Selection not found')
    return dict(base=base.name, manifest_sha256=digest((base/'manifest.json').read_bytes()),
                register_sha256=digest((base/snapshot.SOURCES).read_bytes()),
                selected=candidates, deferred=deferred)


def fingerprint(selection):
    return digest(json.dumps(selection, sort_keys=True).encode())


def new_workbooks(selection):
    """Review the same first occurrence per new content identity as prepare()."""
    seen = set()
    for item in selection['selected']:
        if item['state'] in ('new', 'revision') and item['sha256'] not in seen:
            seen.add(item['sha256'])
            yield item


def allocate_source_ids(base, selection):
    """Reserve identities in retained branches without importing their sources."""
    by_id, by_hash = {}, {}
    for folder in sorted(base.parent.iterdir()):
        if not folder.is_dir() or folder.name.startswith('.'):
            continue
        manifest, register = folder/snapshot.MANIFEST, folder/snapshot.SOURCES
        require(manifest.resolve() == manifest and register.resolve() == register,
                f'Redirected snapshot register: {folder.name}')
        metadata = load(manifest)
        raw = register.read_bytes()
        require(metadata['snapshot_id'] == folder.name and
                metadata['corpus_sources_sha256'] == digest(raw),
                f'Invalid snapshot register: {folder.name}')
        for src in json.loads(raw)['sources']:
            sid, sha = src['source_id'], src['sha256']
            require(re.fullmatch(r'src-[0-9]{6}', sid) and re.fullmatch(r'[0-9a-f]{64}', sha),
                    f'Invalid source identity: {sid}')
            require(by_id.setdefault(sid, sha) == sha and by_hash.setdefault(sha, sid) == sid,
                    f'Conflicting source identity: {folder.name}/{sid}')
    number = max((int(sid[4:]) for sid in by_id), default=0)
    for item in new_workbooks(selection):
        if item['sha256'] not in by_hash:
            number += 1
            require(number <= 999999, 'Source ID range exhausted')
            by_hash[item['sha256']] = f'src-{number:06d}'
    return by_hash


def extract_selection(root, base, selection):
    key = fingerprint(selection)
    folder = root/'work/business-models'/key
    require(folder.resolve()==folder, 'Redirected workspace')
    output = {}
    for item in new_workbooks(selection):
        data = (root/item['path']).read_bytes()
        require(digest(data)==item['sha256'], 'Input changed during extraction')
        evidence = model_xls.extract(data,folder/'assets')
        save(folder/(item['sha256']+'.json'),evidence)
        output[item['path']] = dict(sheets=len(evidence['sheets']),unplaced=len(evidence['unplaced']))
    save(folder/'selection.json',selection)
    return dict(selection=str(folder/'selection.json'), extracted=output, deferred=selection['deferred'])


def check_selection(root, base, selection_file):
    selection = load(selection_file)
    require(fingerprint(selection) == selection_file.parent.name, 'Selection fingerprint mismatch')
    found = scan(root,base,files=[i['path'] for i in selection['selected']])
    for key in ('base','manifest_sha256','register_sha256','selected'):
        require(found[key]==selection[key], f'Stale {key}. Scan and extract again.')
    return found


def prepare(root, base, selection, delta, job, data=DATA):
    register = load(base/snapshot.SOURCES)
    sources = register['sources']
    by_hash = {s['sha256']:s for s in sources}
    identities = allocate_source_ids(base, selection)
    variants = pages.concept_index(base)
    reviewed = load(data/'review.json')
    reconciliation = load(data/'reconciliation.json')
    added = {}
    require(not any(job in s.get('job_ids',[]) for s in sources), 'This release job ID was already used')
    for item in selection['selected']:
        sha = item['sha256']
        if item['state']=='registered':
            continue
        if sha in by_hash:
            src = by_hash[sha]
            require(src.get('collection')=='business_model' and src['domain']==item['domain'],
                    'Cross-domain occurrence requires manual routing')
            src['occurrences'].append(dict(path=item['path'],archive_member=None,sha256=sha,size_bytes=item['size_bytes']))
            if job not in src['job_ids']:
                src['job_ids'].append(job)
            pages.provenance(delta,src)
            continue
        src = pages.source_record(item,identities[sha],job)
        original = (root/item['path']).read_bytes()
        require(digest(original)==sha,'Source drift before generation')
        evidence = model_xls.extract(original)
        graphs = diagrams.load_drawings(item['path'],evidence,data)
        added[src['source_id']] = pages.workbook(delta,src,evidence,graphs,reviewed['pictures'],
                                                variants,reconciliation)
        sources.append(src)
        by_hash[sha] = src
    date = datetime.now(timezone.utc).date().isoformat()
    return pages.catalog(base,delta,register,added,variants,job,date,
                         {k:v for k,v in reviewed.items() if k!='pictures'})


def validate_links(skill, base, delta):
    # Reuse the installed Markdown syntax parser, including code-fence handling.
    sys.path.insert(0,str(skill/'scripts'))
    import kb
    checked = 0
    for page in delta.rglob('*.md'):
        rel = page.relative_to(delta).as_posix()
        body = kb.metadata(page.read_text(encoding='utf-8'))[1]
        for label,target in kb.markdown_links(body):
            dest = target.split('#')[0]
            if not dest:
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(rel),dest))
            require(not path.startswith(('/', '../')) and '\\' not in path and
                    ((delta/path).is_file() or (base/path).is_file()),f'Broken link {rel} → {target}')
            checked += 1
    return checked


def build(root,skill,base,selection_file,sid):
    selection = check_selection(root,base,selection_file)
    snapshot._identifier(sid)
    if all(i['state']=='registered' for i in selection['selected']):
        return {'state':'unchanged','snapshot_id':base.name}
    folder = selection_file.parent
    require(folder.resolve().parent==root/'work/business-models', 'Invalid workspace')
    target = base.parent/sid
    with TemporaryDirectory(dir=folder) as temp:
        delta = Path(temp)
        counts = prepare(root,base,selection,delta,'model-'+sid)
        checked = validate_links(skill,base,delta)
        check_selection(root,base,selection_file)
        result = snapshot.stage(base,delta,target,sid)
    report = dict(state='staged',snapshot_id=sid,base=base.name,selected=selection['selected'],
                  deferred=selection['deferred'],manifest_sha256=digest((target/'manifest.json').read_bytes()),
                  business_models=counts,links_checked=checked,indexed_documents=result['indexed_documents'])
    save(folder/(sid+'.json'),report)
    return report


def command():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--root',required=True,type=Path,help='Repository root')
    sub = parser.add_subparsers(dest='operation',required=True)
    for name in ('scan','extract'):
        cmd = sub.add_parser(name)
        scope = cmd.add_mutually_exclusive_group(required=name=='extract')
        scope.add_argument('--domain',action='append',choices=DOMAINS)
        scope.add_argument('--file',action='append',help='Repository-relative workbook path')
        scope.add_argument('--all',action='store_true')
        if name=='extract':
            cmd.add_argument('--fingerprint',required=True,help='Fingerprint returned by the same scoped scan')
    render = sub.add_parser('diagrams', help='Write hash-named Mermaid sources for review')
    render.add_argument('--selection',required=True,type=Path)
    for name in ('stage','verify','activate','rollback'):
        cmd = sub.add_parser(name)
        cmd.add_argument('--snapshot',required=True)
        if name in ('stage','activate'):
            cmd.add_argument('--selection',type=Path,required=True)
        if name in ('activate','rollback'):
            cmd.add_argument('--expected-base',required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    skill = root/'.agents/skills/iso20022'
    base = current(skill)
    require(base.resolve()==base, 'Redirected snapshot')
    if args.operation in ('scan','extract'):
        found = scan(root,base,args.domain,args.file)
        if args.operation=='scan':
            return dict(found,fingerprint=fingerprint(found))
        require(args.fingerprint==fingerprint(found), 'Scan changed or scope does not match')
        return extract_selection(root,base,found)
    if args.operation=='diagrams':
        path = args.selection.resolve()
        found = check_selection(root,base,path)
        require(path.parent.parent == root/'work/business-models','Invalid workspace')
        output = path.parent/'mermaid'
        render_inputs = {}
        for item in new_workbooks(found):
            f = root/item['path']
            data = f.read_bytes()
            require(digest(data)==item['sha256'],'Changed input')
            book = model_xls.extract(data)
            graphs = diagrams.save_diagrams(f,book,DATA,output)
            for name, sheet in book['sheets'].items():
                if name == 'Introduction':
                    continue
                for pic in sheet['pictures']:
                    k = diagrams.key(name,pic)
                    graph = graphs[k]
                    render_inputs[f.stem+'/'+k] = dict(image_sha256=pic['sha256'],
                        transcription_sha256=digest(json.dumps(graph,sort_keys=True).encode()),
                        mermaid_sha256=digest(diagrams.mermaid(graph).encode()))
        save(path.parent/'diagram-inputs.json',render_inputs)
        return dict(directory=str(output), pictures=len(render_inputs))
    sid = snapshot._identifier(args.snapshot)
    if args.operation=='verify':
        return snapshot.verify(base.parent/sid)
    if args.operation=='stage':
        return build(root,skill,base,args.selection.resolve(),sid)
    if args.operation=='activate':
        selection = check_selection(root,base,args.selection)
        staged = load(args.selection.parent/(sid+'.json'))
        require(staged['selected']==selection['selected'] and staged['state']=='staged' and
                staged['manifest_sha256']==digest((base.parent/sid/'manifest.json').read_bytes()),
                'Candidate does not match this selection')
        require(load(base.parent/sid/'manifest.json')['previous_snapshot_id']==base.name,
                'Expected a direct successor')
        check_models.check(skill,sid)
        check_selection(root,base,args.selection)
    else:
        require(load(base/'manifest.json')['previous_snapshot_id']==sid, 'Expected direct parent')
    return snapshot.activate(skill,sid,args.expected_base)


if __name__ == '__main__':
    try:
        print(json.dumps(command(),ensure_ascii=False,indent=2))
    except (ValueError, KeyError, IndexError, OSError, sqlite3.Error, struct.error) as error:
        sys.exit(f'Model refresh stopped: {error}')
