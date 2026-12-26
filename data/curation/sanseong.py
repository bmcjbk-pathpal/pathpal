# sanseong lunch candidates. Selected 2026-12-26 with the route-corridor rule (owner decision 2026-12-24): within ~0.9 km of the hub centre or 1 km of the route Oncheonjang Station (Line 1) -> Sanseong bus -> Sanseong Village (also Geumgang Park cable car -> South Gate -> village); Google Maps rating >= 4.0 with 100+ reviews, not closed.
# place_id read from public listing pages (Wanderlog place details, DocentPro) with Google's rating/count, and checked against the Google feature id / cid shown there. Ratings/hours/coords NOT stored, only place_id + our own fields.
# Only 2 places could be verified, both at the Oncheonjang Station end of the bus route. No village restaurant has a public page with its Google place_id.
# Not yet verified (check later): Sanseongjip 산성집 (524 Sanseong-ro, black goat / duck, KTO-listed), Changnyeongjip 창녕집 (520 Sanseong-ro), Geumseong 금성 (Sanseong-ro 443), Musimjeong 무심정 (rice set lunch), Dangmiok Hanwoo Gomtang (Oncheonjang), Dongnae Market.
# Below the bar: Dongnae Halmae Pajeon (Google 3.3), Seomun Noodle (75 reviews), Cafe Bugok (72 reviews). Skipped: Outback Steakhouse Dongnae (chain).
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- non_spicy ---
('non_spicy', 'ChIJN9c_JXGTaDURBz_2vWQ4WL8', 'Dongnae Samgyetang (Bae Jong-gwan)', None, 'Ginseng chicken soup (samgyetang)', '삼계탕 1개 주세요.', 'None', None, 'about 15,000–20,000 KRW (typical for samgyetang)', [], 6.5, None, 'On the way: in the Dongnae Oncheon spa area near Oncheonjang Station, where the Sanseong bus starts. Mild, warming soup.'),
# --- market_casual ---
('market_casual', 'ChIJreN6qpCTaDUR9xahob7glK4', 'Momos Coffee (Main Branch)', '모모스커피 본점', 'Specialty coffee and pastries', '1명이에요. 음료 1잔 주세요.', 'None', None, None, [], 6.0, None, 'On the way: a short walk from Oncheonjang Station (Line 1), where the Sanseong bus starts. One of Busan’s best-known coffee roasters. Drinks and pastries, no full meals.'),
]
