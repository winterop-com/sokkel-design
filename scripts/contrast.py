"""Text contrast over the resolved paints: every paint whose ink and ground are colors, in every theme
and scheme, read as the ink over its ground over the surface it stands on. Text keeps 4.5:1
(WCAG 2.2 AA for body text); a disabled state is exempt, as WCAG has it.

The pairs below 4.5:1 when the check came in are listed in tokens/contrast-baseline.json, each with
its ratio. check.py fails on a pair below 4.5:1 that the list lacks, on a listed pair that now
passes or is gone (take it off the list), and on a listed pair whose ratio fell. The list only
shrinks.

    python3 scripts/contrast.py            the pairs below 4.5:1, worst first
    python3 scripts/contrast.py --record   write the list from tokens/tokens.resolved.json as it is
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / 'tokens' / 'contrast-baseline.json'
NEED = 4.5


def _rgb(h):
    h = h.lstrip('#')
    alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)], alpha


def over(top, base):
    """`top` laid over an opaque `base`, as one opaque color."""
    c, a = _rgb(top)
    b, _ = _rgb(base)
    return '#' + ''.join('%02x' % round(c[i] * a + b[i] * (1 - a)) for i in range(3))


def _lum(h):
    c, _ = _rgb(h)
    c = [v / 255 for v in c]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    x, y = _lum(a), _lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def pairs(resolved):
    """Every checked pair as {theme.scheme.paint: ratio}."""
    out = {}
    sources = resolved.get('paintSources', {})
    for theme, schemes in resolved.get('paints', {}).items():
        for scheme, paints in schemes.items():
            colors = resolved['themes'][theme][scheme]['colors']
            for name, v in paints.items():
                ink, ground = v.get('ink'), v.get('ground')
                if not (isinstance(ink, str) and isinstance(ground, str) and ink.startswith('#') and ground.startswith('#')):
                    continue
                if 'disabled' in name.split('.'):
                    continue
                src = sources.get(scheme, {}).get(name) or sources.get('light', {}).get(name, {})
                base = colors.get(src.get('standsOn', 'background'), colors['background'])
                if len(base) == 9:
                    base = over(base, colors['background'])
                g = (v.get('flat') or {}).get('ground') or over(ground, base)
                out[f'{theme}.{scheme}.{name}'] = round(ratio(over(ink, g), g), 2)
    return out


def problems(resolved):
    found = pairs(resolved)
    listed = json.loads(BASELINE.read_text())['pairs'] if BASELINE.exists() else {}
    out = []
    new = sorted((r, k) for k, r in found.items() if r < NEED and k not in listed)
    for r, k in new:
        out.append(f'contrast: {k} is {r}:1, below {NEED}:1, and not in tokens/contrast-baseline.json')
    gone = sorted(k for k in listed if k not in found or found[k] >= NEED)
    if gone:
        out.append(f'contrast: {len(gone)} listed pairs now pass or are gone; take them off the list: python3 scripts/contrast.py --record ({", ".join(gone[:5])}{", ..." if len(gone) > 5 else ""})')
    for k in sorted(listed):
        if k in found and found[k] < NEED and found[k] < listed[k] - 0.05:
            out.append(f'contrast: {k} fell from {listed[k]}:1 to {found[k]}:1')
    return out


if __name__ == '__main__':
    resolved = json.loads((ROOT / 'tokens' / 'tokens.resolved.json').read_text())
    found = pairs(resolved)
    failing = {k: r for k, r in sorted(found.items()) if r < NEED}
    if '--record' in sys.argv:
        if BASELINE.exists():
            listed = json.loads(BASELINE.read_text())['pairs']
            added = sorted(k for k in failing if k not in listed)
            if added:
                sys.exit(f'--record only takes pairs off the list; {len(added)} new pairs fail, such as {added[0]}: fix them instead')
        BASELINE.write_text(json.dumps({
            '$description': 'Text pairs below 4.5:1 when the contrast check came in (scripts/contrast.py). The list only shrinks: fix a pair, then run python3 scripts/contrast.py --record.',
            'count': len(failing),
            'pairs': failing,
        }, indent=1) + '\n')
        print(f'{len(failing)} pairs listed')
    else:
        for k, r in sorted(failing.items(), key=lambda kv: kv[1]):
            print(f'{r:5.2f}  {k}')
        print(f'{len(failing)} of {len(found)} pairs below {NEED}:1')
