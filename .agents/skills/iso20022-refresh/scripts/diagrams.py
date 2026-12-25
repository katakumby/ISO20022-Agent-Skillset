"""Parse source-bound visual transcriptions and render the same edges to text and Mermaid."""
import re
from hashlib import sha256
from pathlib import Path


def load_drawings(source, evidence, folder):
    path = folder / (Path(source).stem + '.txt')
    lines = path.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0] != 'sha256 ' + evidence['sha256']:
        raise ValueError(f'Stale or missing visual transcription for {source}')
    sections = {}
    for lineno, line in enumerate(lines[1:], 2):
        line = line.strip()
        if not line:
            continue
        if line.startswith('[') and line.endswith(']') and line[1:-1] not in sections:
            graph = dict(nodes=[], inheritance=[], associations=[], notes=[])
            sections[line[1:-1]] = graph
            continue
        items = line.split()
        if not sections:
            raise ValueError(f'{path}:{lineno}: missing image section')
        if items[0] == '+':
            graph['nodes'].extend(items[1:])
        elif items[0] == '!':
            graph['notes'].append(line[2:])
        elif len(items) == 3 and items[1] == '<':
            graph['inheritance'].append((items[0], items[2]))
        elif len(items) == 7 and items[3] == '--':
            for mult in [items[1], items[5]]:
                if not re.fullmatch(r'(?:[0-9]+\.\.)?(?:[0-9]+|[*?-])', mult):
                    raise ValueError(f'{path}:{lineno}: bad multiplicity')
            graph['associations'].append((items[:3], items[4:]))
        else:
            raise ValueError(f'{path}:{lineno}: invalid or duplicate line {line!r}')
    expected = {key(name, pic) for name, sheet in evidence['sheets'].items()
                if name != 'Introduction' for pic in sheet['pictures']}
    if set(sections) != expected:
        raise ValueError(f'{source}: unresolved drawings {expected ^ set(sections)}')
    for section, graph in sections.items():
        nodes = set(graph['nodes'])
        refs = {item for edge in graph['inheritance'] for item in edge}
        refs.update(end[0] for edge in graph['associations'] for end in edge)
        if not nodes or refs - nodes or len(nodes) != len(graph['nodes']):
            raise ValueError(f'{source}/{section}: missing or duplicate nodes {refs-nodes}')
        if not all(re.fullmatch('[A-Za-z0-9_]+', name) for name in nodes):
            raise ValueError(f'{source}/{section}: unsupported component name')
    return sections


def key(name, picture):
    return name + '--' + str(picture['order'])


def mermaid(graph):
    # Number each edge for compact, unambiguous lookup of the two role labels.
    lines = ['classDiagram', 'direction TB']
    ids = {node: f'C{i}' for i, node in enumerate(graph['nodes'])}
    for node, alias in ids.items():
        lines.append(f'class {alias}["{node}"]')
    for child, parent in graph['inheritance']:
        lines.append(f'{ids[parent]} <|-- {ids[child]}')
    for i, (left, right) in enumerate(graph['associations'], 1):
        a, m, _ = left
        b, n, _ = right
        x = f' "{m}"' if m != '-' else ''
        y = f'"{n}" ' if n != '-' else ''
        lines.append(f'{ids[a]}{x} -- {y}{ids[b]} : A{i}')
    return '\n'.join(lines) + '\n'


def graph_markdown(graph):
    lines = ['### Specializations', '']
    if graph['inheritance']:
        lines += [f'- **{child}** specializes **{parent}**.' for child, parent in graph['inheritance']]
    else:
        lines.append('No generalization transcribed in this picture.')
    if graph['associations']:
        lines += ['', '### Association ends', '',
                  'Each multiplicity belongs to the end next to it. A dash means no label transcribed. '
                  'A question mark indicates uncertainty. Row order implies no direction or sequence.', '',
                  '| Key | Component | Multiplicity | Role | Component | Multiplicity | Role |',
                  '|---|---|---|---|---|---|---|']
        for i, (a, b) in enumerate(graph['associations'], 1):
            lines.append(f'| A{i} | ' + ' | '.join(f'`{x}`' for x in a + b) + ' |')
    if graph['notes']:
        lines += ['', '### Picture observations and limitations', ''] + ['- '+n for n in graph['notes']]
    lines += ['', '### Mermaid reconstruction', '',
              'Numbers refer to this picture’s association rows. Hollow triangles point to the parent. '
              'The layout and colors are derived. Consult the table for role labels.', '',
              '```mermaid', mermaid(graph).rstrip(), '```', '']
    return '\n'.join(lines)


def save_diagrams(source, evidence, folder, output):
    graphs = load_drawings(source, evidence, folder)
    output.mkdir(parents=True, exist_ok=True)
    for section, graph in graphs.items():
        content = mermaid(graph).encode()
        (output / (sha256(content).hexdigest()+'.mmd')).write_bytes(content)
    return graphs
