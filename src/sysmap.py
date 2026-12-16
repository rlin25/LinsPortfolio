# The printable full map of Sophie's World: every part and connection on one hand-laid sheet.
# Positions are placed by hand (x, y are box centres); lines are drawn between box sides.
import html, math
import sysdata as S

E = lambda s: html.escape(str(s), quote=True)
W, H = 2400, 1260
NW = 220

# zones: (title, x0, y0, x1, y1, kind)
ZONES = [
    ("People", 560, 20, 2380, 135, "z"),
    ("Build side (never ships)", 20, 160, 520, 1240, "z"),
    ("Governance", 36, 200, 504, 820, "s"),
    ("Tests", 36, 850, 504, 1224, "s"),
    ("Her machine", 560, 160, 1600, 1240, "z"),
    ("Her process", 576, 200, 1584, 660, "s"),
    ("Doors and keys (separate programs)", 576, 680, 1584, 830, "s"),
    ("Monitoring (separate programs)", 576, 850, 1584, 1010, "s"),
    ("Stores on her machine", 576, 1030, 1584, 1224, "s"),
    ("The gate's machine", 1640, 160, 1920, 1240, "z"),
    ("Outside services", 1960, 160, 2380, 1240, "z"),
]
P = {
    "custodian": (1080, 82), "people": (2170, 82),
    "rules": (150, 270), "orders": (390, 270), "oracle": (150, 450), "codeseat": (390, 450),
    "ledger": (150, 630), "stubaudit": (390, 630), "attest": (390, 770),
    "suite": (150, 940), "testgate": (390, 940), "soak": (270, 1130),
    "guard": (800, 270), "update": (1360, 270), "faculties": (1080, 420), "platform": (800, 570), "bridge": (1360, 570),
    "keyagent": (720, 760), "lockalert": (980, 760), "door": (1360, 760),
    "ingest": (710, 940), "sensibility": (960, 940), "stopnotice": (1210, 940), "view": (1460, 940),
    "db": (800, 1130), "obs": (1200, 1130),
    "relay": (1780, 760), "enforcer": (1780, 560), "proxy": (1780, 940), "watcher": (1780, 300),
    "matrix": (2170, 300), "alerts": (2170, 450), "outlog": (2170, 600), "model": (2170, 940),
}
DASH = {"flow": "", "store": "9 6", "control": "2 6", "tests": "14 5 3 5"}


def _wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if len(t) > n and cur:
            out.append(cur); cur = w
        else:
            cur = t
    out.append(cur)
    return out


def svg():
    N = {n[0]: n for n in S.N}
    box = {}
    for i, (x, y) in P.items():
        sl = _wrap(N[i][4][0].upper() + N[i][4][1:], 23)
        h = 34 + 18 * len(sl)
        box[i] = (x - NW / 2, y - h / 2, NW, h, sl)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" class="smap" role="img" aria-labelledby="smt">',
         '<title id="smt">Full map of Sophie\'s World: every part and connection</title><defs>']
    for f in DASH:
        o.append(f'<marker id="sm-{f}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="mk-{f}"/></marker>')
    o.append('</defs>')
    for t, x0, y0, x1, y1, k in ZONES:
        o.append(f'<rect class="zone {k}" x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="3"/>')
    zl = ''.join(f'<text class="zt {k}" x="{x0+12}" y="{y0+(24 if k=="z" else 22)}">{E(t)}</text>' for t, x0, y0, x1, y1, k in ZONES)
    # anchors: choose side by direction, spread several lines along one side
    sides = {}
    def side(a, b):
        ax, ay = P[a]; bx, by = P[b]; dx, dy = bx - ax, by - ay
        _, _, w, h, _ = box[a]
        return ('r' if dx > 0 else 'l') if abs(dx) / (w / 2 + 40) > abs(dy) / (h / 2 + 30) else ('b' if dy > 0 else 't')
    for k, (a, b, t, l) in enumerate(S.E):
        for p, q, end in ((a, b, 's'), (b, a, 'd')):
            sides.setdefault((p, side(p, q)), []).append((k, end, q))
    pt = {}
    for (p, s), L in sides.items():
        x, y, w, h, _ = box[p]
        L.sort(key=lambda u: P[u[2]][0] if s in 'tb' else P[u[2]][1])
        for j, (k, end, q) in enumerate(L):
            f = (j + 1) / (len(L) + 1)
            pt[(k, end)] = ((x + 12 + f * (w - 24), y + (h if s == 'b' else 0)) if s in 'tb' else (x + (w if s == 'r' else 0), y + 8 + f * (h - 16)), s)
    o.append('<g class="edges">')
    for k, (a, b, t, l) in enumerate(S.E):
        (x1, y1), s1 = pt[(k, 's')]; (x2, y2), s2 = pt[(k, 'd')]
        def ctl(x, y, s, d):
            return {'r': (x + d, y), 'l': (x - d, y), 'b': (x, y + d), 't': (x, y - d)}[s]
        d = max(40, math.hypot(x2 - x1, y2 - y1) * .38)
        c1 = ctl(x1, y1, s1, d); c2 = ctl(x2, y2, s2, d)
        fam = S.TYPES[t][0]
        ttl = f'{S.N[[n[0] for n in S.N].index(a)][3]} {S.TYPES[t][1]} {S.N[[n[0] for n in S.N].index(b)][3]}' + (f': {l}' if l else '')
        o.append(f'<path class="e {fam}" d="M{x1:.1f},{y1:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {x2:.1f},{y2:.1f}" marker-end="url(#sm-{fam})"><title>{E(ttl)}</title></path>')
    o.append('</g>' + zl + '<g class="nodes">')
    for i, (x, y, w, h, sl) in box.items():
        o.append(f'<a href="sophiesworld.html#system/{i}" class="nd" data-id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2"/>'
                 f'<text x="{x+12}" y="{y+23}" class="nm">{E(N[i][3])}</text>'
                 + ''.join(f'<text x="{x+12}" y="{y+42+18*j}" class="sh">{E(s)}</text>' for j, s in enumerate(sl)) + '</a>')
    o.append('</g></svg>')
    return ''.join(o)


