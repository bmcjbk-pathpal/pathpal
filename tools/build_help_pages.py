#!/usr/bin/env python3
"""Build the 'Korea travel help' SEO pages (guides/<slug>/index.html + guides/index.html).

Facts were checked in December 2026 against official sources (Seoul City transport
pages, Seoul Metro / mediahub.seoul.go.kr, korea.kr, Korea Tourism Organization 1330,
lost112.go.kr). Re-check numbers (fares, hours) before changing them.
Run:  python3 tools/build_help_pages.py
"""
import json, os, html

SITE = "https://nawagaja.com"
CHECKED = "Checked December 2026"
ROOT = os.path.join(os.path.dirname(__file__), "..")

CSS = """:root{--bg:#f3f2ee;--ink:#1c2a2b;--mut:#5f6b6c;--line:#e4e2dc;--pill:#15181e;color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 'Noto Sans KR',-apple-system,'Segoe UI',Roboto,sans-serif;-webkit-text-size-adjust:100%}
a{color:inherit}
.nav{position:sticky;top:0;z-index:5;background:#fff;height:63px;padding:10px max(20px,env(safe-area-inset-left,0px));display:flex;align-items:center;gap:12px}
.logo{font:800 22px 'Plus Jakarta Sans','Noto Sans KR',sans-serif;letter-spacing:-.04em;text-decoration:none;display:flex;align-items:center;gap:8px;color:var(--ink)}
.mk2{display:inline-block;width:28px;height:28px;background:url(/favicon.svg) center/contain no-repeat;border-radius:7px;vertical-align:middle}
.sp{flex:1}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:var(--pill);color:#fff;text-decoration:none;border-radius:999px;padding:12px 22px;font:700 15px/1.2 inherit;border:0;cursor:pointer}
.pill.sm{padding:9px 16px;font-size:14px}
main{max-width:720px;margin:0 auto;padding:16px max(16px,env(safe-area-inset-left,0px)) 48px}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;margin:0 0 14px}
.hero h1{font-size:27px;line-height:1.25;margin:0 0 10px;letter-spacing:-.02em}
.hero p{margin:0 0 16px;color:var(--mut)}
.kick{font-size:13px;font-weight:700;color:var(--mut);margin:0 0 6px}
.chk{font-size:13px;color:var(--mut);margin:-6px 0 14px}
h2{font-size:21px;line-height:1.3;margin:0 0 10px;letter-spacing:-.01em}
h3{font-size:17px;margin:16px 0 4px}
p{margin:0 0 12px}ul,ol{margin:0 0 12px;padding-left:22px}li{margin:0 0 6px}
.fix{background:#eef7ef;border-radius:14px;padding:12px 14px;margin:8px 0 4px}.fix b:first-child{color:#13612b}
.tw{overflow-x:auto;margin:0 0 12px}table{border-collapse:collapse;width:100%;min-width:480px;font-size:15px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font-weight:700;background:#faf9f6}
details{border-top:1px solid var(--line);padding:12px 0}details:first-of-type{border-top:0}summary{font-weight:700;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px}summary::after{content:'+';font-weight:400;color:var(--mut)}details[open] summary::after{content:'–'}details p{margin:8px 0 0;color:var(--mut)}
.note{font-size:14px;color:var(--mut);background:#faf9f6;border-radius:14px;padding:12px 14px}
.cta{text-align:center}.cta p{color:var(--mut)}
.rec{display:grid;gap:10px;margin:6px 0 12px}@media(min-width:700px){.rec{grid-template-columns:repeat(2,1fr)}}.rc{display:block;text-decoration:none;color:inherit;border:1.5px solid #e4e2dc;border-radius:16px;padding:14px 16px;background:#fff}.rc:hover{border-color:#15181e}.rc small{display:block;font-size:12px;color:#6b7280;font-weight:700;text-transform:uppercase;letter-spacing:.04em}.rc b{display:block;font-size:17px;margin:4px 0}.rc span{font-size:14px;color:#4b5563}
.ph{display:grid;gap:10px;margin:8px 0 6px}@media(min-width:700px){.ph{grid-template-columns:repeat(2,1fr)}}
.pc{display:block;width:100%;text-align:left;border:1.5px solid var(--line);border-radius:16px;background:#fff;padding:14px 16px;cursor:pointer;font:inherit;color:inherit}
.pc:hover{border-color:#15181e}.pc .ko{display:block;font-size:22px;font-weight:700;line-height:1.35;color:#111}.pc .ro{display:block;font-size:13.5px;color:var(--mut);margin-top:4px}.pc .en{display:block;font-size:15px;margin-top:6px}
.big{position:fixed;inset:0;z-index:50;background:#fff;display:none;flex-direction:column;align-items:center;justify-content:center;padding:24px;text-align:center}
.big.on{display:flex}.big .ko{font-size:clamp(34px,9vw,64px);font-weight:800;line-height:1.3;color:#111;word-break:keep-all}.big .en{font-size:17px;color:var(--mut);margin-top:18px}.big button{margin-top:28px}
footer{max-width:720px;margin:0 auto;padding:4px max(16px,env(safe-area-inset-left,0px)) 40px;font-size:12.5px;color:var(--mut)}footer b{color:var(--ink)}
@media (max-width:480px){.hero h1{font-size:24px}.card{padding:16px}}"""

