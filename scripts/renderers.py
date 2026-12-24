"""Check each part's and pattern's renderer records against the renderers' code.

Every part and pattern records, by hand, a state (missing, partial or built) for sokkel-ui,
sokkel-egui, sokkel-tui and sokkel-gpui, and the files that draw it (`sources`). This reads local
checkouts of the four and looks, for each id, for the public symbol a renderer draws it with: the id
in PascalCase (command-palette -> CommandPalette), a Rust `pub struct|enum|fn|type` under crates/
(sokkel-egui, sokkel-tui, sokkel-gpui), an exported component under packages/ (sokkel-ui).
scripts/renderer-symbols.json names the symbols for ids a renderer draws under another name, or with
no symbol of its own (null: not checked), each with its reason.

An error: a part recorded missing whose symbol the renderer has, or a source that is no file in the
renderer's checkout (its record fell behind).
A warning: a part recorded built or partial whose symbol is not found (a name to add to the
exceptions file, or code that was removed).

    uv run python scripts/renderers.py --egui ../sokkel-egui --tui ../sokkel-tui --ui ../sokkel-ui \
        --gpui ../sokkel-gpui

The checkouts may also come from SOKKEL_EGUI, SOKKEL_TUI, SOKKEL_UI and SOKKEL_GPUI. With
--changed <path>... (the files a pull request changes) an error counts only for the parts those paths
name; the others are reported as warnings. A change to this script, its exceptions file or its
workflow counts them all. In GitHub Actions the findings are also written as annotations.
"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCEPTIONS = ROOT / 'scripts' / 'renderer-symbols.json'
SELF = {'scripts/renderers.py', 'scripts/renderer-symbols.json', '.github/workflows/renderers.yaml'}
RENDERERS = {
    'sokkel-ui': ('ui', 'SOKKEL_UI', 'ts'),
    'sokkel-egui': ('egui', 'SOKKEL_EGUI', 'rust'),
    'sokkel-tui': ('tui', 'SOKKEL_TUI', 'rust'),
    'sokkel-gpui': ('gpui', 'SOKKEL_GPUI', 'rust'),
}
SKIP_DIRS = {'node_modules', 'target', 'dist', '.git'}
RUST = re.compile(r'^\s*pub\s+(?:struct|enum|fn|type)\s+([A-Za-z_]\w*)', re.M)
TS_DECL = re.compile(r'^\s*export\s+(?:default\s+)?(?:const|let|function|class)\s+([A-Za-z_$][\w$]*)', re.M)
TS_LIST = re.compile(r'^\s*export\s*\{([^}]*)\}', re.M)


def pascal(id_):
    return ''.join(w[:1].upper() + w[1:] for w in id_.split('-'))


def sources(root, top, suffixes):
    for dirpath, dirnames, filenames in os.walk(root / top):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for f in sorted(filenames):
            if f.endswith(suffixes) and not re.search(r'\.(test|spec|stories)\.tsx?$', f):
                yield Path(dirpath) / f


def symbols(root, lang):
    """Each public symbol's name and the first file (in path order) that declares it."""
    found = {}
    if lang == 'rust':
        for path in sources(root, 'crates', ('.rs',)):
            for m in RUST.finditer(path.read_text(errors='replace')):
                found.setdefault(m.group(1), path.relative_to(root).as_posix())
    else:
        for path in sources(root, 'packages', ('.ts', '.tsx')):
            text = path.read_text(errors='replace')
            names = [m.group(1) for m in TS_DECL.finditer(text)]
            for m in TS_LIST.finditer(text):
                for item in m.group(1).split(','):
                    item = item.strip()
                    if item and not item.startswith('type '):
                        names.append(item.split(' as ')[-1].strip())
            for n in names:
                found.setdefault(n, path.relative_to(root).as_posix())
    return found


