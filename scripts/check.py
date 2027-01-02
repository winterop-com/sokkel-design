"""Check sokkel-design's specs: JSON Schema, the markdown tree's schema and fixtures, each key's kind of name against tokens/tokens.resolved.json, painted states, word samples, the index's version and statuses, each part's renderers, each word's message id and English against messages/en.json (sokkel-ui's catalogs at the pin), the surfaces its pieces stand on, its cells and glyphs, the index's cell grid and color depth (the sixteen-color role map and what lies under a layer included), its page and the options that the page names, its status vocabulary, each icon's Nerd Font codepoint against vendor/nerd-fonts.json, glyphs.json, and that the resolved file was made from the sokkel-ui commit sokkel-ui.json pins."""
import json, re, sys
from pathlib import Path
import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contrast  # noqa: E402

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
RESOLVED = json.load(open(sys.argv[2] if len(sys.argv) > 2 else ROOT / 'tokens/tokens.resolved.json'))
schema = json.load(open(ROOT / 'schema/part.schema.json'))
paints_schema = json.load(open(ROOT / 'schema/paints.schema.json'))
jsonschema.Draft202012Validator.check_schema(paints_schema)
index = json.load(open(ROOT / 'index.json'))
pin = json.load(open(ROOT / 'sokkel-ui.json'))
themes = index['themes']['specimens']
sets = [RESOLVED['themes'][th][s] for th in themes for s in ('light', 'dark')]
colors = set.intersection(*[set(d['colors']) for d in sets])
lengths = set.intersection(*[set(d['lengths']) for d in sets])
numbers = set.intersection(*[set(d['numbers']) for d in sets])
durations = set.intersection(*[set(d.get('durations', {})) for d in sets])
texts = set.intersection(*[set(d['text']) for d in sets])
density = set.intersection(*[set(v) for v in RESOLVED['density'].values()])
every_set = [(th, sc, RESOLVED['themes'][th][sc]) for th in RESOLVED['themes'] for sc in ('light', 'dark')]
glyphs = json.load(open(ROOT / index.get('glyphs', 'glyphs.json')))
glyph_names = {k for k in glyphs['glyphs']} | {k for k in glyphs['icons'] if not k.startswith('$')} | {'box'}
renderer_ids = [r['id'] for r in index.get('renderers', [])]
catalog_path = ROOT / 'messages' / 'en.json'
catalog = json.load(open(catalog_path)) if catalog_path.exists() else None
translations = {p.stem: json.load(open(p)) for p in sorted((ROOT / 'messages').glob('*.json')) if p.stem != 'en'}

problems = []
made = RESOLVED.get('sokkelUi', {})
if made.get('commit') != pin['commit'] or made.get('repo') != pin['repo']:
    problems.append(f"tokens/tokens.resolved.json was made from sokkel-ui at {made.get('commit')}, but sokkel-ui.json pins {pin['commit']}: run bun scripts/resolve.ts")
if not re.match(r'^\d+\.\d+\.\d+$', str(index.get('version', ''))):
    problems.append(f"index.json: version {index.get('version')!r} is not a version X.Y.Z (its minor is the release train's, shared by every renderer)")
for e in jsonschema.Draft202012Validator(paints_schema).iter_errors(RESOLVED.get('paints', {})):
    problems.append(f'tokens.resolved.json paints: {"/".join(map(str, e.path))}: {e.message[:160]}')

for language in ('fil', 'nb'):
    if language not in translations: problems.append(f'messages/{language}.json is missing: run bun scripts/resolve.ts')
for language, texts_of in translations.items():
    for i in sorted(set(catalog or {}) - set(texts_of)): problems.append(f'messages/{language}.json has no {i}')
    for i in sorted(set(texts_of) - set(catalog or {})): problems.append(f'messages/{language}.json: {i} is not in messages/en.json')

if renderer_ids != ['sokkel-ui', 'sokkel-egui', 'sokkel-tui', 'sokkel-gpui']:
    problems.append(f'index.json: renderers {renderer_ids} are not sokkel-ui, sokkel-egui, sokkel-tui and sokkel-gpui, the keys every part\'s renderers holds')