E = html.escape


def page(slug, title, desc, kicker, intro, cta_label, cta_href, sections, faq, related, extra_body="", howto=None):
    url = f"{SITE}/guides/{slug}/" if slug else f"{SITE}/guides/"
    ld = []
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if howto:
        ld.append({"@context": "https://schema.org", "@type": "HowTo", "name": howto[0], "step": [
            {"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(howto[1])]})
    ld.append({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
               "dateModified": "2026-12-20", "author": {"@type": "Organization", "name": "Nawagaja", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "Nawagaja", "url": SITE + "/"}, "mainEntityOfPage": url})
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    secs = "".join(f'<section class="card"><h2>{E(h)}</h2>{body}</section>' for h, body in sections)
    faq_html = ""
    if faq:
        faq_html = '<section class="card"><h2>Frequently asked questions</h2>' + "".join(
            f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq) + "</section>"
    rel = ""
    if related:
        rel = '<section class="card"><h2>More help for your trip</h2><div class="rec">' + "".join(
            f'<a class="rc" href="{h}"><small>{E(k)}</small><b>{E(t)}</b><span>{E(s)} →</span></a>' for k, t, s, h in related) + "</div></section>"
    cta = ""
    if cta_label:
        cta = f'<section class="card cta"><h2>Follow it step by step</h2><p>Photo directions, the right exit and walking routes, all in one place. No sign-up needed.</p><a class="pill" href="{cta_href}">{E(cta_label)} →</a></section>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Nawagaja">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/tour-k1.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@800&family=Noto+Sans+KR:wght@400;500;700;800&display=swap" rel="stylesheet">
{ld_html}
<style>{CSS}</style>
</head>
<body>
<header class="nav"><a class="logo" href="{SITE}/"><span class="mk2"></span>Nawagaja</a><span class="sp"></span><a class="pill sm" href="{SITE}/">Open app</a></header>
<main>
<section class="card hero"><p class="kick">{E(kicker)}</p><h1>{E(title)}</h1><p class="chk">{CHECKED} · Rules and fares can change, so check official signs and staff on site.</p><p>{intro}</p>{f'<a class="pill" href="{cta_href}">{E(cta_label)} →</a>' if cta_label else ''}</section>
{secs}
{faq_html}
{cta}
{rel}
</main>
<footer><b>Nawagaja</b> · Step-by-step help for your first trip to Korea. Hours, fares and rules may change; check official sources before you go. <a href="{SITE}/guides/">All travel help guides</a> · <a href="{SITE}/">nawagaja.com</a></footer>
{extra_body}
</body>
</html>
"""


def fix(t):
    return f'<p class="fix"><b>Fix:</b> {t}</p>'


# ---------- shared related cards ----------
R = {
    "subway": ("Subway", "Seoul Subway Mistakes to Avoid", "Wrong gate, wrong exit, low balance", "/guides/seoul-subway-mistakes/"),
    "wrong": ("Subway", "Took the Wrong Train in Seoul?", "How to turn around without paying twice", "/guides/wrong-subway-direction-seoul/"),
    "last": ("Late night", "Missed the Last Train in Seoul?", "Night buses, taxis and late-night fares", "/guides/missed-last-train-seoul/"),
    "tmoney": ("Transit card", "T-money Card Not Working?", "Common gate errors and quick fixes", "/guides/tmoney-not-working/"),
    "airport": ("Airport", "Incheon Airport Arrival Mistakes", "AREX Express vs All-Stop, T-money, late arrivals", "/guides/incheon-airport-arrival-mistakes/"),
    "help": ("Emergency", "Lost or in Trouble in Korea?", "1330, 112, 119 and lost and found", "/guides/korea-travel-help-numbers/"),
    "phrases": ("Korean", "Show-This-Screen Korean Phrases", "Taxi, food, directions and help", "/guides/korean-phrases-for-travelers/"),
    "buy": ("Transit card", "Where to Buy a T-money Card", "Buy, top up and refund", "/guides/how-to-buy-tmoney-card-korea/"),
    "t1": ("Airport", "Incheon Airport T1 to Seoul", "Photo directions from arrivals to the train", "/guides/incheon-airport-t1-to-seoul/"),
    "tips": ("In the app", "Local Transit Tips", "T-money, Naver Map, taxis and rush hours", "/#/tips"),
    "food": ("Food", "Korean Food for First-Time Visitors", "Not spicy, eating alone, lunch near the sights", "/food/"),
}
APP = SITE + "/"
APP_DIR = SITE + "/#/guides"

REENTRY = ("On most Seoul subway lines you are <b>not charged again</b> if you tap out and re-enter "
           "<b>at the same station, through the same line's gates, within a few minutes</b> (5 to 15 minutes depending on the line). "
           "It works once per trip and only with a T-money or other transit card, not a single-journey ticket. "
           "If a gate charges you anyway, press the call button or show the station staff.")

pages = {}

# 1 ---------------------------------------------------------------
pages["seoul-subway-mistakes"] = page(
    "seoul-subway-mistakes",
    "Seoul Subway Mistakes First-Time Visitors Make (and How to Avoid Them)",
    "Wrong-direction gate, wrong exit, a card that won't open the gate: the most common Seoul subway mistakes and the quick fix for each.",
    "Subway guide",
    "The Seoul subway is fast, clean and signed in English, but a few small things catch almost every first-time visitor. Here is what goes wrong most often and exactly what to do about it.",
    "See photo directions", APP_DIR,
    [
        ("1. Going through the gate for the wrong direction",
         "<p>At many stations each direction has its own set of gates. The sign above the gates shows the <b>next station</b> and the <b>last station of the line</b>. Check that the next station is the one you want before you tap in.</p>"
         + fix("Tap out and go straight to the gates on the other side. " + REENTRY)),
        ("2. Riding the right line in the wrong direction",
         "<p>You notice two stops later that the station names are going the wrong way.</p>"
         + fix("Get off at the next station. At island platforms (one platform between both tracks) just walk across. At other stations go up to the gate level: many stations let you reach the other platform without tapping out. If you have to tap out, re-enter at that same station right away. Tapping out and re-entering at a different station is charged as a new trip.")),
        ("3. Taking an express train that skips your stop",
         "<p>Line 9 and Line 1 run <b>express trains</b> that skip smaller stations. The platform screen shows 급행 (express) or 일반 (local), usually with the English word next to it.</p>"
         + fix("Check the route map at the platform: express stops are marked. If your station isn't one of them, wait for the local train.")),
        ("4. Leaving by the wrong exit",
         "<p>Big stations have ten or more exits, and they can come up on different sides of a wide road. Coming out of the wrong one can add a 10-minute walk.</p>"
         + fix("Find your exit number before you leave the gates, then follow the yellow exit signs with that number. Every Nawagaja route tells you which exit to use.")),
        ("5. Tapping your whole wallet on the reader",
         "<p>If the reader sees two cards at once (a T-money card and a credit card, or two transit cards), the gate shows an error and stays closed.</p>"
         + fix("Take the card out, or keep only one transit card against the reader. On phones, keep only one transit card or app set for contactless payment.")),
        ("6. Not enough balance to get out",
         "<p>The fare is taken when you tap out, so a low balance can stop you at the exit gate.</p>"
         + fix("Look for the <b>fare adjustment machine</b> (교통카드 정산기) next to the gates on the inside. Top up the missing amount in cash, then tap out. Don't jump the gate.")),
        ("7. Tapping a different gate after an error",
         "<p>When a gate beeps red, most people try the next gate. The gates aren't linked, so this often makes it worse.</p>"
         + fix("Read the message on the small screen, then try the same reader again. If it still fails, press the call button on the wide gate and staff will help.")),
        ("8. Big luggage at rush hour",
         "<p>Trains are packed roughly <b>7–9 a.m. and 6–8 p.m.</b> on weekdays. A large suitcase is hard to get on and off with.</p>"
         + fix("Travel outside rush hour if you can, use the cars at the ends of the train, or take a taxi from the station with heavy bags.")),
        ("9. Missing the last train",
         "<p>Trains stop running around midnight, and the exact time depends on the line and direction.</p>"
         + fix("Check the last train in Naver Map or Kakao Map before you go out for the night. If you miss it, see our <a href=\"/guides/missed-last-train-seoul/\">late-night guide</a>.")),
        ("Small manners that help",
         "<ul><li>Seats at the ends of each car are for older people, people with disabilities and pregnant passengers. Pink seats are kept for pregnant passengers.</li><li>Keep your voice and phone volume low.</li><li>Let people get off before you get on.</li></ul>"),
    ],
    [
        ("Do I need to tap out when I leave the Seoul subway?", "Yes. Tap your card when you enter and again when you exit. The fare is worked out from both taps, and the exit gate will not open without the second tap."),
        ("I went through the wrong gate. Do I have to pay again?", "Usually not. On most Seoul lines, if you tap out and re-enter at the same station through the same line's gates within a few minutes (5 to 15 minutes depending on the line), you are not charged again. It works once per trip and only with a transit card."),
        ("Can I use Google Maps for the Seoul subway?", "Google Maps shows subway routes, but walking directions in Korea are limited. Naver Map and Kakao Map are more accurate and both have English menus."),
        ("What does 급행 mean on the platform screen?", "급행 means express. Express trains on lines such as Line 9 skip some stations. 일반 means a local train that stops everywhere."),
    ],
    [R["wrong"], R["tmoney"], R["last"], R["phrases"]],
)

# 2 ---------------------------------------------------------------
pages["missed-last-train-seoul"] = page(
    "missed-last-train-seoul",
    "Missed the Last Train in Seoul? What to Do (Night Buses, Taxis & Costs)",
    "Seoul subway trains stop around midnight. Your options: Owl night buses (N buses, 2,500 KRW), the new Bandeuli 01 night bus through Gangnam, Myeongdong and Hongdae, or a taxi with the late-night surcharge.",
    "Late-night guide",
    "Don't panic. Seoul has night buses and plenty of taxis. Here is what each option costs and how to choose.",
    "Open the app", APP,
    [
        ("When does the subway stop?",
         "<p>Most lines run their last trains <b>around midnight</b>. The exact time depends on the line, the direction and the station, and some services end earlier on weekends and holidays.</p>"
         + fix("Before a night out, search your route in Naver Map or Kakao Map and note the last train time. Set a phone alarm 30 minutes before it.")),
        ("Option 1: Owl night buses (N buses)",
         "<p>Seoul runs late-night city buses called <b>Owl buses</b>. Their numbers start with <b>N</b> (for example N13, N26, N61).</p>"
         "<ul><li><b>Hours:</b> within roughly 11 p.m. to 6 a.m.; each route has its own first and last bus.</li><li><b>Fare:</b> 2,500 KRW with a transit card.</li><li><b>Frequency:</b> about every 10 to 40 minutes depending on the route.</li></ul>"
         + fix("In Naver Map or Kakao Map, set the departure time to now: routes using N buses appear automatically.")),
        ("Option 2: Bandeuli 01 night bus (new in November 2026)",
         "<p>Since 27 November 2026 Seoul runs a late-night bus aimed at visitors, <b>Bandeuli 01</b> (반딧불이01, \"Firefly bus\").</p>"
         "<ul><li><b>Route:</b> Gangnam Station → Banpo Hangang Park → Seoul Station → Myeongdong → DDP → Gwanghwamun → Hongik Univ. Station.</li><li><b>Hours:</b> about 11:20 p.m. to 2:10 a.m., every 20 to 30 minutes.</li><li><b>Fare:</b> 3,000 KRW.</li></ul>"
         "<p class=\"note\">This is a new route, so check the latest timetable in a map app before you rely on it.</p>"),
        ("Option 3: Take a taxi",
         "<p>Taxis are easy to find in busy areas, but fares go up at night in Seoul (regular mid-size taxis):</p>"
         "<div class=\"tw\"><table><thead><tr><th>Time</th><th>Surcharge</th><th>Base fare (first 1.6 km)</th></tr></thead><tbody>"
         "<tr><td>4 a.m. – 10 p.m.</td><td>none</td><td>4,800 KRW</td></tr>"
         "<tr><td>10–11 p.m. and 2–4 a.m.</td><td>+20%</td><td>5,800 KRW</td></tr>"
         "<tr><td>11 p.m. – 2 a.m.</td><td>+40%</td><td>6,700 KRW</td></tr></tbody></table></div>"
         "<ul><li>Leaving Seoul adds an out-of-city surcharge.</li><li>Kakao T and Uber let you see the pickup on a map and pay by card, which helps if you don't speak Korean.</li><li>Show the driver your destination in Korean: Nawagaja's <a href=\"" + SITE + "/\">Taxi card</a> or our <a href=\"/guides/korean-phrases-for-travelers/\">phrase page</a>.</li></ul>"),
        ("Option 4: Wait for the first train",
         "<p>First trains start around 5:30 a.m. Convenience stores and many cafés in busy areas stay open all night, and some saunas (jjimjilbang) are open 24 hours.</p>"),
    ],
    [
        ("What time is the last subway in Seoul?", "Around midnight on most lines, but it differs by line, direction and station, and can be earlier on weekends and holidays. Check the last train in Naver Map or Kakao Map for your exact route."),
        ("How much is a night bus in Seoul?", "Owl night buses (numbers starting with N) cost 2,500 KRW with a transit card. The Bandeuli 01 night bus costs 3,000 KRW."),
        ("How much more are taxis at night in Seoul?", "From 10 to 11 p.m. and 2 to 4 a.m. there is a 20% surcharge, and from 11 p.m. to 2 a.m. it is 40%. The base fare for a regular taxi goes from 4,800 KRW to 5,800 KRW or 6,700 KRW."),
        ("Which apps can I use to call a taxi in Korea?", "Kakao T and Uber both work in Seoul and let you pay by card. They also show the driver where you are, so you don't need to explain in Korean."),
    ],
    [R["subway"], R["phrases"], R["help"], R["wrong"]],
)

# 3 ---------------------------------------------------------------
pages["wrong-subway-direction-seoul"] = page(
    "wrong-subway-direction-seoul",
    "Took the Wrong Train in Seoul? How to Turn Around Without Paying Twice",
    "Wrong direction, missed your stop or on an express that skips it? Here is how to fix it on the Seoul subway, and when re-entering is free.",
    "Subway guide",
    "It happens to everyone, locals included. In most cases you can turn around in a couple of minutes without paying again.",
    "See photo directions", APP_DIR,
    [
        ("You're going the wrong way",
         "<ol><li>Get off at the next station.</li><li>If the platform sits between both tracks (an island platform), just walk to the other side.</li><li>If not, go up to the gate level. At many stations you can reach the other platform without tapping out.</li><li>If you must tap out, re-enter at <b>that same station</b> straight away.</li></ol>"
         + fix(REENTRY)),
        ("You tapped in on the wrong side",
         "<p>Some stations have separate gates for each direction.</p>" + fix("Tap out at once and walk to the gates for the other direction. Re-entering at the same station within a few minutes is normally free.")),
        ("You missed your stop",
         "<p>Same fix: get off at the next station and take the train back one stop. If you have to go out and back in, do it at the same station quickly.</p>"),
        ("Your train skipped your station",
         "<p>You may be on an <b>express</b> (급행). Get off at the next express stop and take a local train (일반) back.</p>"),
        ("You changed to the wrong line at a transfer station",
         "<p>Walk back along the transfer signs. Most transfers happen inside the gates; at a few stations you tap a transfer gate on the way, which is normal and is not a new fare.</p>"
         "<p class=\"note\">The free re-entry rule only covers the <b>same station and the same line</b>. Going out through one line's gates and in through another line's gates is charged.</p>"),
        ("From the airport: Express vs All-Stop",
         "<p>The AREX <b>Express</b> goes non-stop to Seoul Station only. If you wanted Hongdae (Hongik Univ.) or Gimpo Airport, you need the <b>All-Stop</b> train. See <a href=\"/guides/incheon-airport-arrival-mistakes/\">airport arrival mistakes</a>.</p>"),
    ],
    [
        ("Is it free to re-enter the Seoul subway if I went the wrong way?", "Usually yes, once per trip, if you tap out and re-enter at the same station through the same line's gates within a few minutes (5 to 15 minutes depending on the line). It only works with a transit card such as T-money, not a single-journey ticket."),
        ("What if I tap out at a different station?", "Re-entering at a different station counts as a new trip and you pay the base fare again."),
        ("How do I know which direction a train is going?", "Signs above the gates and on the platform show the next station and the last station of the line. Check that the next station is the one you want."),
    ],
    [R["subway"], R["tmoney"], R["airport"], R["help"]],
    howto=("How to fix taking the wrong direction on the Seoul subway", [
        ("Get off", "Get off at the next station."),
        ("Cross over", "Walk to the other side of an island platform, or go up to the gate level to reach the other platform."),
        ("Re-enter at the same station", "If you have to tap out, re-enter at the same station through the same line's gates within a few minutes so you are not charged again."),
    ]),
)

# 4 ---------------------------------------------------------------
pages["tmoney-not-working"] = page(
    "tmoney-not-working",
    "T-money Card Not Working? Common Gate Errors and Quick Fixes",
    "Gate beeping red? Low balance, two cards at once, already tapped out, phone not reading: the most common T-money problems at Korean subway and bus gates and how to fix each one.",
    "Transit card guide",
    "A red light at the gate is almost always one of a few simple problems. Work down this list.",
    "Open the app", APP,
    [
        ("Not enough balance",
         "<p>The screen shows a low or negative balance and the gate stays shut.</p>"
         + fix("Going in: top up at a charging machine or convenience store first. Going out: use the <b>fare adjustment machine</b> (교통카드 정산기) inside the gates to add the missing amount, then tap out.")),
        ("Two cards at once",
         "<p>The reader sees your T-money card plus another card in the same wallet or phone case.</p>"
         + fix("Take the T-money card out and tap it alone.")),
        ("“Already processed” error",
         "<p>You already tapped this card at this gate line, often after a failed first try.</p>"
         + fix("Don't move to another gate. Read the screen message, try the same reader once more, and if it still fails press the call button.")),
        ("Phone transit card not reading",
         "<p>Mobile T-money and other phone transit cards depend on NFC.</p>"
         + fix("Move the phone slowly over the reader (the antenna position differs by model), turn NFC on, and make sure only one app is set as your transit card.")),
        ("Card bent, cracked or old",
         "<p>A damaged chip may stop reading.</p>" + fix("Ask station staff or the T-money customer center (1644-0088). Your balance may be recoverable.")),
        ("You're at the AREX Express gate",
         "<p>The AREX <b>Express</b> train from Incheon Airport needs a separate ticket. T-money works on the <b>All-Stop</b> train, not the Express.</p>"),
        ("Single-journey ticket stuck at the exit",
         "<p>A single-journey ticket is for the station you paid for. If you rode further, the exit gate refuses it.</p>"
         + fix("Pay the difference at the fare adjustment machine inside the gates. After you exit, return the ticket to a deposit refund machine to get the deposit back.")),
    ],
    [
        ("Why won't my T-money card open the gate?", "The most common reasons are a low balance, a second card being read at the same time, or the card having already been processed at that gate. Check the message on the reader screen."),
        ("How do I get out of the subway if my T-money balance is too low?", "Use the fare adjustment machine (교통카드 정산기) next to the gates on the inside. Add the missing amount in cash, then tap out."),
        ("Can I use T-money on the AREX Express?", "No. The AREX Express needs its own ticket. T-money works on the AREX All-Stop train."),
        ("Who do I call about a broken T-money card?", "Ask station staff or call the T-money customer center on 1644-0088."),
    ],
    [R["buy"], R["subway"], R["airport"], R["help"]],
)

# 5 ---------------------------------------------------------------
pages["incheon-airport-arrival-mistakes"] = page(
    "incheon-airport-arrival-mistakes",
    "Incheon Airport Arrival Mistakes to Avoid (AREX, T-money & Late Arrivals)",
    "Taking the AREX Express to Hongdae, trying to tap T-money at the Express gate, landing after the last train: the most common Incheon Airport arrival mistakes and how to avoid them.",
    "Airport guide",
    "The first hour after landing sets the tone for your trip. These are the mistakes we see most, and how to skip them.",
    "Show me the way to Seoul", APP_DIR,
    [
        ("1. Taking the Express when you're going to Hongdae",
         "<p>The AREX <b>Express</b> runs non-stop from Terminal 1 and Terminal 2 to <b>Seoul Station only</b> (about 43 minutes from T1, 51 from T2). It does not stop at Hongik Univ. (Hongdae), Gongdeok or Gimpo Airport.</p>"
         + fix("Going to Hongdae, Gongdeok or Gimpo? Take the <b>All-Stop</b> train. It takes about an hour to Seoul Station and stops along the way.")),
        ("2. Tapping T-money at the Express gate",
         "<p>The Express needs its own ticket from the AREX counter or machines. Your T-money card won't open the Express gate.</p>"
         + fix("T-money works on the All-Stop train: tap in and go. From T1 to Seoul Station it costs about 4,750 KRW with a transit card (about 5,350 KRW from T2).")),
        ("3. Not buying a transit card first",
         "<p>Without a card you'll queue for single tickets at every station.</p>"
         + fix("Buy a T-money card at a convenience store or machine in the arrivals area or at the train station. See <a href=\"/guides/how-to-buy-tmoney-card-korea/\">where to buy and top up</a>.")),
        ("4. Landing after the last train",
         "<p>Trains stop late in the evening. The last Express from T1 leaves around 10:50 p.m. and the last All-Stop around 11:30–11:50 p.m.; check the AREX timetable for your day.</p>"
         + fix("If you land late, plan for an airport bus or a taxi. Taxi fares carry a night surcharge between 10 p.m. and 4 a.m.")),
        ("5. Not knowing your terminal",
         "<p>Incheon has two terminals, T1 and T2, linked by the airport train and a free shuttle bus. Your airline decides which one you use.</p>"
         + fix("Check your terminal on your ticket, especially for the flight home.")),
        ("6. No data or maps when you walk out",
         "<p>You'll need maps, messages and translation from the moment you land.</p>"
         + fix("Set up an eSIM or pick up a SIM before you leave arrivals, and install Naver Map or Kakao Map.")),
        ("7. Taking the wrong exit at Seoul Station",
         "<p>Seoul Station is huge and connects to several lines. Know which line or exit you need before you get off.</p>"
         + fix("Follow our <a href=\"/guides/incheon-airport-t1-to-seoul/\">photo directions from T1 to Seoul Station</a>.")),
    ],
    [
        ("Does the AREX Express stop at Hongdae?", "No. The AREX Express goes non-stop to Seoul Station only. Take the All-Stop train for Hongik Univ. (Hongdae), Gongdeok or Gimpo Airport."),
        ("Can I use T-money on the airport train?", "Yes on the AREX All-Stop train. The AREX Express needs a separate ticket."),
        ("How much is the AREX All-Stop to Seoul Station?", "About 4,750 KRW from Terminal 1 and about 5,350 KRW from Terminal 2 with a transit card. Fares can change, so check the AREX site."),
        ("What if I land after the last train?", "Use an airport bus or a taxi. Taxis charge a night surcharge between 10 p.m. and 4 a.m."),
    ],
    [R["t1"], R["buy"], R["tmoney"], R["last"]],
)

# 6 ---------------------------------------------------------------
pages["korea-travel-help-numbers"] = page(
    "korea-travel-help-numbers",
    "Lost or in Trouble in Korea? Who to Call and What to Do",
    "The numbers every visitor to Korea should save: 1330 Korea Travel Hotline (English, Japanese, Chinese and more), 112 police, 119 ambulance, plus how to find lost items with lost112.",
    "Emergency & help",
    "Save these before you fly. Most problems are solved with one phone call or one website.",
    "Open the app", APP,
    [
        ("Save these numbers",
         "<div class=\"tw\"><table><thead><tr><th>Number</th><th>For</th></tr></thead><tbody>"
         "<tr><td><b>1330</b></td><td>Korea Travel Hotline run by the Korea Tourism Organization: travel information, interpretation and complaints. From abroad dial +82-2-1330.</td></tr>"
         "<tr><td><b>112</b></td><td>Police: crime, danger, someone following you.</td></tr>"
         "<tr><td><b>119</b></td><td>Fire, ambulance and emergency medical help.</td></tr>"
         "<tr><td><b>1644-0088</b></td><td>T-money customer center.</td></tr>"
         "<tr><td><b>1577-1234</b></td><td>Seoul Metro customer center (Seoul subway).</td></tr>"
         "</tbody></table></div>"
         "<p class=\"note\">1330 answers in English, Japanese and Chinese, with Russian, Vietnamese, Thai and Malay/Indonesian at set hours. Its opening hours have changed over the years and recent official listings give 7 a.m. to midnight, so call 112 or 119 in an emergency at any time.</p>"),
        ("You're lost",
         "<ol><li>Find the nearest subway station or a big landmark and note its name or exit number.</li><li>Open Naver Map or Kakao Map, or Nawagaja's step-by-step route.</li><li>Still stuck? Call 1330 and say where you are and where you want to go. They can also talk to a taxi driver for you.</li></ol>"),
        ("You left something on the subway, bus or in a taxi",
         "<ul><li><b>Subway:</b> tell station staff right away with the time, the line, the direction and roughly which car. Seoul's subway has lost and found centers at major stations.</li>"
         "<li><b>Taxi:</b> keep the receipt. It shows the taxi's details and a phone number.</li>"
         "<li><b>Everywhere:</b> search <a href=\"https://www.lost112.go.kr\" rel=\"nofollow\">lost112.go.kr</a>, the police lost and found site (also an app), where items turned in are listed with photos. Bring ID to collect.</li></ul>"),
        ("You lost your passport",
         "<p>Report it at a police station, then contact your country's embassy in Seoul for an emergency travel document.</p>"),
        ("You can't explain the problem in Korean",
         "<p>Show the person a phrase from our <a href=\"/guides/korean-phrases-for-travelers/\">show-this-screen Korean phrases</a>, or call 1330 for interpretation.</p>"),
    ],
    [
        ("Is there an English helpline for tourists in Korea?", "Yes. Dial 1330, the Korea Travel Hotline run by the Korea Tourism Organization. It offers travel information and interpretation in English, Japanese, Chinese and several other languages. From outside Korea dial +82-2-1330."),
        ("What is the emergency number in Korea?", "112 for police and 119 for fire and ambulance."),
        ("How do I find something I lost in Seoul?", "Tell station staff or the bus or taxi company right away, then search lost112.go.kr, the national police lost and found site, where turned-in items are listed with photos."),
    ],
    [R["phrases"], R["last"], R["wrong"], R["tmoney"]],
)

# 7 phrases -------------------------------------------------------
PH = [
    ("Taxi", [
        ("이 주소로 가 주세요.", "i juso-ro ga juseyo", "Please take me to this address."),
        ("여기서 내려 주세요.", "yeogiseo naeryeo juseyo", "Please drop me off here."),
        ("카드로 결제할게요.", "kadeu-ro gyeoljehalgeyo", "I'll pay by card."),
        ("트렁크 좀 열어 주세요.", "teureongkeu jom yeoreo juseyo", "Could you open the trunk, please?"),
    ]),
    ("Directions", [
        ("여기 어떻게 가요?", "yeogi eotteoke gayo?", "How do I get here? (point at the map or photo)"),
        ("지하철역이 어디예요?", "jihacheol-yeogi eodiyeyo?", "Where is the subway station?"),
        ("몇 번 출구로 나가야 해요?", "myeot beon chulgu-ro nagaya haeyo?", "Which exit number should I take?"),
        ("화장실이 어디예요?", "hwajangsiri eodiyeyo?", "Where is the restroom?"),
    ]),
    ("Food", [
        ("메뉴 추천해 주세요.", "menyu chucheonhae juseyo", "What do you recommend?"),
        ("안 맵게 해 주세요.", "an maepge hae juseyo", "Not spicy, please."),
        ("저는 고기를 못 먹어요.", "jeoneun gogireul mot meogeoyo", "I can't eat meat."),
        ("1인분도 주문돼요?", "il-inbundo jumundwaeyo?", "Can I order a single portion?"),
        ("포장해 주세요.", "pojanghae juseyo", "To go, please."),
        ("계산해 주세요.", "gyesanhae juseyo", "The bill, please."),
    ]),
    ("Hotel", [
        ("체크인하려고 해요.", "chekeu-inharyeogo haeyo", "I'd like to check in."),
        ("짐 맡길 수 있어요?", "jim matgil su isseoyo?", "Can I leave my luggage here?"),
        ("와이파이 비밀번호가 뭐예요?", "waipai bimilbeonhoga mwoyeyo?", "What is the Wi-Fi password?"),
    ]),
    ("Problems", [
        ("길을 잃었어요. 도와주세요.", "gireul ireosseoyo. dowajuseyo", "I'm lost. Please help me."),
        ("지하철을 잘못 탔어요.", "jihacheoreul jalmot tasseoyo", "I took the wrong subway."),
        ("카드가 안 돼요.", "kadeuga an dwaeyo", "My card isn't working."),
        ("휴대폰을 잃어버렸어요.", "hyudaeponeul ireobeoryeosseoyo", "I lost my phone."),
        ("영어 하는 분 있어요?", "yeongeo haneun bun isseoyo?", "Is there anyone who speaks English?"),
        ("병원에 가야 해요.", "byeongwone gaya haeyo", "I need to go to a hospital."),
        ("경찰을 불러 주세요.", "gyeongchareul bulleo juseyo", "Please call the police."),
    ]),
]
ph_secs = []
for cat, items in PH:
    cards = "".join(
        f'<button class="pc" type="button" data-ko="{E(ko)}" data-en="{E(en)}"><span class="ko" lang="ko">{E(ko)}</span><span class="ro">{E(ro)}</span><span class="en">{E(en)}</span></button>'
        for ko, ro, en in items)
    ph_secs.append((cat, f'<div class="ph">{cards}</div>'))
BIG = """<div class="big" id="big" role="dialog" aria-modal="true"><span class="ko" lang="ko" id="bigko"></span><span class="en" id="bigen"></span><button class="pill" type="button" id="bigx">Close</button></div>
<script>(function(){var b=document.getElementById('big'),k=document.getElementById('bigko'),e=document.getElementById('bigen');document.querySelectorAll('.pc').forEach(function(c){c.addEventListener('click',function(){k.textContent=c.dataset.ko;e.textContent=c.dataset.en;b.classList.add('on')})});document.getElementById('bigx').addEventListener('click',function(){b.classList.remove('on')});document.addEventListener('keydown',function(ev){if(ev.key==='Escape')b.classList.remove('on')})})();</script>"""
pages["korean-phrases-for-travelers"] = page(
    "korean-phrases-for-travelers",
    "Show-This-Screen Korean Phrases for Travelers (Taxi, Food, Directions & Help)",
    "No Korean? Tap a phrase to show it full screen to a taxi driver, waiter or passer-by. Polite Korean phrases for taxis, restaurants, directions, hotels and problems, with romanization.",
    "Korean phrases",
    "You don't need to pronounce anything. <b>Tap a phrase</b> and it fills the screen in large Korean letters, so you can just turn your phone around. Romanization is included if you want to try saying it.",
    "", "",
    ph_secs + [("Tips", "<ul><li>Add “감사합니다” (gamsahamnida, thank you) at the end. It always helps.</li><li>For addresses, show the Korean address of the place. In Nawagaja, the Taxi card does this for every stop on your route.</li><li>Pointing at a photo or a map works well too.</li></ul>")],
    [
        ("How do I tell a taxi driver where to go in Korea?", "Show the Korean address on your phone together with the phrase “이 주소로 가 주세요” (please take me to this address). Taxi apps such as Kakao T or Uber also send the destination to the driver for you."),
        ("How do I say “not spicy” in Korean?", "Say or show “안 맵게 해 주세요” (an maepge hae juseyo), which means “not spicy, please”."),
        ("How do I ask for help in Korean?", "Show “길을 잃었어요. 도와주세요.” (I'm lost. Please help me.) or call 1330 for free interpretation."),
    ],
    [R["help"], R["last"], R["subway"], R["airport"]],
    extra_body=BIG,
)

# hub ---------------------------------------------------------------
hub_cards = [
    ("Before you go", [R["airport"], R["t1"], R["buy"], R["tips"], R["phrases"], R["food"]]),
    ("Don't make this mistake", [R["subway"], R["tmoney"], R["airport"]]),
    ("Something went wrong", [R["wrong"], R["last"], R["help"], R["tmoney"]]),
]
hub_secs = [(t, '<div class="rec">' + "".join(
    f'<a class="rc" href="{h}"><small>{E(k)}</small><b>{E(tt)}</b><span>{E(s)} →</span></a>' for k, tt, s, h in cards) + "</div>")
    for t, cards in hub_cards]
pages[""] = page(
    "",
    "Korea Travel Help: Mistakes to Avoid & What to Do When Things Go Wrong",
    "Practical help for your first trip to Korea: Incheon Airport arrival, T-money and subway mistakes, what to do if you take the wrong train or miss the last one, emergency numbers and show-this-screen Korean phrases.",
    "Travel help",
    "Korea is easy once you know a few things. These short guides cover the moments that worry first-time visitors most, with the fix for each.",
    "Plan my stress-free trip", SITE + "/#/build/1",
    hub_secs,
    [],
    [],
)

for slug, htmltext in pages.items():
    d = os.path.join(ROOT, "guides", slug) if slug else os.path.join(ROOT, "guides")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(htmltext)
    print("wrote", os.path.relpath(os.path.join(d, "index.html"), ROOT))
