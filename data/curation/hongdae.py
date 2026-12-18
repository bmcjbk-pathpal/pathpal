# hongdae lunch candidates. Selected 2026-12-18: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- Local Signature ---
('signature', 'ChIJlWePZcSZfDURlUryOhxXQLk', 'Jangin Dakgalbi Hongdae', None, 'Cheese dakgalbi (spicy stir-fried chicken), finished with fried rice', '닭갈비 2인분 주세요.', 'Spicy', False, None, [], 0.12, None, 'Minimum 2 servings. Self-serve vegetable bar.'),
('signature', 'ChIJhW7NM9uYfDURXImO-sniaD0', 'Shin Mi Kyung Hongdae Dakgalbi', None, 'Dakgalbi (spicy stir-fried chicken)', '1명이에요. 닭갈비 주세요.', 'Spicy', None, None, ['veg_option'], 0.44, None, 'A vegetable dakgalbi is on the menu.'),
('signature', 'ChIJFcMUhCaZfDURB2O4cNXyD4g', 'Yookji Hongdae', None, 'Korean BBQ pork ribs (dondae galbi)', '2인분 주세요.', 'None', False, None, ['bbq'], 0.86, None, 'BBQ: usually for 2 or more. The signature cut sells out early.'),
('signature', 'ChIJTeqjMduYfDURYXYng-yVBrU', 'Doma Hongdae (Korean BBQ)', '도마 홍대본점', 'Jeju black pork BBQ', '2인분 주세요.', 'None', False, None, ['bbq'], 0.36, None, 'BBQ: usually for 2 or more. Weekday lunch sets are reported.'),
('signature', 'ChIJ0d4lVpmZfDURhml_A2RFJY8', 'Jeju Special House Hongdae (Korean BBQ)', '제주특별집 홍대', 'Jeju pork belly BBQ with anchovy dip', '2인분 주세요.', 'None', False, None, ['bbq'], 0.45, None, 'BBQ: usually for 2 or more.'),
('signature', 'ChIJ7zsX7lSZfDURBOJ7NtfMSJI', 'Yookmian Yeonnam', None, 'Grilled beef ribs and Hanwoo beef', '1명이에요. 점심 메뉴 주세요.', 'None', None, None, ['bbq'], 0.66, None, 'Weekday lunch menu available.'),
('signature', 'ChIJBSc4xdWZfDURv-p7pd3SYTM', 'Chungkiwa Town Hongdae', None, 'Suwon-style marinated beef ribs (galbi)', '1명이에요. 냉면 1개 주세요.', 'None', None, None, ['bbq'], 0.26, None, 'Galbi is for sharing; cold noodles work for one.'),
('signature', 'ChIJEdot_OeYfDURbTNZndyFd3M', 'Pungcheon Jangeo (grilled eel)', None, 'Charcoal-grilled freshwater eel', '장어 1인분 주세요.', 'None', None, None, [], 0.41, None, 'A pricier lunch.'),
('signature', 'ChIJOc4lEduYfDURupLmvgHXcMs', 'Kyochon Chicken Hongdae', None, 'Korean fried chicken (soy garlic)', '간장치킨 1마리 주세요.', 'Mild', None, None, [], 0.37, None, 'Soy-garlic is not spicy. A whole chicken is big for one.'),
('signature', 'ChIJm-4URb2ZfDURETuHHT5cxBU', 'Nugunaholddak Hongdae (oven-baked chicken)', None, 'Oven-baked Korean chicken', '1명이에요.', 'None', None, None, [], 0.1, None, 'Platters are large; good for sharing.'),
# --- Solo & Quick ---
('solo_quick', 'ChIJrUFMev-ZfDURVx6gZ5qT7_4', 'Hongdae Budae-jjigae', '홍대부대찌개', 'Army stew (budae-jjigae) for one', '부대찌개 1인분 주세요.', 'Spicy', True, 'about 10,000–13,000 KRW', [], 0.34, None, 'Served as a single portion; ramen and rice refills.'),
('solo_quick', 'ChIJyZixE7-8fDURJGg4PFNXcQk', 'Okdongsik Seogyo', None, 'Clear pork soup with rice (dwaeji gomtang)', '곰탕 1개 주세요.', 'None', True, None, ['nonspicy'], 0.84, None, 'Counter seats only; go early or book ahead.'),
('solo_quick', 'ChIJVzrBTnaZfDURVZF1K4pq1G8', 'Katsup Hongdae', '카츠업 홍대점', 'Pork cutlet (tonkatsu) set', '돈까스 1개 주세요.', 'None', True, 'about 10,000–14,000 KRW', [], 0.21, None, None),
('solo_quick', 'ChIJS7GP68SYfDURdQ0tSAOezSg', 'Darak Two', '다락 투', 'Chicken soup with rice (dak-gomtang)', '닭곰탕 1개 주세요.', 'None', None, None, ['nonspicy'], 0.37, None, 'Closed Sundays.'),
('solo_quick', 'ChIJ9xoRSuiYfDUReKv_LTRRji8', 'JungHwaBokChun', None, 'Korean-Chinese black-bean noodles (jajangmyeon)', '짜장면 1개 주세요.', 'None', None, 'about 7,000–10,000 KRW', [], 0.41, None, 'Portions are large.'),
('solo_quick', 'ChIJz7GuMxCZfDURWgNf8Pxf9rI', 'Yeon Ha Dong (Yeonnam main)', None, 'Salmon rice bowls and salmon noodles', '연어덮밥 1개 주세요.', 'None', None, None, [], 0.5, None, None),
# --- Non-spicy / Dietary ---
('non_spicy', 'ChIJ3Y2fGhmZfDURlZg2rP0sRls', 'Plant Cafe Seoul (Yeonnam)', None, 'Vegan wraps, bowls and cakes', '1명이에요.', 'None', True, None, ['vegan'], 0.41, None, 'Fully vegan; gluten-free options. Closed Mondays.'),
('non_spicy', 'ChIJTSSbhMSYfDURr-eLNimivaA', 'Shanti Restaurant (Hongdae)', None, 'Indian/Nepalese curry with naan', '1명이에요. 안 맵게 해주세요.', 'Mild', True, None, ['veg_option'], 0.19, None, 'Vegetarian dishes available. Second floor.'),
('non_spicy', 'ChIJy8VVbMOYfDURsheAOJJMGD8', 'Bibiri (bibimbap buffet)', None, 'Build-your-own bibimbap buffet', '1명이에요.', 'None', True, None, ['veg_option'], 0.14, None, 'Pay at the ticket machine. Add chili paste yourself or leave it out.'),
('non_spicy', 'ChIJ0fvfxaSZfDURwU1lD9Bt1_4', 'Choi Dining', None, 'Japanese-style cream pasta and rice dishes', '1명이에요.', 'None', True, None, ['nonspicy'], 0.6, None, None),
('non_spicy', 'ChIJ_8mAgsOYfDURto-mF4kA8Z0', 'Gusto Taco', None, 'Mexican tacos with vegetarian options', '1명이에요.', 'Mild', True, None, ['veg_option'], 0.87, None, 'Closed Mondays.'),
# --- Market / Casual ---
('market_casual', 'ChIJa1T5_euYfDURSjovZ0awYJs', 'Mandong Bakery', None, 'Garlic baguette and Korean-style breads', '마늘빵 1개 주세요.', 'None', True, None, [], 0.72, None, 'Takeout only.'),
('market_casual', 'ChIJG-lX8laZfDURqrM-OUlqiQs', 'Cafe Comma', None, 'French pastries', '1명이에요.', 'None', True, None, [], 0.39, None, None),
('market_casual', 'ChIJZ5s4FdCYfDURO9CIXqTr7vs', 'Colline Brunch Cafe', None, 'Brunch and shaved-ice dessert', '1명이에요.', 'None', True, None, [], 0.79, None, None),
('market_casual', 'ChIJjyWoRc6ZfDUR_I2XmCKB0SM', "Randy's Donuts Yeonnam", None, 'American-style donuts', '도넛 1개 주세요.', 'None', True, None, [], 0.68, None, None),
('market_casual', 'ChIJHcMZs-6YfDURGBF6BmyW864', 'SF Bagels', None, 'Sourdough bagels and bagel sandwiches', '베이글 샌드위치 1개 주세요.', 'None', True, None, ['veg_option'], 0.75, None, 'Closed Mon–Tue. Vegetarian sandwich available.'),
('market_casual', 'ChIJncpRnMSYfDURHkxOhG6EdEk', 'Thanks Nature Cafe', None, 'Waffles and bingsu (sheep-themed cafe)', '1명이에요.', 'None', True, None, [], 0.3, None, None),
('market_casual', 'ChIJ-xhPXACZfDUR3Arxj-Z0V0c', 'Hongdae Cafe (ㅎㄷ카페)', 'ㅎㄷ카페', 'Coffee and desserts', '1명이에요.', 'None', True, None, [], 0.56, None, None),
('market_casual', 'ChIJ6Zz-vuWZfDURg2waFm-VEZ4', 'Centralsite Coffee Roasters Yeonnam', '센트럴사이트 연남점', 'Specialty coffee, cakes and tiramisu', '1명이에요.', 'None', True, None, [], 0.7, None, None),
]
