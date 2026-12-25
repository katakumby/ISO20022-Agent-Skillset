"""Offline regression tests. Run python -B -X utf8 test_models.py from any directory."""
from collections import Counter
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

import business_models as workflow
import diagrams
import model_pages as pages
import model_xls
import snapshot

HERE = Path(__file__).resolve().parent
MODELS = HERE / 'models'


def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()


class Workbooks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = next(p for p in HERE.parents if (p / 'raw-input/business_model').is_dir())
        cls.reconciled = pages.load(MODELS / 'reconciliation.json')
        cls.review = pages.load(MODELS / 'review.json')['pictures']
        cls.paths = {}
        cls.books = {}
        cls.graphs = {}
        for file in sorted((cls.repo / 'raw-input/business_model').glob('*/*.xls')):
            if file.name not in cls.reconciled['workbooks']:
                continue  # Unselected new files are outside this baseline.
            cls.paths[file.stem] = file
            book = cls.books[file.stem] = model_xls.extract(file.read_bytes())
            cls.graphs[file.stem] = diagrams.load_drawings(file, book, MODELS)

    def test_inventory_and_picture_checks(self):
        self.assertEqual(len(self.books), 9)
        totals = Counter()
        for name, book in self.books.items():
            path = self.paths[name]
            check = self.reconciled['workbooks'][path.name]
            self.assertEqual(fingerprint(path), check['sha256'])
            self.assertEqual(book['sha256'], check['sha256'])
            self.assertEqual(book['size_bytes'], path.stat().st_size)
            self.assertEqual(len(book['sheets']), check['visible_sheets'])
            for sheet, data in book['sheets'].items():
                totals['sheets'] += 1
                totals['cells'] += len(data['cells'])
                totals['picture_only'] += not data['cells']
                for i, pic in enumerate(data['pictures'], 1):
                    totals['placed'] += 1
                    self.assertEqual(i, pic['order'])
                    if sheet == 'Introduction':
                        totals['example'] += pic['sha256'] == pages.EXAMPLE
                        continue
                    totals['topic_pictures'] += 1
                    key = diagrams.key(sheet, pic)
                    graph = self.graphs[name][key]
                    review = self.review[name + '/' + key]
                    self.assertEqual(pic['sha256'], review['image_sha256'])
                    self.assertEqual(len(graph['nodes']), review['nodes'])
                    self.assertEqual(len(graph['inheritance']) + len(graph['associations']), review['edges'])
                    self.assertEqual(sha256(diagrams.mermaid(graph).encode()).hexdigest(),
                                     review['mermaid_sha256'])
                    self.assertEqual(sha256(json.dumps(graph, sort_keys=True).encode()).hexdigest(),
                                     review['transcription_sha256'])
        self.assertEqual(totals, dict(sheets=69, cells=226, picture_only=23, placed=134,
                                      topic_pictures=62, example=9))

    def test_anchors_and_unplaced_asset(self):
        def positions(workbook, sheet):
            pics = self.books[workbook]['sheets'][sheet]['pictures']
            return [(p['shape_id'], p['anchor']) for p in pics]

        self.assertEqual(positions('Payments', 'Execution'), [(29722, 'A1:Q33')])
        self.assertEqual(positions('Payments', 'PaymentParties'), [(28698, 'A1:V40')])
        self.assertEqual(positions('Collateral', 'RiskEvaluation'), [(25620, 'A1:R23'), (25621, 'A1:S23')])
        self.assertEqual(positions('SettlementAndReconciliation', 'Financing'),
                         [(51243, 'A1:K15'), (51244, 'A18:AB120')])
        self.assertEqual(sum(len(b['unplaced']) for b in self.books.values()), 1)
        orphan, = self.books['Collateral']['unplaced']
        self.assertEqual(orphan['store_index'], 1)
        self.assertEqual(orphan['sha256'], 'dd79d45d6c5768453c1e456604f6ec2e60fc40c0d9600e883d200a6ea45477cb')
        with TemporaryDirectory() as tmp:
            assets = Path(tmp)
            data = self.paths['Collateral'].read_bytes()
            for _ in range(2):
                self.assertEqual(model_xls.extract(data, assets), self.books['Collateral'])
            self.assertEqual(len(list(assets.glob('*.png'))), 12)
            for asset in assets.glob('*.png'):
                self.assertEqual(asset.stem, fingerprint(asset))
            (assets / (orphan['sha256'] + '.png')).write_bytes(b'drift')
            with self.assertRaises(ValueError):
                model_xls.extract(data, assets)

    def test_pilot_relationships(self):
        execution = self.graphs['Payments']['Execution--1']
        self.assertEqual(set(execution['inheritance']), {
            ('PaymentInitiation', 'PaymentExecution'), ('PaymentInstruction', 'PaymentExecution')})
        self.assertIn((['Payment', '*', 'Payment'], ['PaymentExecution', '1..*', 'PaymentExecution']),
                      execution['associations'])
        self.assertEqual(execution['associations'][4],
                         (['PaymentInstruction', '?', 'SettlementInstruction'],
                          ['CashSettlement', '1', 'RelatedPaymentInstruction']))
        self.assertEqual(self.graphs['Payments']['Flow--1']['associations'][6],
                         (['PaymentInstruction', '1', 'RelatedPaymentInstruction'],
                          ['CashSettlement', '1', 'SettlementInstruction']))
        self.assertFalse(self.books['Payments']['sheets']['PaymentParties']['cells'])
        roles = self.graphs['Payments']['PaymentParties--1']['inheritance']
        self.assertIn(('DebtorRole', 'PaymentPartyRole'), roles)
        self.assertIn(('UltimateDebtorRole', 'PaymentObligationPartyRole'), roles)

    def test_missing_stale_duplicate_or_invalid_transcription(self):
        book = self.books['Payments']
        text = (MODELS / 'Payments.txt').read_text(encoding='utf-8')
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'Payments.txt'
            with self.assertRaises((ValueError, FileNotFoundError)):
                diagrams.load_drawings('Payments.xls', book, path.parent)
            for case, changed in {
                'hash': text.replace(book['sha256'], '0' * 64),
                'duplicate section': text + '\n[Execution--1]\n',
                'missing section': text.replace('[Execution--1]', '[Wrong--1]'),
                'duplicate node': text.replace('[Execution--1]', '[Execution--1]\n+ Payment'),
                'unknown endpoint': text + '\nUnknownNode < PaymentExecution\n',
                'invalid multiplicity': text.replace('Payment * Payment --', 'Payment many Payment --')
            }.items():
                with self.subTest(case=case):
                    path.write_text(changed, encoding='utf-8')
                    with self.assertRaises(ValueError):
                        diagrams.load_drawings('Payments.xls', book, path.parent)

    def test_observations_are_bound_to_source_bytes(self):
        for name, sheet, claim in [('Payments', 'Execution', 'Traces!A189:G189'),
                                   ('Collateral', 'RiskEvaluation', 'covers the first at A1')]:
            book = self.books[name]
            item = dict(book, path=self.paths[name].name, domain='payments' if name=='Payments' else 'securities')
            src = pages.source_record(item, 'src-000999', 'test')
            with self.subTest(sheet=sheet), TemporaryDirectory() as tmp:
                for sha, expected in [(book['sha256'], True), ('0' * 64, False)]:
                    pages.view(Path(tmp), dict(src,sha256=sha), 'view.md', sheet, book['sheets'][sheet],
                               self.graphs[name], self.review, {})
                    self.assertEqual(claim in (Path(tmp)/'view.md').read_text(encoding='utf-8'), expected)

    def test_pages_bind_current_evidence(self):
        book = self.books['Payments']
        item = dict(book, path=self.paths['Payments'].relative_to(self.repo).as_posix(), domain='payments')
        src = pages.source_record(item, 'src-000999', 'test')
        self.assertIsNone(src['source_edition'])
        self.assertEqual(src['message_ids'], [])
        kb = self.repo / '.agents/skills/iso20022/knowledge'
        variants = pages.concept_index(kb / 'snapshots' / pages.load(kb / 'active.json')['snapshot_id'])
        self.assertEqual(len(variants['PaymentExecution']), 3)
        with TemporaryDirectory() as tmp:
            delta = Path(tmp)
            args = (delta, src, book, self.graphs['Payments'])
            counts = pages.workbook(*args, self.review, variants, self.reconciled)
            self.assertEqual(counts['topics'], 7)
            folder = delta / src['set_path']
            execution, = folder.glob('*-execution.md')
            text = execution.read_text(encoding='utf-8')
            for identity in variants['PaymentExecution']:
                self.assertIn(identity + '.md', text)
            self.assertIn('Traces!A189:G189', text)
            for loc in ('type-0078.md','type-0033.md','section-00522.md','C32 PaymentTypeInformationRule'):
                self.assertIn(loc,text)
            self.assertTrue((delta / 'evidence/sources/src-000999.md').is_file())
            key = 'Payments/Execution--1'
            for field in ('image_sha256', 'transcription_sha256', 'mermaid_sha256', 'observation'):
                invalid = {**self.review, key: {**self.review[key], field: ''}}
                with self.subTest(field=field), self.assertRaises(ValueError):
                    pages.workbook(*args, invalid, variants, self.reconciled)
            with self.assertRaises(ValueError):
                pages.workbook(*args, self.review, variants, {'workbooks': {}})