cells = index.get('cells', {})
cb = cells.get('breakpoints', {})
for key in ('pxPerColumn', 'pxPerRow'):
    if not isinstance(cells.get(key), (int, float)) or isinstance(cells.get(key), bool) or cells[key] <= 0: problems.append(f'index.json: cells.{key} is not a length in px')
for name, at in index['breakpoints'].items():
    # A breakpoint names its length token, or, where the tokens have none yet (xl), gives its px.
    if 'token' in at:
        if at['token'] not in lengths: problems.append(f"index.json: breakpoints.{name}.token {at['token']} is not a length token")
    elif not isinstance(at.get('px'), int) or at['px'] <= 0: problems.append(f'index.json: breakpoints.{name} has neither a token nor its px')
for name, at in cb.items():
    want = index['breakpoints'].get(name, {}).get('token')
    if at.get('token') != want: problems.append(f"index.json: cells.breakpoints.{name}.token {at.get('token')} is not the breakpoint's token {want}")
    if not isinstance(at.get('columns'), int) or at['columns'] <= 0: problems.append(f'index.json: cells.breakpoints.{name}.columns is not a count of columns')
if set(cb) != set(index['breakpoints']): problems.append('index.json: cells.breakpoints does not hold every breakpoint')
else:
    by_px = sorted(index['breakpoints'], key=lambda n: index['breakpoints'][n].get('px', 0))
    cols = [cb[n]['columns'] for n in by_px]
    if cols != sorted(cols) or len(set(cols)) != len(cols): problems.append(f'index.json: cells.breakpoints: columns do not rise with the breakpoints ({", ".join(by_px)})')
for i, size in enumerate(cells.get('checkSizes', [])):
    if not (isinstance(size.get('columns'), int) and isinstance(size.get('rows'), int)): problems.append(f'index.json: cells.checkSizes[{i}] is not columns by rows')
role_names = set.intersection(*[set(d['text']) for _, _, d in every_set])
listed_roles = {k for k in cells.get('textRoles', {}) if not k.startswith('$')}
if listed_roles != role_names:
    problems.append(f'index.json: cells.textRoles lacks {sorted(role_names - listed_roles)} and has {sorted(listed_roles - role_names)} beyond the resolved text roles')
for role, look in cells.get('textRoles', {}).items():
    if role.startswith('$'): continue
    if set(look) != {'bold', 'italic', 'ink'} or not isinstance(look['bold'], bool) or not isinstance(look['italic'], bool):
        problems.append(f'index.json: cells.textRoles.{role} is not bold, italic and ink')
    elif look['ink'] != 'piece' and look['ink'] not in colors: problems.append(f"index.json: cells.textRoles.{role}.ink {look['ink']} is neither piece nor a color")
ansi = index.get('colorDepth', {}).get('ansi16', {}).get('tokens', [])
if len(ansi) != 16: problems.append(f'index.json: colorDepth.ansi16.tokens names {len(ansi)} colors, not 16')
for th, sc, d in every_set:
    for name in ansi:
        if name not in d['colors']: problems.append(f'index.json: colorDepth.ansi16 {name} is not a color in {th} {sc}')
        elif len(d['colors'][name]) != 7: problems.append(f'index.json: colorDepth.ansi16 {name} is not opaque in {th} {sc}')
for token, index16 in index.get('colorDepth', {}).get('ansi16', {}).get('paints', {}).items():
    if token.startswith('$'): continue
    if token not in colors: problems.append(f'index.json: colorDepth.ansi16.paints {token} is not a color in every resolved theme and scheme')
    if index16 not in ('default', 'reverse') and index16 not in ansi: problems.append(f'index.json: colorDepth.ansi16.paints.{token} {index16} is neither default, reverse nor an ansi-* token')
ansi_paints = index.get('colorDepth', {}).get('ansi16', {}).get('paints', {})
for token in sorted(colors - set(ansi) - set(ansi_paints)): problems.append(f'index.json: colorDepth.ansi16.paints leaves out {token}')
if set(index.get('colorDepth', {}).get('underLayer', {})) - {'$description'} != {'truecolor', 'ansi256', 'ansi16', 'none'}:
    problems.append('index.json: colorDepth.underLayer does not say each depth')

