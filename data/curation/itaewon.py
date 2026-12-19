# itaewon lunch candidates. Selected 2026-12-18: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- Local Signature ---
('signature', 'ChIJP1IxUUqifDUR2NBF3aY0UUs', 'Maple Tree House Itaewon', None, 'Korean BBQ: Jeju black pork and aged beef', '2인분 주세요.', 'None', False, None, ['bbq'], 0.08, None, 'BBQ: usually for 2 or more. Pricier than typical BBQ.'),
('signature', 'ChIJA2Gm9UqifDURdyy310l3Fp0', 'Tongue & Groove Joint', None, 'Aged Korean beef and pork BBQ, grilled by staff', '1명이에요. 점심 메뉴 주세요.', 'None', None, None, ['bbq'], 0.05, 'Michelin Guide', 'Staff grill the meat for you; lunch menu available.'),
('signature', 'ChIJm8-D4oSjfDURTDfp0yb4Dvg', 'Myeongdong Kyoja Itaewon', None, 'Knife-cut noodle soup (kalguksu) and dumplings', '칼국수 1개 주세요.', 'None', True, 'about 10,000–12,000 KRW', [], 0.51, None, 'Order at the kiosk (cards only). The kimchi is very garlicky.'),
('signature', 'ChIJ3Z9DalijfDURF9-yJz0H3xE', 'Kyochon Pilbang', '교촌필방', 'Korean fried chicken platter (soy garlic)', '1명이에요.', 'Mild', None, None, [], 0.07, None, 'Platters are big; better for sharing.'),
# --- Solo & Quick ---
('solo_quick', 'ChIJ5fdGqrOjfDURkKXkH1T8W8E', 'Itaewon Uyukmien', None, 'Beef noodle soup and black-bean noodles', '우육면 1개 주세요.', 'Mild', True, None, [], 0.58, None, 'No reservations; arrive early.'),
('solo_quick', 'ChIJXXPixDeifDURoiGcugtv7ts', 'Coreanos Kitchen Itaewon', '코레아노스키친 이태원점', 'Korean-Mexican tacos and burritos', '1명이에요.', 'Mild', True, None, [], 0.55, None, None),
('solo_quick', 'ChIJF7BNAEqifDURg5CA6BsUh-g', 'Vatos Itaewon', None, 'Galbi tacos and kimchi fries', '1명이에요.', 'Mild', True, None, [], 0.38, None, 'Expect a queue at weekends.'),
('solo_quick', 'ChIJaUNnZEqifDURDHPzYZnM1fE', 'Taco Amigo', None, 'Tacos and burritos', '1명이에요.', 'Mild', True, None, ['veg_option'], 0.73, None, 'Many vegetarian and vegan options.'),
# --- Non-spicy / Dietary ---
('non_spicy', 'ChIJa0VtDbWjfDURqx-5tftT9es', 'EID Halal Korean Food', None, 'Halal Korean food: bulgogi, bibimbap, samgyetang', '1명이에요. 불고기 주세요.', 'None', True, None, ['halal'], 0.22, None, 'Near Seoul Central Mosque.'),
('non_spicy', 'ChIJXyVRoLGjfDURkX-LA0EpcYg', 'HAJJ Korea Halal Food', None, 'Halal Korean food: bulgogi, bibimbap, samgyetang', '1명이에요. 불고기 주세요.', 'None', True, None, ['halal'], 0.33, None, 'Muslim-owned. Closed Tuesdays.'),
('non_spicy', 'ChIJYz8_5UqifDURoTNrx5awj3Y', 'Kervan Turkish Restaurant Itaewon', None, 'Turkish kebabs, pide and lavash', '1명이에요.', 'None', True, None, ['halal'], 0.08, None, 'On the main Itaewon-ro strip.'),
('non_spicy', 'ChIJ4x13yUqifDUR2CPsDQr8BUM', 'Little India Seoul', None, 'Indian curries, biryani and naan', '1명이에요. 안 맵게 해주세요.', 'Mild', True, None, ['veg_option'], 0.24, None, 'Vegetable and dal curries; vegan on request.'),
('non_spicy', 'ChIJc-OJfkqifDURdUR7a57047c', 'Plant Cafe Seoul (Itaewon)', None, 'Vegan bowls, burgers and cakes', '1명이에요.', 'None', True, None, ['vegan'], 0.15, None, 'Small cafe. Closed Mondays.'),
('non_spicy', 'ChIJXztLWCKjfDURgg9MnWZ6gTQ', "Monk's Butcher Itaewon", '몽크스부처 이태원', 'Vegan burgers, pasta and curry', '1명이에요.', 'None', True, None, ['vegan'], 0.43, None, 'Pricier than average.'),
('non_spicy', 'ChIJm7aFMDaifDUROegSVSMu7YI', "Linus' BBQ", None, 'American smoked BBQ: brisket and pulled pork', '1명이에요.', 'None', True, None, ['nonspicy'], 0.43, None, None),
# --- Market / Casual ---
('market_casual', 'ChIJMQs65UmifDURMb1UeBbXDYg', 'The Original Pancake House Itaewon', '오리지널팬케이크하우스 다이너 이태원', 'Pancakes, omelettes and waffles', '1명이에요.', 'None', True, None, [], 0.1, None, 'Second floor of the Hamilton Hotel.'),
('market_casual', 'ChIJrVB4ELKjfDUREVBLci4IOAw', 'Passion5', '패션5', 'Bakery-patisserie: cakes and pastries', '1명이에요.', 'None', True, None, [], 0.81, None, 'Pricey; at the Hannam end of Itaewon-ro.'),
]
