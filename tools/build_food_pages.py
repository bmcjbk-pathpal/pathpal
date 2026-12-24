#!/usr/bin/env python3
"""Build the food SEO pages from data/lunch.json.

  /food/                         Korean food for first-time visitors (hub)
  /food/lunch-near-<area>/       one page per lunch hub with 3+ picks

Uses the same look as the travel-help guides (tools/build_help_pages.py) and the same
restaurant cards as the itinerary Lunch Stop sections (tools/build_lunch.py).
Only our own curated fields are shown (no Google ratings, hours or review text).
Run from anywhere:  python3 tools/build_food_pages.py
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
import build_lunch as BL  # noqa: E402  (guarded main, safe to import)

# Reuse the guide template (page(), CSS, E) without running the guide build itself.
_src = open(os.path.join(HERE, "build_help_pages.py"), encoding="utf-8").read()
_g = {"__file__": os.path.join(HERE, "build_help_pages.py")}
exec(_src[:_src.index("def fix(")], _g)
page, SITE, E = _g["page"], _g["SITE"], _g["E"]

HUBS = BL.HUBS
MIN_PICKS = 3
SLOTS = list(BL.SLOT_EN)
SLOT_TITLE = {
    "signature": ("⭐", "Local signature", "The dish this area is known for."),
    "solo_quick": ("⚡", "Solo & quick", "Fine for one person, usually done in about 30 minutes."),
    "non_spicy": ("🌿", "Non-spicy & dietary friendly", "Mild dishes, and places with vegetarian or lighter choices."),
    "market_casual": ("🧺", "Market & casual", "Market food, bakeries, cafes and quick snacks."),
}
SLUG = {
    "insadong": "insadong", "mangwon": "mangwon-market", "seongsu": "seongsu",
    "gyeongbokgung": "gyeongbokgung-bukchon", "ikseon": "ikseon-dong-gwangjang-market",
    "hongdae": "hongdae-yeonnam", "itaewon": "itaewon-hannam", "myeongdong": "myeongdong-euljiro",
    "namsan": "namsan-haebangchon", "jamsil": "jamsil-lotte-world", "coex": "coex-gangnam",
    "garosugil": "garosu-gil-sinsa", "yeouido": "yeouido", "seochon": "seochon",
    "haeundae": "haeundae", "gwangalli": "gwangalli", "nampo": "nampo-jagalchi",
    "choryang": "busan-station-choryang", "seomyeon": "seomyeon", "centum": "centum-city",
    "hwangnidan": "hwangnidan-gil-gyeongju", "gyochon": "gyochon-gyeongju",
    "yongsan": "yongsan-national-museum", "eunpyeong": "eunpyeong-hanok-village", "noryangjin": "noryangjin",
    "songdo": "songdo-beach", "cheongsapo": "dalmaji-cheongsapo", "bulguksa": "bulguksa", "gijang": "haedong-yonggungsa-gijang",
    "bomun": "bomun-lake", "gamcheon": "gamcheon-culture-village", "yeongdo": "yeongdo",
}
CITY_ORDER = ["Seoul", "Busan", "Gyeongju"]
CHK_OLD = "Rules and fares can change, so check official signs and staff on site."
CHK_NEW = "Hours, prices and menus change, so check the map before you go."
EXTRA_CSS = BL.CSS + ".lnc .stf span{font-size:17px}.slh{margin:0 0 4px}.sls{margin:0 0 10px;color:var(--mut);font-size:15px}"

APP_CTA = ("Plan my day with lunch included", SITE + "/#/build/1")
REL_PHRASES = ("Korean", "Show-This-Screen Korean Phrases", "Taxi, food, directions and help", "/guides/korean-phrases-for-travelers/")
REL_HELP = ("Help", "Korea Travel Help", "Subway, T-money, airport and emergencies", "/guides/")
REL_FOOD = ("Food", "Korean Food for First-Time Visitors", "Not spicy, eating alone, how to order", "/food/")


def hub_list():
    out = [(hid, h) for hid, h in HUBS.items() if len(h["picks"]) >= MIN_PICKS]
    return sorted(out, key=lambda x: (CITY_ORDER.index(x[1]["city"]) if x[1]["city"] in CITY_ORDER else 9))


def url_of(hid):
    return f"/food/lunch-near-{SLUG.get(hid, hid)}/"


def fix_page(s, slug):
    """Point canonical/og/JSON-LD at /food/... and use the food wording."""
    path = f"/food/{slug}/" if slug else "/food/"
    old = f"{SITE}/guides/{slug}/" if slug else f"{SITE}/guides/"
    for pat in ('<link rel="canonical" href="{}">', '<meta property="og:url" content="{}">', '"mainEntityOfPage": "{}"'):
        assert pat.format(old) in s, pat
        s = s.replace(pat.format(old), pat.format(SITE + path))
    s = s.replace(CHK_OLD, CHK_NEW)
    s = s.replace("</style>", EXTRA_CSS + "</style>", 1)
    s = s.replace('<a href="https://nawagaja.com/guides/">All travel help guides</a>',
                  '<a href="https://nawagaja.com/food/">Korean food guide</a> · <a href="https://nawagaja.com/guides/">All travel help guides</a>')
    return s


def area_cards(city, skip=None):
    return "".join(
        f'<a class="rc" href="{url_of(hid)}"><small>{E(h["city"])}</small><b>Lunch near {E(h["name"][1])}</b>'
        f'<span>{len(h["picks"])} picks by type →</span></a>'
        for hid, h in hub_list() if h["city"] == city and hid != skip)


# ---------- neighbourhood pages ----------
def hood_page(hid, h):
    nm, frm = h["name"][1], h["from"]
    n = len(h["picks"])
    slug = "lunch-near-" + SLUG.get(hid, hid)
    title = f"Where to Eat Near {nm}: Lunch Picks by Type"
    desc = (f"{n} lunch spots, most within about a 10-minute walk of {frm}, sorted by type: local signature dishes, "
            f"quick solo meals, non-spicy choices and market food. Each comes with a show-to-staff Korean phrase.")
    intro = (f"Sightseeing around <b>{E(nm)}</b> and not sure where to eat? These are places mostly within about a 10-minute walk of "
             f"<b>{E(frm)}</b>, sorted by what you need: the local dish, a quick meal on your own, something not spicy, or market food. "
             f"Every card has a Korean line you can show to the staff.")
    secs = []
    for sl in SLOTS:
        ps = [p for p in h["picks"] if p["slot"] == sl]
        if not ps:
            continue
        ic, t, sub = SLOT_TITLE[sl]
        top, more = ps[:3], ps[3:]
        body = f'<p class="sls">{E(sub)}</p><div class="lng">{"".join(BL.card_html(p, h) for p in top)}</div>'
        if more:
            li = "".join(f'<li><a href="{BL.gmaps(p)}" target="_blank" rel="noopener">{E(p["name_en"])}</a> · {E(p["dish_en"])}</li>' for p in more)
            body += f'<details class="lmo"><summary>{len(more)} more {E(t.lower())} options</summary><ul>{li}</ul></details>'
        secs.append((f"{ic} {t}", body))
    secs.append(("How we picked these",
                 "<p>Each place had 4.0 or higher on Google Maps with 100+ reviews when we checked in December 2026. Most are within about a 10-minute walk of "
                 f"{E(frm)}; each card shows the walking time. Opening hours and break times change, so open the map link before you go.</p>"
                 '<p>New to Korean restaurants? Read <a href="/food/">Korean food for first-time visitors</a>: not-spicy dishes, eating alone and how to order.</p>'))
    others = area_cards(h["city"], skip=hid)
    if others:
        secs.append((f"Lunch in other parts of {E(h['city'])}", f'<div class="rec">{others}</div>'))
    faq = [
        (f"Where can I eat alone near {nm}?",
         "Look at the ‘Solo & quick’ picks on this page. Soup, noodle and gimbap places are usually fine for one person. "
         "Korean barbecue and some stews are sized for two or more, so check the note on each card."),
        (f"Is there non-spicy food near {nm}?",
         "Yes. The ‘Non-spicy & dietary friendly’ picks list mild dishes. You can also show “안 맵게 해 주세요” (not spicy, please)."),
    ]
    s = page(slug, title, desc, f"Lunch · {h['city']}", intro, APP_CTA[0], APP_CTA[1], secs, faq,
             [REL_FOOD, REL_PHRASES])
    return slug, fix_page(s, slug)


# ---------- hub page ----------
def hub_page():
    title = "Korean Food for First-Timers: Not Spicy, Eating Alone & Ordering"
    desc = ("A simple guide to eating in Korea on your first trip: dishes that are not spicy, where you can eat alone, "
            "what ‘2 servings minimum’ means, kiosks and table buttons, and lunch picks near Seoul, Busan and Gyeongju sights.")
    intro = ("Eating out in Korea is easy once you know a few habits: the call button on the table, free water and side dishes, "
             "and why some places will not serve one person. Here is what first-time visitors ask most, then lunch picks near the places you will visit.")
    stf = lambda ko, ro, en: f'<li><b lang="ko">{E(ko)}</b> <small>({E(ro)})</small><br>{E(en)}</li>'
    secs = [
        ("Not spicy: safe dishes to order", "<p>Many Korean dishes are red and spicy, but plenty are not. These are usually mild:</p><ul>"
         "<li><b>Bulgogi</b>: sweet soy-marinated beef.</li><li><b>Galbi</b> (soy-marinated): grilled ribs. Ask for the soy version, not the spicy one.</li>"
         "<li><b>Samgyetang</b>: whole small chicken in ginseng soup.</li><li><b>Seolleongtang / gomtang</b>: milky beef-bone soup. You add salt yourself.</li>"
         "<li><b>Dwaeji gukbap</b>: pork and rice soup, a Busan favourite.</li><li><b>Kalguksu</b>: knife-cut noodles in a clear broth.</li>"
         "<li><b>Gimbap</b>, <b>mandu</b> (dumplings) and <b>japchae</b> (glass noodles).</li>"
         "<li><b>Bibimbap</b>: the red sauce (gochujang) is spicy, so add a little at a time.</li></ul>"
         "<p>Usually spicy: tteokbokki, buldak, dakgalbi, jjamppong, kimchi jjigae and most red stews.</p>"
         '<p class="fix"><b>Say:</b> <span lang="ko">안 맵게 해 주세요</span> (an maepge hae juseyo), “not spicy, please”. Side dishes like kimchi will still be spicy.</p>'),
        ("Eating alone in Korea", "<p>Eating alone is common (Koreans call it <i>honbap</i>), but some restaurants are built for groups.</p><ul>"
         "<li><b>“2인분 이상”</b> on a menu means <b>minimum two servings</b>. This is common for Korean barbecue, some stews and hot pots.</li>"
         "<li>Easy places for one: soup and rice (gukbap), noodle shops, gimbap shops, food courts, markets and places with a counter bar.</li>"
         "<li>At lunch time many places offer a one-person set menu (정식, jeongsik).</li></ul>"
         '<p class="fix"><b>Say:</b> <span lang="ko">1명이에요</span> (han myeong-ieyo), “just one person”.</p>'),
        ("How ordering works", "<ul><li><b>Kiosk:</b> many places have a screen at the door. Look for an English button at the top or bottom. Some take cards only.</li>"
         "<li><b>Table tablet:</b> order and pay on the tablet at your table.</li>"
         "<li><b>Call button:</b> a small button on the table calls the staff. You can also say “저기요” (jeogiyo, excuse me).</li>"
         "<li><b>Water and side dishes</b> are usually free. Water is often self-service from a machine or a jug; side dishes can be refilled.</li>"
         "<li><b>Paying:</b> you usually pay at the counter on the way out. There is <b>no tipping</b>.</li>"
         "<li><b>Break time:</b> many restaurants close for a few hours in the afternoon (often around 15:00 to 17:00). Lunch is easiest between 11:30 and 14:00.</li></ul>"),
        ("Vegetarian and other diets", "<p>Vegetarian eating is possible but takes care: many soups use beef, anchovy or fish-sauce broth, and kimchi often contains fish sauce. "
         "Temple food restaurants, bibimbap without meat, and vegan cafes in Seoul are the easiest choices. Our ‘non-spicy & dietary friendly’ picks note vegetarian options where we found them.</p>"
         "<ul>" + stf("고기 빼 주세요", "gogi ppae juseyo", "No meat, please.") + stf("저는 채식주의자예요", "jeoneun chaesikjuuija-yeyo", "I am vegetarian.") +
         stf("견과류 알레르기가 있어요", "gyeongwaryu allereugiga isseoyo", "I have a nut allergy.") + "</ul>"
         '<p>More lines you can show on screen: <a href="/guides/korean-phrases-for-travelers/">Show-this-screen Korean phrases</a>.</p>'),
    ]
    for city in CITY_ORDER:
        cards = area_cards(city)
        if cards:
            secs.append((f"Lunch near the sights: {city}", f'<div class="rec">{cards}</div>'))
    faq = [
        ("Do you tip in Korean restaurants?", "No. Tipping is not expected in Korea. The price on the menu is what you pay."),
        ("Is water free in Korean restaurants?", "Usually yes. Water is often self-service from a dispenser or a jug on the table, and side dishes are free and refillable."),
        ("What does 2인분 mean on a Korean menu?", "It means two servings. ‘2인분 이상’ means you must order at least two servings, which is common for Korean barbecue and hot pots."),
        ("How do I say not spicy in Korean?", "Say or show “안 맵게 해 주세요” (an maepge hae juseyo). Side dishes such as kimchi will still be spicy."),
        ("Can I eat alone at Korean restaurants?", "Yes. Soup, noodle and gimbap places, food courts and markets are easy for one person. Barbecue places often require two servings."),
    ]
    s = page("", title, desc, "Food", intro, APP_CTA[0], APP_CTA[1], secs, faq,
             [REL_PHRASES, REL_HELP])
    return fix_page(s, "")


def main():
    pages = {"": hub_page()}
    for hid, h in hub_list():
        slug, s = hood_page(hid, h)
        pages[slug] = s
    for slug, s in pages.items():
        d = os.path.join(ROOT, "food", slug) if slug else os.path.join(ROOT, "food")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(s)
    print("wrote", len(pages), "food pages")
    return pages


if __name__ == "__main__":
    main()