st = index.get('statuses', {})
for name, look in st.get('colors', {}).items():
    for field in ('color', 'ink'):
        if look.get(field) not in colors: problems.append(f"index.json: statuses.colors.{name}.{field} {look.get(field)} is not a color in every resolved theme and scheme")
    # A status chip's paint: the chip variant it names, resolved at rest in every theme and scheme.
    chip_key = f"chip.{look.get('chip')}.rest.container"
    for th, schemes in RESOLVED.get('paints', {}).items():
        missing = [sc for sc, paints in schemes.items() if chip_key not in paints]
        if missing:
            problems.append(f"index.json: statuses.colors.{name}.chip {look.get('chip')} is not a chip variant resolved in {th} {'/'.join(missing)} ({chip_key})")
            break
for family in ('run', 'health'):
    for state, color in st.get(family, {}).items():
        if state.startswith('$'): continue
        if color not in st.get('colors', {}): problems.append(f'index.json: statuses.{family}.{state} {color} is not one of statuses.colors')
for state in st.get('live', []):
    if state not in st.get('run', {}) and state not in st.get('health', {}): problems.append(f'index.json: statuses.live {state} is not a state')
if 'status-dot' not in glyphs['glyphs']: problems.append('glyphs.json: statuses draw status-dot, which it lacks')

def ascii_ok(v): return all(isinstance(x, str) and x and all(32 <= ord(c) < 127 for c in x) for x in (v if isinstance(v, list) else [v]))
for name, glyph in glyphs['glyphs'].items():
    if 'unicode' not in glyph or 'ascii' not in glyph: problems.append(f'glyphs.json: glyphs.{name} needs a unicode and an ascii form'); continue
    if isinstance(glyph['unicode'], list) != isinstance(glyph['ascii'], list): problems.append(f'glyphs.json: glyphs.{name}: one form is frames and the other not')
    if not ascii_ok(glyph['ascii']): problems.append(f'glyphs.json: glyphs.{name}.ascii is not printable ASCII')
    if 'frame' in glyph and glyph['frame'] not in durations: problems.append(f"glyphs.json: glyphs.{name}.frame {glyph['frame']} is not a duration token")
for form, box in ((k, v) for k, v in glyphs['box'].items() if not k.startswith('$')):
    if set(box) != set(glyphs['box']['rounded']): problems.append(f'glyphs.json: box.{form} does not have the pieces rounded has')
    if form == 'ascii' and not ascii_ok(list(box.values())): problems.append('glyphs.json: box.ascii is not printable ASCII')
for name, icon in glyphs['icons'].items():
    if name.startswith('$'): continue
    m = re.match(r'^U\+([0-9A-F]{4,5})$', icon.get('nerdFont', ''))
    if not m or not (0xE000 <= int(m.group(1), 16) <= 0xF8FF or int(m.group(1), 16) >= 0xF0000): problems.append(f'glyphs.json: icons.{name}.nerdFont is not a private-use codepoint')
    if not icon.get('unicode') or not ascii_ok(icon.get('ascii', '')): problems.append(f'glyphs.json: icons.{name} needs a unicode form and a printable ASCII one')
nerd_path = ROOT / 'vendor' / 'nerd-fonts.json'
nerd = json.load(open(nerd_path))['codepoints'] if nerd_path.exists() else None
if nerd is None: problems.append('vendor/nerd-fonts.json is missing: run python3 scripts/nerd-fonts.py <tag>')
for name, icon in glyphs['icons'].items():
    if name.startswith('$') or nerd is None: continue
    known = nerd.get(icon.get('nerdFontName', ''))
    if known is None: problems.append(f"glyphs.json: icons.{name}.nerdFontName {icon.get('nerdFontName')} is not a glyph of the vendored Nerd Fonts")
    elif known != icon.get('nerdFont'): problems.append(f"glyphs.json: icons.{name}.nerdFont is {icon.get('nerdFont')}, Nerd Fonts puts {icon['nerdFontName']} at {known}")
missing_sources = [k for sc in ('light', 'dark') for k, v in RESOLVED.get('paintSources', {}).get(sc, {}).items() if 'standsOn' not in v]
if missing_sources: problems.append(f'tokens.resolved.json: {len(missing_sources)} paint sources say no standsOn: run bun scripts/resolve.ts')

