# centum lunch candidates. Selected 2026-12-20: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# Few places passed: public listing pages cover Centum poorly, so only places with a confirmed place_id are included (no padding).
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- signature ---
('signature', 'ChIJb_yIfWaTaDURZHdwmrHy9Xo', 'Subyeon Choego Dwaeji-gukbap (Centum)', '수변최고돼지국밥 센텀점', 'Dwaeji-gukbap (Busan pork and rice soup)', '1명이에요. 돼지국밥 1개 주세요.', 'None', None, 'about 10,000–13,000 KRW (typical for this dish)', [], 0.39, None, 'Classic Busan pork rice soup. Chili paste and chives are added at the table, so you control the heat.'),
# --- solo_quick ---
('solo_quick', 'ChIJf0YXGseSaDURFFVXqpr7ND0', 'Geumlu (Chinese-Korean)', None, 'Jajangmyeon (black-bean noodles), jjamppong, fried dumplings', '1명이에요. 짜장면 1개 주세요.', 'None', None, 'about 8,000–12,000 KRW for noodles (typical for this dish)', [], 0.25, None, '3rd floor of the Centum Medical Center building. Jajangmyeon is not spicy; jjamppong is spicy.'),
# --- non_spicy ---
('non_spicy', 'ChIJCWKqlcCSaDURuHk7lsRu-QA', 'Woojung Dolsot Bibimbap (Centum)', None, 'Hot stone-pot bibimbap with vegetables', '1명이에요. 돌솥비빔밥 1개 주세요.', 'Mild', None, 'about 10,000–13,000 KRW (typical for this dish)', ['veg_option'], 0.16, None, 'Vegetarians: add "고기는 빼 주세요" (no meat, please). Chili paste is added by you, so it can be fully non-spicy.'),
]
