"""Publish a verified, independent version 1 research-core snapshot."""
from __future__ import annotations

from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile

MANIFEST = 'manifest.json'
INVENTORY = 'files.json'
INDEX = 'index.sqlite'
SOURCES = 'catalog/sources.json'
COVERAGE = 'catalog/coverage-summary.json'
SCHEMA = """
CREATE TABLE info(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE files(path TEXT PRIMARY KEY, sha256 TEXT, size INTEGER);
CREATE TABLE documents(id INTEGER PRIMARY KEY, path TEXT UNIQUE, title TEXT,
                       kind TEXT, domain TEXT, message_id TEXT, family TEXT, metadata TEXT);
CREATE TABLE tags(doc_id INTEGER, key TEXT, value TEXT);
CREATE INDEX tag_lookup ON tags(key,value,doc_id);
CREATE VIRTUAL TABLE search USING fts5(title, body, content='');
"""


def _require(condition, detail):
    if not condition:
        raise ValueError(detail)


def _reserved(value):
    # Reject device names even with an extension, including on POSIX builders.
    stem = value.split('.', 1)[0].rstrip(' ').upper()
    return re.fullmatch(r'CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³]', stem)


def _identifier(value):
    _require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_-]{1,100}', value)
             and not _reserved(value), f'Invalid snapshot ID {value!r}')
    return value