def color_ok(v, where):
    if v in ('none', 'inherit'): return
    m = re.match(r'^mix(-oklab)?\((.+)\)$', v)
    if m:
        for part in re.split(r',\s*', m.group(2)): color_ok(part.split()[0], where)
        return
    name = v.split('/')[0]
    if name not in colors: problems.append(f'{where}: {name} is not a color in every resolved theme and scheme')

def length_ok(v, where, also=()):
    if v is None or isinstance(v, (int, float, dict)): return
    if v.startswith('text.'): problems.append(f'{where}: text role {v} under a length key')
    elif v.startswith('density.'):
        if v[8:] not in density: problems.append(f'{where}: {v} is not a density length')
    elif v not in lengths and v not in also: problems.append(f'{where}: {v} is not a length token{" or a duration" if also else ""}')

def opacity_ok(v, where):
    if isinstance(v, str) and v not in numbers: problems.append(f'{where}: {v} is not a number token')

def radius_ok(v, where):
    if not v.startswith('radius') or v not in lengths: problems.append(f'{where}: {v} is not a radius token')

def text_ok(v, where):
    if not v.startswith('text.') or v[5:] not in texts: problems.append(f'{where}: {v} is not a text role')

def ring_ok(r, where):
    color_ok(r['color'], where)
    length_ok(r['width'], where + '.width')
    if 'offset' in r: length_ok(r['offset'], where + '.offset')
    if 'dark' in r: color_ok(r['dark']['color'], where + '.dark')

def paint_ok(p, where):
    for k in ('ground', 'edge', 'ink', 'rule', 'mark', 'placeholder'):
        if k in p: color_ok(p[k], f'{where}.{k}')
    if 'ring' in p: ring_ok(p['ring'], f'{where}.ring')
    if 'text' in p: text_ok(p['text'], f'{where}.text')
    if 'radius' in p: radius_ok(p['radius'], f'{where}.radius')
    if 'opacity' in p: opacity_ok(p['opacity'], f'{where}.opacity')
    if 'dark' in p: paint_ok(p['dark'], f'{where}.dark')

def slots(word):
    texts = [word] if isinstance(word, str) else [word['one'], word['other']]
    found = {s for t in texts for s in re.findall(r'\{(\w+)\}', t)}
    return found | ({'count'} if isinstance(word, dict) else set())

def names(key, text):
    """If the text has the key as a whole name."""
    return re.search(r'(?<![A-Za-z0-9_])' + re.escape(key) + r'(?![A-Za-z0-9_])', text) is not None

def code_of(page):
    """The text of each fenced block and each code span of a page. A page names an option there."""
    fence = r'^```.*?^```'
    return '\n'.join(re.findall(fence, page, re.S | re.M) + re.findall(r'`([^`]+)`', re.sub(fence, '', page, flags=re.S | re.M)))

