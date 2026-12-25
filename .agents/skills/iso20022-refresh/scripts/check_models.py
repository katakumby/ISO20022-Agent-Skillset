"""Exercise the installed, read-only research interface with a pinned snapshot."""
from argparse import ArgumentParser
import json
from pathlib import Path
import subprocess
import sys

from model_pages import PAYMENTS, load, require


def check(skill, sid):
    skill = skill.resolve()
    snapshot = skill/'knowledge/snapshots'/sid
    manifest = load(snapshot/'manifest.json')
    counts = manifest['business_models']
    command = [sys.executable,'-B','-X','utf8',str(skill/'scripts/kb.py'),'--root',str(skill),
               '--snapshot',sid,'--budget','30000']

    def query(*args):
        p = subprocess.run(command+list(args),encoding='utf-8',capture_output=True,check=False)
        require(p.returncode == 0, f'Lookup failed {args} {p.stdout[:350]}')
        result = json.loads(p.stdout)
        require(result.get('snapshot_id') == sid and 'error' not in result, 'Unpinned or failed lookup')
        return result

    require(query('info')['indexed_documents']==manifest['indexed_documents'],'Missing indexed documents')
    sources = [s for s in load(snapshot/'catalog/sources.json')['sources'] if s.get('collection')=='business_model']
    require(len(sources)==counts['workbooks'], 'Workbook count mismatch')
    topics = 0
    for src in sources:
        sid_src = src['source_id']
        path = query('source',sid_src)['provenance_path']
        require(src['sha256'] in query('read',path)['text'],'Provenance missing registered checksum')
        links = query('links',src['set_path']+'/index.md','--limit','100')['links']
        for view in links:
            if not view.get('path','').startswith(src['set_path']+'/'):
                continue
            topics += 1
            r = query('read',view['path'])
            require(sid_src in r['metadata']['source_ids'] and r['metadata']['review_status']=='needs-review'
                    and '## Picture' in r['text'],f'Missing drawing evidence {view}')
        hits = query('search','picture','--source',sid_src,'--domain',src['domain'],
                     '--kind','business-model-view','--status','needs-review')
        require(hits['total']>0, f'Search failure for {sid_src}')
    require(topics==counts['topics'],'Missing topic links')
    require(query('resolve','pacs.008.001.14')['total']==1,'Message resolution')
    for term,kind,total in [('code','external-code-set',163),('settlement','business-flow',197),
                            ('PmtTpInf','schema-type',3),('Constraints','source-section',390)]:
        scope = {'schema-type':['--message','pacs.008.001.14'],
                 'source-section':['--source','src-000163']}.get(kind,[])
        actual = query('search',term,'--kind',kind,'--all-scopes','--limit','1',*scope)['total']
        require(actual>=total,f'Baseline regression in {kind}')
    hits = query('search','PaymentExecution','--kind','business-concept','--all-scopes','--limit','3')
    require(len({r['path'] for r in hits['records'] if r['title']=='PaymentExecution'})==3,
            'PaymentExecution variants collapsed')
    pilot = next((s for s in sources if s['sha256'] == PAYMENTS), None)
    if pilot:
        def payments(q):
            return query('search',q,'--kind','business-model-view','--source',pilot['source_id'])['records']
        require(any('PaymentParties' in r['title'] for r in payments('DebtorRole')),'No role on picture-only page')
        record = next(r for r in payments('payment execution') if r['title']=='Payments / Execution')
        body = query('read',record['path'])['text']
        require(all(name in body for name in ('PaymentInstruction','PaymentInitiation','PaymentExecution',
                'Traces!A189:G189','pacs.008.001.14','A1:Q33','type-0078.md','type-0033.md',
                'section-00522.md','C32 PaymentTypeInformationRule')), 'Execution crosswalk')
        require(query('search','PaymentExecution','--kind','business-model-crosswalk','--all-scopes')['total']==1,
                'Component index missing')
        traces = query('search','CreditTransferTransaction73 PaymentTypeInformation',
                       '--source','src-000164','--kind','extracted-table')
        require(any('| 189 | CreditTransferTransaction73 | PaymentTypeInformation |' in r['snippet']
                    for r in traces['records']),'Missing trace')
    return dict(snapshot_id=sid, verified_workbooks=len(sources),verified_views=topics,
                domains=sorted({s['domain'] for s in sources}), retained_lookup_checks='passed')


if __name__ == '__main__':
    args = ArgumentParser(description=__doc__)
    args.add_argument('--skill',required=True,type=Path)
    args.add_argument('--snapshot',required=True)
    parsed = args.parse_args()
    print(json.dumps(check(parsed.skill,parsed.snapshot),indent=2))
