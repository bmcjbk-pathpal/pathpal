# songdo lunch candidates. Selected 2026-12-22: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id read verbatim (query_place_id) from a public listing page (spinach.guide); its decoded feature id is in the same Busan Seo-gu cell as other Songdo places. Ratings/hours/coords NOT stored, only place_id + our own fields.
# Only 1 place could be verified: Wanderlog (our usual place_id source) has almost no pages for Songdo Beach.
# Not yet verified (no Google place_id found yet, check later): Clam House Songdo (grilled clams, 2+), Songdo Kitchen (only ~50 reviews), 최고밀양돼지국밥, 송암돼지국밥, 동해횟집, 핫피 (fish-cake hot dog).
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- non_spicy ---
('non_spicy', 'ChIJU3q3bcfpaDURkNhU2FN2FjU', 'Korean Casual Dining DongNyeok', None, 'Fried rice and noodle dishes, with a separate vegan menu', '1명이에요. 볶음밥 1개 주세요.', 'Mild', None, None, ['veg_option'], 0.55, None, 'Casual Korean restaurant a short walk inland from Songdo Beach. Separate vegan menu (vegan fried rice, vegan spicy noodles). The kimchi contains anchovy, so it is not vegan.'),
]