listed = {e['id']: e for e in index['parts'] + index['patterns']}
summary = {}
pages = {'pages': 0, 'words': 0, 'states': 0}
for f in sorted(list((ROOT / 'parts').glob('*.json')) + list((ROOT / 'patterns').glob('*.json'))):
    d = json.load(open(f)); name = f.relative_to(ROOT)
    for e in sorted(jsonschema.Draft202012Validator(schema).iter_errors(d), key=lambda e: list(e.path)):
        problems.append(f'{name}: schema: {"/".join(map(str, e.path))}: {e.message[:160]}')
    entry = listed.get(d['id'])
    if entry is None: problems.append(f'{name}: not listed in index.json')
    elif entry.get('status') != d['status']: problems.append(f"{name}: status {d['status']}, index.json says {entry.get('status')}")
    if d['status'] not in ('stable', 'preview'): problems.append(f"{name}: status {d['status']}: nothing in the contract is a draft")
    # Each part has a page beside its JSON. The page names each option in a code span. Words and states are only counted.
    page_path = f.with_suffix('.md')
    if not page_path.exists(): problems.append(f'{name}: has no page {page_path.relative_to(ROOT)}')
    else:
        page = page_path.read_text(); code = code_of(page); pages['pages'] += 1
        for k in d.get('options', {}):
            if not names(k, code): problems.append(f'{page_path.relative_to(ROOT)}: does not name the option {k} of {name} in a code span')
        for k, word in d.get('words', {}).items():
            if not names(k, page) and not any(text in page for text in ([word] if isinstance(word, str) else word.values())): pages['words'] += 1
        pages['states'] += sum(1 for k in d.get('states', {}) if not names(k, page))
    ren = d.get('renderers', {})
    # A preview part may start in a native renderer. Stable is as sokkel-ui draws it, except a part that no browser can have (nativeOnly).
    on_web = ren.get('sokkel-ui', {}).get('state') != 'missing'
    if 'nativeOnly' in d:
        if on_web: problems.append(f'{name}: nativeOnly, but sokkel-ui has it (renderers)')
        if not any(r.get('state') == 'built' for who, r in ren.items() if who != 'sokkel-ui'): problems.append(f'{name}: nativeOnly, and no native renderer has built it (renderers)')
    elif d['status'] == 'stable' and not on_web:
        problems.append(f"{name}: {d['status']}, and sokkel-ui has not built it (renderers)")
    named = set(d['anatomy']) | set(d.get('variants', {})) | set(d.get('pieces', {})) | {'default'}
    for piece, surface in d.get('standsOn', {}).items():
        if piece not in named: problems.append(f'{name}: standsOn.{piece} is not a piece, a variant or default')
        for th, sc, rs in every_set:
            value = rs['colors'].get(surface)
            if value is None: problems.append(f'{name}: standsOn.{piece} {surface} is not a color in {th} {sc}'); break
            if len(value) != 7: problems.append(f'{name}: standsOn.{piece} {surface} is not opaque in {th} {sc} ({value})'); break
    for piece, surfaces in d.get('alsoStandsOn', {}).items():
        if piece not in named: problems.append(f'{name}: alsoStandsOn.{piece} is not a piece, a variant or default')
        for surface in surfaces:
            for th, sc, rs in every_set:
                value = rs['colors'].get(surface)
                if value is None: problems.append(f'{name}: alsoStandsOn.{piece} {surface} is not a color in {th} {sc}'); break
                if len(value) != 7: problems.append(f'{name}: alsoStandsOn.{piece} {surface} is not opaque in {th} {sc} ({value})'); break
    c = d.get('cells', {})
    for piece in c.get('pieces', {}):
        if piece not in d['anatomy']: problems.append(f'{name}: cells.pieces.{piece} is not in anatomy')
    for size in c.get('sizes', {}):
        if size not in d.get('sizes', {}): problems.append(f'{name}: cells.sizes.{size} is not a size')
    for glyph in c.get('glyphs', []):
        if glyph not in glyph_names: problems.append(f'{name}: cells.glyphs {glyph} is not in glyphs.json')
    single = {k for k in d['states'] if '+' not in k}
    for k, v in d['states'].items():
        for s in k.split('+'):
            if s not in single: problems.append(f'{name}: states.{k}: {s} is not a single state')
        effect = v.get('effect', {})
        if effect.get('ring'): ring_ok(effect['ring'], f'{name}: states.{k}.effect.ring')
        if 'opacity' in effect: opacity_ok(effect['opacity'], f'{name}: states.{k}.effect.opacity')
        piece = effect.get('piece')
        # container, in a part with variants, is each variant's own paint (paints.ts keys it so).
        if piece and piece not in d['anatomy'] and not (piece == 'container' and 'variants' in d):
            problems.append(f'{name}: states.{k}.effect.piece {piece} not in anatomy')
    for group in ('variants', 'pieces'):
        for piece, pmap in d.get(group, {}).items():
            if group == 'pieces' and piece not in d['anatomy'] and not (piece == 'container' and 'container' in d['anatomy']):
                problems.append(f'{name}: pieces.{piece} not in anatomy')
            for state, paint in pmap.items():
                for s in state.split('+'):
                    if s not in single: problems.append(f'{name}: {group}.{piece}: state {s} not listed')
                paint_ok(paint, f'{name}: {group}.{piece}.{state}')
    for piece, without in d.get('variantsWithout', {}).items():
        if piece not in d.get('pieces', {}): problems.append(f'{name}: variantsWithout.{piece} is not a piece with paints')
        for variant in without:
            if variant not in d.get('variants', {}): problems.append(f'{name}: variantsWithout.{piece} {variant} is not a variant')
    for k, v in d.get('sizes', {}).items():
        for key, val in v.items():
            if key == 'text': text_ok(val, f'{name}: sizes.{k}.text')
            elif key == 'radius': radius_ok(val, f'{name}: sizes.{k}.radius')
            elif key not in ('note', 'radiusMax', 'textBelowMd'): length_ok(val, f'{name}: sizes.{k}.{key}')
    for k, v in d.get('layout', {}).items():
        val = v['value'] if isinstance(v, dict) and 'value' in v else v
        length_ok(val, f'{name}: layout.{k}', durations)
    for k, v in d.get('breakpoints', {}).items():
        at = v['width'].split()[1]
        if not at.isdigit(): length_ok(at, f'{name}: breakpoints.{k}.width')
    key_ids = [k.get('id') for k in d['keyboard']]
    for twice in sorted({str(i) for i in key_ids if key_ids.count(i) > 1}): problems.append(f'{name}: keyboard has two rules with the id {twice}')
    messages = d.get('messages', {})
    if catalog is None: problems.append('messages/en.json is missing: run bun scripts/resolve.ts')
    else:
        for k in d['words']:
            if k not in messages: problems.append(f'{name}: words.{k} has no messages entry (its message id, or null where the catalog holds none)')
        for k, m in messages.items():
            if k not in d['words']: problems.append(f'{name}: messages.{k} is not a word'); continue
            if m is None: continue
            if m['id'] not in catalog: problems.append(f"{name}: messages.{k}: {m['id']} is not in sokkel-ui's catalogs at the pin")
            elif catalog[m['id']] != m['en']: problems.append(f"{name}: messages.{k}: the English is {m['en']!r}, the catalog says {catalog[m['id']]!r}")
    samples = d.get('samples', {})
    for k, word in d['words'].items():
        if slots(word) and k not in samples: problems.append(f'{name}: words.{k} interpolates or counts, and has no samples')
    for k, given in samples.items():
        if k not in d['words']:
            problems.append(f'{name}: samples.{k} is not a word'); continue
        wanted = slots(d['words'][k])
        for i, sample in enumerate(given):
            missing = wanted - set(sample['with'])
            if missing: problems.append(f'{name}: samples.{k}[{i}] leaves out {", ".join(sorted(missing))}')
    paints = [key for key in RESOLVED.get('paints', {}).get('tidevann', {}).get('light', {}) if key.startswith(d['id'] + '.')]
    summary[str(name)] = {'status': d['status'], 'renderers': '/'.join(ren.get(r, {}).get('state', '?')[0] for r in renderer_ids), 'cells': 'cells' in d, 'states': len(d['states']), 'paints': len(paints), 'keys': len(d['keyboard']), 'words': len(d['words']), 'ids': sum(1 for m in messages.values() if m), 'samples': sum(len(v) for v in samples.values())}