class Selection(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.base = self.root / 'base'
        self.src = self.root / workflow.RAW / 'Business_Model_Payments' / 'Old.xls'
        pages.save(self.src, 'old')
        self.original = self.src.relative_to(self.root).as_posix()
        self.item = dict(source_id='src-000500', sha256=fingerprint(self.src),
                         occurrences=[{'path':self.original}])
        pages.save(self.base / snapshot.SOURCES, {'sources':[self.item]})
        pages.save(self.base / snapshot.MANIFEST, {'snapshot_id':'base'})
        pages.save(self.root / workflow.RAW / 'Business_Model_Trade' / 'Other.xls','other')

    def test_scoped_noop_and_changed_bytes(self):
        sel = workflow.scan(self.root,self.base,domains=['payments'])
        self.assertEqual(len(sel['deferred']),1)
        self.assertEqual(sel['selected'][0]['state'],'registered')
        file = Path(workflow.extract_selection(self.root,self.base,sel)['selection'])
        self.assertEqual(workflow.build(self.root,None,self.base,file,'new')['state'],'unchanged')
        pages.save(self.src,'replacement')
        with self.assertRaises(ValueError):
            workflow.check_selection(self.root,self.base,file)
        revised = workflow.scan(self.root,self.base,files=[self.original])
        self.assertEqual(revised['selected'][0]['state'],'revision')
        self.assertNotEqual(workflow.fingerprint(sel),workflow.fingerprint(revised))

    def test_new_path_and_stale_selection(self):
        pages.save(self.src.with_name('Another.xls'),'old')
        sel = workflow.scan(self.root,self.base,domains=['payments'])
        self.assertEqual(sel['selected'][0]['state'],'additional-occurrence')
        self.assertEqual(sel['selected'][0]['source_id'],self.item['source_id'])
        file = Path(workflow.extract_selection(self.root,self.base,sel)['selection'])
        pages.save(self.base / snapshot.MANIFEST, {'snapshot_id':'changed'})
        with self.assertRaises(ValueError):
            workflow.check_selection(self.root,self.base,file)
        pages.save(file, {**sel,'deferred':[]})
        with self.assertRaises(ValueError):
            workflow.check_selection(self.root,self.base,file)


class RetainedSources(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve() / 'snapshots/base'
        self.retained = self.base.with_name('retained')
        self.original = dict(source_id='src-000001', sha256='a' * 64)
        self.revision = dict(source_id='src-000003', sha256='b' * 64)
        self.register(self.base, [self.original])
        self.register(self.retained, [self.original, self.revision])

    def register(self, folder, sources):
        pages.save(folder / snapshot.SOURCES, dict(sources=sources))
        pages.save(folder / snapshot.MANIFEST, dict(snapshot_id=folder.name,
                   corpus_sources_sha256=fingerprint(folder / snapshot.SOURCES)))

    def test_branch_reuses_ids_and_reserves_inactive_sources(self):
        selection = dict(selected=[dict(state='new', sha256='c' * 64),
                                   dict(state='revision', sha256='b' * 64)])
        ids = workflow.allocate_source_ids(self.base, selection)
        self.assertEqual(ids['c' * 64], 'src-000004')
        self.assertEqual(ids['b' * 64], 'src-000003')
        self.assertEqual(pages.load(self.base / snapshot.SOURCES)['sources'], [self.original])

    def test_reject_ambiguous_or_drifted_register(self):
        for conflict in (dict(self.original, sha256='b' * 64),
                         dict(self.original, source_id='src-000002')):
            self.register(self.retained, [conflict])
            with self.assertRaisesRegex(ValueError, 'Conflicting source identity'):
                workflow.allocate_source_ids(self.base, dict(selected=[]))
        pages.save(self.retained / snapshot.SOURCES, dict(sources=[]))
        with self.assertRaisesRegex(ValueError, 'Invalid snapshot register'):
            workflow.allocate_source_ids(self.base, dict(selected=[]))

    def test_diagram_inputs_skip_known_and_duplicate_occurrences(self):
        first = dict(state='revision', sha256='b' * 64, path='Revised.xls')
        selection = dict(selected=[
            dict(state='registered', sha256='a' * 64, path='Original.xls'),
            dict(state='additional-occurrence', sha256='a' * 64, path='Alias.xls'),
            first, dict(first, state='new', path='SecondCopy.xls')])
        self.assertEqual(list(workflow.new_workbooks(selection)), [first])


class Publication(unittest.TestCase):
    """Build a tiny valid v1 base, independent of Git LFS and the installed index."""

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.skill = Path(temp.name) / 'research'
        self.active = self.skill / 'knowledge/active.json'
        self.base = self.active.parent / 'snapshots/base'
        self.dest = self.base.with_name('candidate')
        self.delta = Path(temp.name) / 'delta'
        pages.save(self.active, dict(format_version=1, snapshot_id='base'))
        pages.save(self.base / snapshot.SOURCES, {'sources': []})
        pages.save(self.base / snapshot.COVERAGE, {'messages': 1})
        original = 'OriginalPayment'
        pages.save(self.base / 'message.md', original)
        entries = [dict(path=p, sha256=fingerprint(self.base / p), size=(self.base / p).stat().st_size)
                   for p in (snapshot.SOURCES, snapshot.COVERAGE, 'message.md')]
        index = self.base / snapshot.INDEX
        with closing(sqlite3.connect(index)) as db:
            db.executescript(snapshot.SCHEMA)
            db.executemany('INSERT INTO info VALUES (?,?)', [('format_version','1'), ('snapshot_id','base')])
            db.executemany('INSERT INTO files VALUES (:path,:sha256,:size)', entries)
            db.execute("INSERT INTO documents VALUES (1,'message.md','Payment','message-index',"
                       "'payments','pacs.008.001.14','pacs.008','{}')")
            db.execute("INSERT INTO tags VALUES (1,'message','pacs.008.001.14')")
            db.execute("INSERT INTO search(rowid,title,body) VALUES (1,'Payment',?)", (original,))
            db.commit()
        entries.append(dict(path=snapshot.INDEX, sha256=fingerprint(index), size=index.stat().st_size))
        pages.save(self.base / snapshot.INVENTORY, entries)
        pages.save(self.base / snapshot.MANIFEST, dict(
            format_version=1, snapshot_id='base', package_profile='research-core', inventory=snapshot.INVENTORY,
            inventory_sha256=fingerprint(self.base / snapshot.INVENTORY), indexed_documents=1,
            corpus_sources_sha256=fingerprint(self.base / snapshot.SOURCES), text_file_count=3, file_count=4))
        pages.save(self.delta / snapshot.COVERAGE, {'messages': 1, 'business_models': {'topics': 1}})
        src = dict(source_id='src-000999', domain='payments')
        pages.save(self.delta / snapshot.SOURCES, {'sources': [src]})
        pages.page(self.delta, 'model.md', 'Execution', 'business-model-view', 'PaymentExecution', src)

    def stage(self):
        return snapshot.stage(self.base, self.delta, self.dest, 'candidate')

    def test_stage_search_activate_rollback(self):
        before = snapshot.verify(self.base)
        candidate = self.stage()
        self.assertEqual(pages.load(self.active)['snapshot_id'], 'base')
        self.assertEqual(candidate['indexed_documents'], 2)
        self.assertEqual(candidate['corpus_sources_sha256'], fingerprint(self.dest / snapshot.SOURCES))
        with closing(sqlite3.connect((self.dest / snapshot.INDEX).as_uri() + '?mode=ro', uri=True)) as db:
            query = ('SELECT path FROM search JOIN documents ON search.rowid=documents.id '
                     'JOIN tags ON tags.doc_id=documents.id WHERE search MATCH ? AND tags.value=?')
            self.assertEqual(db.execute(query, ('OriginalPayment', 'pacs.008.001.14')).fetchall(), [('message.md',)])
            for tag in ('payments', 'business-model-view', 'src-000999', 'needs-review', 'business_model'):
                self.assertEqual(db.execute(query, ('PaymentExecution', tag)).fetchall(), [('model.md',)])
        self.assertEqual(snapshot.activate(self.skill, 'candidate', 'base'), candidate)
        self.assertEqual(pages.load(self.active)['snapshot_id'], 'candidate')
        self.assertEqual(snapshot.activate(self.skill, 'base', 'candidate'), before)
        self.assertEqual(pages.load(self.active)['snapshot_id'], 'base')
        self.assertEqual(snapshot.verify(self.dest), candidate)

    def test_stale_pointer_and_drift(self):
        self.stage()
        with self.assertRaises(ValueError):
            snapshot.activate(self.skill, 'base', 'candidate')
        for path in (self.base / snapshot.MANIFEST, self.base / 'message.md',
                     self.dest / 'model.md', self.dest / snapshot.INVENTORY, self.dest / snapshot.INDEX):
            with self.subTest(path=path):
                data = path.read_bytes()
                path.write_bytes(data + b' ')
                with self.assertRaises(ValueError):
                    snapshot.activate(self.skill, 'candidate', 'base')
                self.assertEqual(pages.load(self.active)['snapshot_id'], 'base')
                self.assertFalse((self.active.parent / '.publication.lock').exists())
                path.write_bytes(data)

    def test_reject_collision_traversal_and_invalid_delta(self):
        for sid in ('base', '../bad', 'AUX', 'x' * 101):
            with self.subTest(sid=sid), self.assertRaises(ValueError):
                snapshot.stage(self.base, self.delta, self.dest, sid)
        pages.save(self.delta / 'bad.md', 'No front matter')
        with self.assertRaises(ValueError):
            self.stage()
        self.assertFalse(self.dest.exists())
        (self.delta / 'bad.md').unlink()
        self.stage()
        with self.assertRaises(ValueError):
            self.stage()


if __name__ == '__main__':
    unittest.main()