CSS = '''
.smap{display:block;font-family:Inter,system-ui,sans-serif}
.smap .zone{fill:none;stroke:var(--line);stroke-width:1.5}
.smap .zone.s{stroke-dasharray:5 5;stroke-width:1}
.smap .zt{font-weight:700;font-size:17px;fill:var(--ink);paint-order:stroke;stroke:var(--nbg);stroke-width:6px;stroke-linejoin:round}
.smap .zt.s{font-weight:600;font-size:14px;fill:var(--mute)}
.smap .nd rect{fill:var(--nbg);stroke:var(--a);stroke-width:1.6}
.smap .nd:hover rect,.smap .nd:focus rect{fill:var(--soft);stroke-width:2.5}
.smap .nm{font-weight:700;font-size:15px;fill:var(--ink)}
.smap .sh{font-size:14px;fill:var(--mute)}
.smap .e{fill:none;stroke-width:1.8}
.smap .e.flow{stroke:var(--e-flow)} .smap .e.store{stroke:var(--e-store);stroke-dasharray:9 6}
.smap .e.control{stroke:var(--e-control);stroke-dasharray:2 6;stroke-linecap:round;stroke-width:2.4} .smap .e.tests{stroke:var(--e-tests);stroke-dasharray:14 5 3 5}
.smap .e:hover{stroke-width:4}
.smap .mk-flow{fill:var(--e-flow)} .smap .mk-store{fill:var(--e-store)} .smap .mk-control{fill:var(--e-control)} .smap .mk-tests{fill:var(--e-tests)}
'''


LIGHT = {'--ink': '#16222a', '--mute': '#43535b', '--line': '#b9d3d4', '--nbg': '#ffffff', '--soft': '#eef5f5', '--a': '#0b5d63',
         '--e-flow': '#0b5d63', '--e-store': '#8a4b08', '--e-control': '#6a3d9a', '--e-tests': '#a3123a'}


def standalone():
    """A self-contained SVG file (light colours, white ground, legend and stamp) for download or print."""
    css = CSS
    for k, v in LIGHT.items():
        css = css.replace(f'var({k})', v)
    s = svg().replace(f'viewBox="0 0 {W} {H}"', f'viewBox="0 0 {W} {H+90}"').replace(f'height="{H}"', f'height="{H+90}"')
    leg, x = [], 20
    for fam, lab in S.FAMILIES:
        leg.append(f'<line class="e {fam}" x1="{x}" y1="{H+40}" x2="{x+50}" y2="{H+40}" marker-end="url(#sm-{fam})"/><text class="sh" x="{x+60}" y="{H+45}">{E(lab)}</text>')
        x += 80 + 8.2 * len(lab)
    leg.append(f'<text class="sh" x="{x}" y="{H+45}">Arrows point from the part that acts.</text>')
    leg.append(f'<text class="sh" x="{W-20}" y="{H+45}" text-anchor="end">Sophie\'s World, full map {E(S.STAMP)} · richardslin.com</text>')
    s = s.replace('</svg>', '<g>' + ''.join(leg) + '</g></svg>')
    head = f'<?xml version="1.0" encoding="UTF-8"?>\n'
    return head + s.replace('<defs>', f'<style>{css} .smap{{background:#fff}}</style><rect width="100%" height="100%" fill="#fff"/><defs>', 1)


def tipdata():
    import json
    return json.dumps({n[0]: [n[3], n[4][0].upper() + n[4][1:], list(n[5])] for n in S.N}, ensure_ascii=False).replace('</', '<\\/')
