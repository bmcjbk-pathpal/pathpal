#!/usr/bin/env python3
"""Turn curated candidate tables (cur/<hub>.py, kept outside the repo) into data/lunch.json."""
import json, math, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CUR = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path('/home/claude/cur')
HUBS = json.loads((ROOT / 'data/hubs.json').read_text(encoding='utf-8'))
# Korean names we could not confirm: shown without the Korean label, Naver search uses the English name
UNSURE_KO = {'비건인사', '마루자연식김밥', '정미소'}
VERIFIED = {  # hand-checked extra facts from public sources (not Google)
 'ChIJBXBbv8KifDURu3CVFSwMyjg': {'hours': 'Mon–Fri 11:30–15:00, 16:00–20:00 · Sat–Sun 11:30–20:00', 'src': 'Michelin Guide; NOL World'},
 'ChIJa6pUz8KifDURf0LtmgnayGA': {'hours': 'Mon–Sat 11:30–14:30 · closed Sun', 'closed': [0], 'src': 'Hot Siksin 2025–26'},
 'ChIJt4WapMKifDURgV9gLJdAat0': {'hours': '10:00–21:00 · open every day', 'src': 'Korea Trip Tips (KTO data)'},
}
out = {'_spec': 'Nawagaja lunch-stop standard. Selected with Google Maps (4.0+ and 100+ reviews, ~10 min walk) on 2026-12-16; Google ratings/hours/coordinates are not stored, only place_id.', 'hubs': {}}
for hid, h in HUBS.items():
    f = CUR / f'{hid}.py'
    if not f.exists():
        continue
    ns = {}
    exec(f.read_text(encoding='utf-8'), ns)
    picks = []
    for (slot, pid, en, ko, dish, show, spice, solo, price, tags, dist, badge, note) in ns['P']:
        mins = max(1, math.ceil(dist * 1.3 * 1000 / 75))
        d = {'slot': slot, 'pid': pid, 'name_en': en, 'name_ko': ko or '', 'ko_ok': bool(ko) and ko not in UNSURE_KO,
             'dish_en': dish, 'show_to_staff_ko': show, 'spice_level': spice, 'solo_friendly': solo,
             'price_range': price, 'tags': tags, 'walk_from_route': f'About {mins} min walk from {h["from"]}',
             'badge': badge, 'note': note, 'order_method': None}
        d.update(VERIFIED.get(pid, {}))
        picks.append(d)
    out['hubs'][hid] = dict(h, picks=picks)
(ROOT / 'data/lunch.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print({k: len(v['picks']) for k, v in out['hubs'].items()})