# The markdown tree: its schema, and each fixture's text read into a tree the schema holds.
tree_schema = json.load(open(ROOT / 'schema/markdown-tree.schema.json'))
jsonschema.Draft202012Validator.check_schema(tree_schema)
tree_check = jsonschema.Draft202012Validator(tree_schema)
fixtures = ROOT / 'markdown' / 'fixtures'
texts_md = {p.stem for p in fixtures.glob('*.md')}
trees_json = {p.stem for p in fixtures.glob('*.json')}
for stem in sorted(texts_md ^ trees_json): problems.append(f'markdown/fixtures/{stem}: a text without its tree, or a tree without its text')
for stem in sorted(trees_json):
    for e in tree_check.iter_errors(json.load(open(fixtures / f'{stem}.json'))):
        problems.append(f'markdown/fixtures/{stem}.json: {"/".join(map(str, e.path))}: {e.message[:160]}')

# Text contrast over the resolved paints, held by tokens/contrast-baseline.json (scripts/contrast.py).
problems.extend(contrast.problems(RESOLVED))

for entry in listed.values():
    if not (ROOT / entry['file']).exists(): problems.append(f"index.json: {entry['file']} does not exist")
total = sum(v['paints'] for v in summary.values())
resolved_total = sum(len(s) for th in RESOLVED.get('paints', {}).values() for s in th.values())
print(json.dumps(summary))
print(f"contract {index.get('version')}; sokkel-ui at {pin['commit'][:12]}; paints per theme and scheme: {total}; resolved: {resolved_total}")
spec = json.load(open(ROOT / 'specimens.json'))
# The specimens' count, recounted: a story once in the full matrix however many entries name it; a capture per
# name in `each` (or one) for a pair entry and for each `also`; times each matrix's appearances.
def captures(entry): return len(entry['each']) if isinstance(entry.get('each'), list) else 1
full_ids = {s['id'] for s in spec['specimens'] if s['matrix'] == 'full'}
full_ids |= {s['id'] for s in spec['specimens'] for a in s.get('also', []) if a.get('matrix', 'pair') == 'full'}
pair_n = sum(captures(s) for s in spec['specimens'] if s['matrix'] == 'pair')
pair_n += sum(captures(a) for s in spec['specimens'] for a in s.get('also', []) if a.get('matrix', 'pair') == 'pair')
looks = {m: len(v['themes']) * len(v['schemes']) * len(v['densities']) for m, v in spec['matrices'].items()}
full_c, pair_c = len(full_ids) * looks['full'], pair_n * looks['pair']
want_count = {
    'full': f"{len(full_ids)} stories x {looks['full']} appearances = {full_c}",
    'pair': f"{pair_n} captures x {looks['pair']} appearances = {pair_c}",
    'perSide': full_c + pair_c,
}
if spec.get('count') != want_count: problems.append(f"specimens.json: count is {spec.get('count')}, but the list makes {want_count}")
specimens_md = (ROOT / 'specimens.md').read_text()
said = re.search(r'That is (\d+) stories across the full matrix \((\d+) captures\) and (\d+) captures across the pair matrix\s+\((\d+)\), \*\*(\d+) per side\*\*', specimens_md)
want_said = [len(full_ids), full_c, pair_n, pair_c, full_c + pair_c]
if said is None or [int(n) for n in said.groups()] != want_said:
    problems.append(f"specimens.md: its count ({' '.join(said.group(0).split()) if said else 'not found'}) is not the list's: {want_said[0]} stories ({want_said[1]}), {want_said[2]} pair captures ({want_said[3]}), {want_said[4]} per side")
