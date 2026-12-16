#!/usr/bin/env python3
"""Build lunch-stop data into index.html and itinerary pages.

Single source: data/lunch.json. Run from the repo root:
    python3 tools/build_lunch.py
It rewrites only the parts between LUNCH markers, so it can run again safely.
"""
import json, re, html, urllib.parse, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'data/lunch.json').read_text(encoding='utf-8'))
HUBS = DATA['hubs']

SLOT_EN = {'signature': 'Local Signature', 'solo_quick': 'Solo & Quick',
           'non_spicy': 'Non-Spicy / Dietary Friendly', 'market_casual': 'Market / Casual'}
SLOT_ICON = {'signature': '⭐', 'solo_quick': '⚡', 'non_spicy': '🌿', 'market_casual': '🧺'}


def gmaps(p):
    q = p['name_ko'] + (' ' + p['addr_ko'] if p.get('addr_ko') else '')
    return 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q)


def nmaps(p):
    return 'https://map.naver.com/p/search/' + urllib.parse.quote(p['name_ko'])


# ---------- 1. app data (index.html) ----------
def app_data():
    out = {}
    for hid, h in HUBS.items():
        out[hid] = {'city': h['city'], 'll': h['ll'], 'r': h['r_km'], 'name': h['name'],
                    'picks': [dict(p, g=gmaps(p), nv=nmaps(p)) for p in h['picks']]}
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))


def build_index():
    f = ROOT / 'index.html'
    s = f.read_text(encoding='utf-8')
    a, b = '/*LUNCH-DATA*/', '/*LUNCH-DATA-END*/'
    i, j = s.index(a), s.index(b)
    s = s[:i + len(a)] + 'const LUNCH=' + app_data() + ';' + s[j:]
    f.write_text(s, encoding='utf-8')


# ---------- 2. itinerary pages ----------
CSS = ('.lun{margin:14px 0 4px;padding:14px;border:1.5px solid #e4e2dc;border-radius:18px;background:#fffdf7}'
       '.lun h3{margin:0 0 2px;font-size:18px}.lun>p{margin:0 0 10px;color:#5b6470;font-size:14px}'
       '.lng{display:grid;gap:10px}@media(min-width:760px){.lng{grid-template-columns:1fr 1fr}}'
       '.lnc{background:#fff;border:1px solid #e4e2dc;border-radius:14px;padding:12px 14px}'
       '.lnc .sl{font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#8a5a00}'
       '.lnc b{display:block;font-size:16px;margin:2px 0}.lnc .ko{color:#5b6470;font-size:14px;font-weight:600}'
       '.lnc ul{list-style:none;padding:0;margin:8px 0;font-size:14px;line-height:1.5}'
       '.lnc .warn{color:#b42318}.lnc .stf{background:#f3f1ea;border-radius:10px;padding:8px 10px;font-size:15px;margin:6px 0;word-break:keep-all}'
       '.lnc .mp a{display:inline-block;margin:4px 8px 0 0;font-size:14px;font-weight:700}')


def card_html(p):
    e = html.escape
    price = e(p['price_range']) if p.get('price_range') else 'Check on site'
    order = e(p['order_method']) if p.get('order_method') else 'Check on site'
    solo = ('<li>👤 Solo friendly: Yes' + (' · ' + e(p['solo_note']) if p.get('solo_note') else '') + '</li>'
            if p['solo_friendly'] else
            '<li class="warn">⚠️ Not for solo diners: ' + e(p.get('solo_note') or 'minimum 2 servings') + '</li>')
    rows = [
        f'<li>🚶 {e(p["walk_from_route"])}</li>',
        f'<li>💰 {price} per person</li>', solo,
        f'<li>🌶️ Spice: {e(p["spice_level"])}</li>',
        f'<li>🧾 How to order: {order}</li>',
    ]
    if p.get('hours'):
        rows.append(f'<li>🕒 {e(p["hours"])}</li>')
    if p.get('note'):
        rows.append(f'<li>ℹ️ {e(p["note"])}</li>')
    return (f'<div class="lnc"><div class="sl">{SLOT_ICON[p["slot"]]} {SLOT_EN[p["slot"]]}</div>'
            f'<b>{e(p["name_en"])} <span class="ko" lang="ko">{e(p["name_ko"])}</span></b>'
            f'<div>{e(p["dish_en"])}</div><ul>{"".join(rows)}</ul>'
            f'<div class="stf">Show to staff: <span lang="ko"><b style="display:inline">{e(p["show_to_staff_ko"])}</b></span></div>'
            f'<div class="mp"><a href="{gmaps(p)}" target="_blank" rel="noopener">Google Maps ↗</a>'
            f'<a href="{nmaps(p)}" target="_blank" rel="noopener">Naver Map ↗</a></div></div>')


def section_html(hid, day):
    h = HUBS[hid]
    cards = ''.join(card_html(p) for p in h['picks'])
    return (f'<section class="lun" id="lunch-{hid}"><h3>🍜 Day {day} Lunch Stop: {html.escape(h["name"][1])}</h3>'
            f'<p>Four picks for 12:00–14:00, one of each kind. Hours and prices change, so check before you go.</p>'
            f'<div class="lng">{cards}</div></section>')


def build_pages():
    pages = {}
    for hid, h in HUBS.items():
        for ref in h.get('pages', []):
            slug, day = ref.split(':')
            pages.setdefault(slug, []).append((int(day), hid))
    for slug, items in pages.items():
        f = ROOT / 'itinerary' / slug / 'index.html'
        s = f.read_text(encoding='utf-8')
        if '.lun{' not in s:
            s = s.replace('</style>', CSS + '</style>', 1)
        for day, hid in items:
            m = f'<!--LUNCH:{day}-->'
            e = f'<!--/LUNCH:{day}-->'
            if m not in s:
                raise SystemExit(f'marker {m} missing in {slug}')
            i, j = s.index(m), s.index(e)
            s = s[:i + len(m)] + section_html(hid, day) + s[j:]
        f.write_text(s, encoding='utf-8')
        print('page', slug, [d for d, _ in items])


if __name__ == '__main__':
    build_index()
    build_pages()
    print('ok')