def commit(root):
    try:
        return subprocess.run(['git', '-C', str(root), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return 'an unknown commit'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    for name, (flag, env, _) in RENDERERS.items():
        ap.add_argument(f'--{flag}', default=os.environ.get(env), help=f'a {name} checkout (or ${env})')
    ap.add_argument('--changed', nargs='*', help='the paths a pull request changes: errors count only for the parts they name')
    args = ap.parse_args()
    annotate = os.environ.get('GITHUB_ACTIONS') == 'true'

    index = json.loads((ROOT / 'index.json').read_text())
    entries = [(e['id'], e['file']) for e in index['parts'] + index['patterns']]
    ids = {i for i, _ in entries}
    exceptions = json.loads(EXCEPTIONS.read_text())
    problems = []
    for name, table in exceptions.items():
        if name.startswith('$'):
            continue
        if name not in RENDERERS:
            problems.append(f'{EXCEPTIONS.name}: {name} is not a renderer')
            continue
        for id_, entry in table.items():
            if id_ not in ids:
                problems.append(f'{EXCEPTIONS.name}: {name}.{id_} is no part or pattern in index.json')
            elif not isinstance(entry, dict) or not entry.get('reason') or not (entry.get('symbols') is None or (isinstance(entry['symbols'], list) and entry['symbols'])):
                problems.append(f'{EXCEPTIONS.name}: {name}.{id_} needs a reason and symbols (a list, or null)')
    if problems:
        sys.exit('\n'.join(problems))

    strict = args.changed is None or any(p in SELF for p in args.changed)
    changed = None if strict else {Path(p).stem for p in args.changed if re.match(r'^(parts|patterns)/[^/]+\.(json|md)$', p)}

    errors, warnings = [], []

    def report(level, file, message):
        (errors if level == 'error' else warnings).append(message)
        print(f'{level}: {file}: {message}')
        if annotate:
            print(f'::{level} file={file},title=renderer record::{message}')

    def behind(count, id_, file, message):
        if changed is None or id_ in changed:
            count['errors'] += 1
            report('error', file, message)
        else:
            count['warnings'] += 1
            report('warning', file, message + ' (a part this change leaves alone)')

    summary = []
    for name, (flag, env, lang) in RENDERERS.items():
        path = getattr(args, flag)
        if not path:
            sys.exit(f'no {name} checkout: pass --{flag} <path> or set {env}')
        root = Path(path)
        if not root.is_dir():
            sys.exit(f'{name}: {root} is not a directory')
        found, at = symbols(root, lang), commit(root)
        table = exceptions.get(name, {})
        count = {'built': 0, 'partial': 0, 'missing': 0, 'by name': 0, 'by exception': 0, 'not checked': 0, 'sources': 0, 'errors': 0, 'warnings': 0}
        for id_, file in entries:
            spec = json.loads((ROOT / file).read_text())
            record = spec.get('renderers', {}).get(name, {})
            state, as_of = record.get('state', 'missing'), record.get('as_of', '?')
            count[state] = count.get(state, 0) + 1
            for source in spec.get('sources', {}).get(name, []):
                # a path, then what in it draws the part: crates/core/src/kicker.rs (Kicker)
                path = source.split(' (')[0]
                if (root / path).is_file():
                    count['sources'] += 1
                else:
                    behind(count, id_, file, f'{name}: {path} is no file at {at}: update its sources')
            if id_ in table:
                wanted = table[id_]['symbols']
                if wanted is None:
                    count['not checked'] += 1
                    continue
            else:
                wanted = [pascal(id_)]
            hit = next((s for s in wanted if s in found), None)
            if hit and state != 'missing':
                count['by exception' if id_ in table else 'by name'] += 1
            if hit and state == 'missing':
                behind(count, id_, file, f'{name}: recorded missing as of {as_of}, but {hit} exists in {found[hit]} at {at}: update its record')
            elif not hit and state != 'missing':
                count['warnings'] += 1
                report('warning', file, f'{name}: recorded {state} as of {as_of}, but no {" or ".join(wanted)} is in its code at {at}: a name for scripts/renderer-symbols.json, or removed code')
        summary.append((name, at, count))

    print()
    for name, at, c in summary:
        print(f"{name} at {at}: {c['built']} built, {c['partial']} partial, {c['missing']} missing; "
              f"symbol found for {c['by name']} by name and {c['by exception']} by exception, {c['not checked']} not checked; {c['sources']} sources found; "
              f"{c['errors']} errors, {c['warnings']} warnings")
    if errors:
        sys.exit(f'{len(errors)} renderer records fell behind their code')


if __name__ == '__main__':
    main()