md_rows = re.findall(r'^\| ((?:[^|/]+/)+[^|]+?) \|', specimens_md, re.M)
md_paths = {re.sub(r' \(new\)$', '', p) for p in md_rows}
# The new specimens (stories sokkel-ui has yet to add): the rows marked (new) and the number the prose gives are the list's.
new_ids = {s['id'] for s in spec['specimens'] if s.get('new')}
md_new = {p[:-len(' (new)')] for p in md_rows if p.endswith(' (new)')}
for p in sorted(new_ids - md_new): problems.append(f'specimens.md: {p} is new in specimens.json but not marked (new) in the list')
for p in sorted(md_new - new_ids): problems.append(f'specimens.md: {p} is marked (new) in the list but not new in specimens.json')
NUMBER_WORDS = {w: n for n, w in enumerate('no one two three four five six seven eight nine ten'.split())}
for said_new in re.findall(r'(\w+) (?:is|are) \*\*new\*\*|the (\w+) new ones?\b', specimens_md, re.I):
    word = next(w for w in said_new if w).lower()
    if NUMBER_WORDS.get(word, int(word) if word.isdigit() else -1) != len(new_ids):
        problems.append(f"specimens.md: it says {word} new, but specimens.json marks {len(new_ids)} new")
for p in sorted({s['id'] for s in spec['specimens']} - md_paths): problems.append(f'specimens.md: {p} is in specimens.json but not in the list')
for p in sorted(md_paths - {s['id'] for s in spec['specimens']}): problems.append(f'specimens.md: {p} is in the list but not in specimens.json')
print('specimens:', len(spec['specimens']), 'entries;', len({s['id'] for s in spec['specimens']}), 'story paths;', full_c + pair_c, 'captures per side')
print('markdown fixtures:', len(trees_json))
print(f"pages: {pages['pages']}; words that their page does not name: {pages['words']}; states that their page does not name: {pages['states']}")
print('problems:', len(problems))
for p in problems: print(' -', p)
sys.exit(1 if problems else 0)