def _digest(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _load(path):
    return json.loads(path.read_bytes())


def _dump(path, obj):
    with path.open('xb') as stream:
        stream.write((json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())
        stream.flush()
        os.fsync(stream.fileno())


def _tree(root):
    """Enumerate regular files, rejecting redirections and nonportable names."""
    _require(root.is_dir() and not root.is_symlink(), f'Unsafe directory {root}')
    pending = [(root, '')]
    paths = set()
    while pending:
        folder, prefix = pending.pop()
        names = set()
        with os.scandir(folder) as listing:
            for entry in listing:
                name = entry.name
                rel = prefix + name
                _require(name.casefold() not in names and not name.endswith((' ', '.'))
                         and not re.search(r'[\\:*?"<>|\x00-\x1f]', name)
                         and not _reserved(name)
                         and not entry.is_symlink(), f'Unsafe or ambiguous path {rel}')
                names.add(name.casefold())
                if entry.is_dir(follow_symlinks=False):
                    pending.append((Path(entry.path), rel + '/'))
                else:
                    _require(entry.is_file(follow_symlinks=False), f'Non-file {rel}')
                    paths.add(rel)
    return paths


def _db_read(root):
    uri = (root / INDEX).resolve().as_uri() + '?mode=ro&immutable=1'
    return closing(sqlite3.connect(uri, uri=True))


def _verified(root):
    paths = _tree(root)
    _require({INVENTORY, MANIFEST, INDEX, SOURCES, COVERAGE} <= paths, 'Incomplete snapshot')
    manifest = _load(root / MANIFEST)
    sid = _identifier(manifest['snapshot_id'])
    _require(manifest['format_version'] == 1 and manifest['inventory'] == INVENTORY
             and manifest.get('package_profile') == 'research-core', 'Unsupported snapshot')
    _require(_digest(root / INVENTORY) == manifest['inventory_sha256'], 'Inventory drift')
    entries = _load(root / INVENTORY)
    files = {item['path']: (item['sha256'], item['size']) for item in entries}
    _require(len(files) == len(entries) == manifest['file_count'] and
             set(files) == paths - {MANIFEST, INVENTORY}, 'Payload inventory mismatch')
    for rel, (sha, size) in files.items():
        path = root / rel
        _require(path.stat().st_size == size and _digest(path) == sha,
                 f'Payload drift at {rel}. Check Git LFS materialization for the index.')
    _require(files[SOURCES][0] == manifest['corpus_sources_sha256'], 'Source register drift')
    if 'business_models' in manifest:
        _require(manifest['business_models'] == _load(root / COVERAGE)['business_models'],
                 'Business model coverage drift')
    files.pop(INDEX)
    with _db_read(root) as db:
        _require(db.execute('PRAGMA quick_check').fetchall() == [('ok',)], 'Damaged SQLite index')
        info = dict(db.execute('SELECT key,value FROM info'))
        _require(info.get('snapshot_id') == sid and info.get('format_version') == '1',
                 'SQLite snapshot ID mismatch')
        registered = {p: (h, n) for p, h, n in db.execute('SELECT path,sha256,size FROM files')}
        _require(registered == files and len(files) == manifest['text_file_count'],
                 'SQLite payload mismatch')
        docs = dict(db.execute('SELECT id,path FROM documents'))
        _require(len(docs) == manifest['indexed_documents'] and set(docs.values()) <= set(files),
                 'SQLite document mismatch')
        _require(set(docs) == {row[0] for row in db.execute('SELECT rowid FROM search')},
                 'FTS document mismatch')
        _require(not db.execute('SELECT 1 FROM tags LEFT JOIN documents ON doc_id=id '
                                'WHERE id IS NULL LIMIT 1').fetchone(), 'Dangling database tag')
    return manifest, files


def verify(root: Path) -> dict:
    """Check all bytes, source identity and database membership. Return the manifest."""
    return _verified(Path(root))[0]


def _metadata(text):
    lines = text.splitlines()
    _require(lines and lines[0] == '---' and '---' in lines[1:], 'Missing page front matter')
    data = {}
    for line in lines[1:lines.index('---', 1)]:
        if not line.strip():
            continue
        key, sep, raw = line.partition(':')
        _require(sep and key and key not in data, 'Invalid page metadata')
        data[key] = json.loads(raw)
    for k in ('title', 'document_kind', 'domain', 'review_status'):
        _require(isinstance(data.get(k), str) and data[k], f'Missing {k}')
    return data


def _index(root, base, files, sid):
    with _db_read(base) as old, closing(sqlite3.connect(root / INDEX)) as db:
        db.execute('PRAGMA cache_size=-64000')
        db.executescript(SCHEMA)
        db.executemany('INSERT INTO info VALUES (?,?)', [('format_version','1'), ('snapshot_id',sid)])
        db.executemany('INSERT INTO files VALUES (?,?,?)',
                       ((p, *values) for p, values in sorted(files.items())))
        db.executemany('INSERT INTO documents VALUES (?,?,?,?,?,?,?,?)', old.execute(
            'SELECT id,path,title,kind,domain,message_id,family,metadata FROM documents ORDER BY id'))
        db.executemany('INSERT INTO tags VALUES (?,?,?)', old.execute('SELECT doc_id,key,value FROM tags'))
        docs = {p: (i,t) for i,p,t in db.execute('SELECT id,path,title FROM documents')}
        for path in sorted(files):
            if path not in docs and not path.endswith('.md'):
                continue
            body = (root / path).read_text(encoding='utf-8-sig')
            if path not in docs:
                data = _metadata(body)
                doc_id = db.execute('INSERT INTO documents VALUES (NULL,?,?,?,?,?,?,?)',
                                    (path, data['title'], data['document_kind'], data['domain'],
                                     '', '', json.dumps(data, ensure_ascii=False))).lastrowid
                docs[path] = doc_id, data['title']
                for tag, field in [('kind','document_kind'), ('status','review_status'),
                                   ('source','source_ids'), ('domain','domain'),
                                   ('collection','collection'), ('edition','source_editions')]:
                    values = data.get(field) or []
                    if isinstance(values, str):
                        values = [values]
                    _require(isinstance(values, list), f'Invalid {field} in {path}')
                    db.executemany('INSERT INTO tags VALUES (?,?,?)',
                                   ((doc_id, tag, v) for v in values if v))
            db.execute('INSERT INTO search(rowid,title,body) VALUES (?,?,?)', (*docs[path], body))
        db.execute("INSERT INTO search(search) VALUES ('optimize')")
        db.execute("INSERT INTO search(search) VALUES ('integrity-check')")
        db.commit()
    return len(docs)


def stage(base: Path, delta: Path, dest: Path, snapshot_id: str) -> dict:
    """Verify a published base, apply text additions/replacements, then verify the candidate."""
    base, delta, dest = map(Path, (base, delta, dest))
    sid = _identifier(snapshot_id)
    _require(not dest.exists() and not dest.is_symlink(), f'Destination exists: {dest}')
    for parent in (base, delta):
        _require(not dest.resolve().is_relative_to(parent.resolve()), 'Nested destination')
    changes = _tree(delta)
    _require(changes and all(p.endswith(('.md','.json')) and p not in (MANIFEST, INVENTORY)
                            for p in changes), 'Expected a Markdown/JSON delta')
    _require(not (base / MANIFEST).is_symlink() and not base.is_symlink(),
             'Redirected manifest')
    before = _digest(base / MANIFEST)
    parent, files = _verified(base)
    _require(sid != parent['snapshot_id'], 'Reused snapshot ID')
    changes = {p: (_digest(delta / p), (delta / p).stat().st_size) for p in changes}
    for rel in changes.keys() & files.keys():
        if rel.endswith('.md'):
            def front(path):
                data = path.read_bytes().replace(b'\r\n', b'\n')
                return data.split(b'\n---\n', 1)[0] if data.startswith(b'---\n') else None
            _require(front(base/rel) == front(delta/rel), f'Changed indexed metadata at {rel}')
    files.update(changes)
    _require(len({p.casefold() for p in files}) == len(files), 'Path case collision')
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent, prefix='.staging-') as tmp:
        root = Path(tmp) / 'candidate'
        root.mkdir()
        for rel in sorted(files):
            src = (delta if rel in changes else base) / rel
            target = root / rel
            if not target.parent.is_dir():
                target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as out:
                out.write(src.read_bytes())
        count = _index(root, base, files, sid)
        files[INDEX] = _digest(root / INDEX), (root / INDEX).stat().st_size
        _dump(root / INVENTORY, [dict(path=p,sha256=h,size=n) for p,(h,n) in sorted(files.items())])
        manifest = dict(parent, snapshot_id=sid, previous_snapshot_id=parent['snapshot_id'],
                        base_manifest_sha256=before, inventory_sha256=_digest(root / INVENTORY),
                        file_count=len(files), text_file_count=len(files)-1, indexed_documents=count,
                        corpus_sources_sha256=files[SOURCES][0],
                        business_models=_load(root / COVERAGE)['business_models'])
        _dump(root / MANIFEST, manifest)
        verify(root)
        _require(before == _digest(base / MANIFEST), 'Base changed during staging')
        _require(not dest.exists() and not dest.is_symlink(), 'Destination occupied')
        root.rename(dest)
    return manifest


def activate(skill: Path, snapshot_id: str, expected_base: str) -> dict:
    """Switch to a verified direct successor, or roll back to its verified parent."""
    knowledge = Path(skill) / 'knowledge'
    snapshots = knowledge / 'snapshots'
    pointer = knowledge / 'active.json'
    _require(not any(p.is_symlink() for p in (knowledge, snapshots, pointer)), 'Redirected path')
    current = snapshots / _identifier(expected_base)
    candidate = snapshots / _identifier(snapshot_id)
    lock = knowledge / '.publication.lock'
    with lock.open('x'):
        pass
    try:
        expected = dict(format_version=1, snapshot_id=expected_base)
        _require(_load(pointer) == expected, 'Stale current snapshot')
        old = verify(current)
        new = verify(candidate)
        _require(old['snapshot_id'] == expected_base and new['snapshot_id'] == snapshot_id,
                 'Folder and manifest disagree')
        if new.get('previous_snapshot_id') == expected_base:
            _require(new.get('base_manifest_sha256') == _digest(current / MANIFEST), 'Base drift')
        else:
            _require(old.get('previous_snapshot_id') == snapshot_id and
                     old.get('base_manifest_sha256') == _digest(candidate / MANIFEST),
                     'Unrelated snapshot or rollback target drift')
        with tempfile.TemporaryDirectory(dir=knowledge, prefix='.publish-') as tmp:
            staged = Path(tmp) / 'active.json'
            _dump(staged, dict(format_version=1, snapshot_id=snapshot_id))
            _require(_load(pointer) == expected, 'Current snapshot changed')
            os.replace(staged, pointer)
    finally:
        lock.unlink()
    return new
