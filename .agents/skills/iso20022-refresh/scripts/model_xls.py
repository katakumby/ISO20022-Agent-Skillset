"""Static BIFF8/OfficeArt reader for the supplied text-and-PNG model workbooks.

Reject other sheet/cell/image formats instead of silently publishing partial evidence.
The only external dependency is olefile. No Excel engine, evaluation or link resolution.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from struct import unpack_from
import zlib

import olefile


def digest(data):
    return sha256(data).hexdigest()


def address(col, row):
    name = ""
    col += 1
    while col:
        col, digit = divmod(col - 1, 26)
        name = chr(65 + digit) + name
    return name + str(row + 1)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def records(data, office=False):
    pos = 0
    size = 8 if office else 4
    while pos < len(data):
        if not office and data[pos:pos + 2] == b'\0\0' and not any(data[pos:]):
            break
        require(pos + size <= len(data), 'truncated record header')
        if office:
            flags, kind, length = unpack_from('<HHI', data, pos)
            index = flags >> 4
        else:
            kind, length = unpack_from('<HH', data, pos)
            index = pos
        pos += size
        require(pos + length <= len(data), 'truncated record body')
        yield index, kind, data[pos:pos + length]
        pos += length


def strings(data):
    total, unique = unpack_from('<II', data)
    require(unique <= total and unique <= len(data) // 3, 'bad SST counts')
    pos = 8
    for _ in range(unique):
        n, flags = unpack_from('<HB', data, pos)
        pos += 3
        runs = extension = 0
        if flags & 8:
            runs, = unpack_from('<H', data, pos)
            pos += 2
        if flags & 4:
            extension, = unpack_from('<I', data, pos)
            pos += 4
        length = n * (1 + (flags & 1))
        yield data[pos:pos + length].decode('utf-16le' if flags & 1 else 'latin1')
        pos += length + 4 * runs + extension
    require(pos == len(data), 'unsupported SST layout')


def picture_store(group):
    pictures = {}
    for _, kind, root in records(group, True):
        require(kind == 0xf000, 'unexpected drawing group')
        for _, tag, store in records(root, True):
            if tag != 0xf001:
                continue
            for i, (_, t, entry) in enumerate(records(store, True), 1):
                require(t == 0xf007 and i not in pictures, 'bad picture store')
                # The embedded BLIP follows the 36-byte FBSE and optional name.
                (_, typ, payload), = records(entry[36 + entry[33]:], True)
                start = payload.find(b'\x89PNG\r\n\x1a\n')
                require(typ == 0xf01e and start in (17, 33), 'expected inline PNG')
                png = payload[start:]
                p = 8
                while p < len(png):
                    n, = unpack_from('>I', png, p)
                    end = p + 8 + n
                    require(end + 4 <= len(png), 'truncated PNG')
                    crc, = unpack_from('>I', png, end)
                    require(crc == zlib.crc32(png[p+4:end]), 'invalid PNG checksum')
                    p = end + 4
                require(png.endswith(b'IEND\xaeB\x60\x82'), 'missing PNG end')
                pictures[i] = png
    return pictures


def shapes(data, depth=0):
    require(depth < 16, 'excessive drawing depth')
    for _, kind, buf in records(data, True):
        if kind in (0xf002, 0xf003):
            yield from shapes(buf, depth + 1)
        elif kind == 0xf004:  # SpContainer
            shape = blip = anchor = None
            for entries, tag, body in records(buf, True):
                if tag == 0xf00a:
                    shape, = unpack_from('<I', body)
                elif tag == 0xf00b:
                    for i in range(entries):
                        key, val = unpack_from('<HI', body, 6*i)
                        if (key & 0x3fff) == 0x0104:
                            blip = val
                elif tag == 0xf010:
                    anchor = unpack_from('<9H', body)
            if anchor or blip:
                require(shape and blip and anchor, 'unresolved shape, anchor or image reference')
                yield shape, blip, anchor


def extract(data, assets=None):
    """Return all evidence locators. Optionally save byte-identical PNGs by hash."""
    require(len(data) <= 64 * 1024**2, 'oversize workbook')
    with olefile.OleFileIO(BytesIO(data)) as container:
        require(container.exists('Workbook'), 'expected OLE Workbook')
        stream = container.openstream('Workbook').read()
    names, sheets, pool = {}, {}, []
    drawings = defaultdict(bytearray)
    group = bytearray()
    objects = Counter()
    sheet = prior = None
    for offset, kind, v in records(stream):
        if kind == 0x003c:
            require(prior in (0xeb, 0xec), 'unsupported continuation outside drawing')
            kind = prior
        prior = kind
        if kind == 0x0085:
            start, state, typ, n, flags = unpack_from('<IBBBB', v)
            name = v[8:].decode('utf-16le' if flags & 1 else 'latin1')
            require(typ == 0 and state == 0 and name and name not in sheets and start not in names,
                    'hidden, unsupported or duplicate worksheet')
            names[start] = name
            sheets[name] = dict(cells={}, pictures=[])
        elif kind == 0x0809:
            version, typ = unpack_from('<HH', v)
            require(version == 0x600 and typ in (5, 16), 'expected BIFF8 worksheet')
            sheet = names[offset] if typ == 16 else None
        elif kind == 0xfc:
            pool = list(strings(v))
        elif kind == 0xfd:
            row, col, _, si = unpack_from('<HHHI', v)
            cell = address(col, row)
            require(si < len(pool) and cell not in sheets[sheet]['cells'], 'invalid cell reference')
            sheets[sheet]['cells'][cell] = pool[si]
        elif kind in (0x06, 0x203, 0x204, 0x205, 0x27e, 0xbd, 0xd6, 0x2f, 0x1c, 0x1b8, 0x1b6):
            raise ValueError(f'Unsupported cell, link, note or encryption record {kind:#x}')
        elif kind == 0x5d:
            require(unpack_from('<H', v, 4)[0] == 8, 'non-picture object')
            objects[sheet] += 1
        elif kind == 0xeb:
            group.extend(v)
        elif kind == 0xec:
            drawings[sheet].extend(v)
    store = picture_store(group)
    used = set()
    for name, info in sheets.items():
        for z, (sp, ref, a) in enumerate(shapes(drawings[name]), 1):
            require(ref in store, 'invalid picture reference')
            used.add(ref)
            info['pictures'].append(dict(shape_id=sp, store_index=ref, order=z,
                anchor=f'{address(a[1], a[3])}:{address(a[5], a[7])}',
                client_anchor=list(a), sha256=digest(store[ref])))
        require(len(info['pictures']) == objects[name] > 0, f'picture count mismatch on {name}')
    require('Introduction' in sheets and len(sheets) > 1, 'expected business model workbook')
    if assets:
        assets.mkdir(parents=True, exist_ok=True)
        for png in store.values():
            path = assets / (digest(png) + '.png')
            if not path.exists():
                path.write_bytes(png)
            require(digest(path.read_bytes()) == path.stem, 'asset collision')
    return dict(sha256=digest(data), size_bytes=len(data), sheets=sheets,
                unplaced=[dict(store_index=i, sha256=digest(store[i])) for i in sorted(store.keys()-used)])
