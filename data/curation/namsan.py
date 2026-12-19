# namsan lunch candidates. Selected 2026-12-19: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- signature ---
('signature', 'ChIJ_Xwjc9mjfDUR16NBfLsDxUU', 'Jamsugyojip Haebangchon', '잠수교집 해방촌', 'Samgyeopsal (Korean pork belly BBQ)', '삼겹살 2인분 주세요.', 'None', False, None, [], 0.48, None, 'Popular pork belly BBQ at the bottom of Haebangchon. Reserve; waits can be long. Pork-centred, not for vegetarians.'),
# --- solo_quick ---
('solo_quick', 'ChIJb4CLZayjfDURMtb18oRbxQU', 'Pad Ka Paw', '팟카파우', 'Thai stir-fry (pad ka pao), tom yum', '1명이에요. 추천 메뉴 주세요.', 'Spicy', True, None, [], 0.14, None, None),
('solo_quick', 'ChIJZQmvaE-ifDURQM27qI9DIGI', 'Casablanca Sandwicherie', None, 'Moroccan chicken sandwich, lentil soup', '1명이에요. 치킨 1마리 주세요.', 'None', True, None, ['veg_option'], 0.5, None, None),
('solo_quick', 'ChIJl6gnyEiifDURLSvt0GmFNLA', 'The Booth Gyeongnidan', '더부스 경리단점', 'NY-style pizza slice and craft beer', '1명이에요. 추천 메뉴 주세요.', 'None', True, None, [], 0.75, None, 'Craft beer and NY-style pizza at the foot of Gyeongnidan-gil; takeout available. Go off-peak for faster service.'),
('solo_quick', 'ChIJQaph4VqifDURsnLmL1CFxyw', 'The 100 Smoke & Grill', None, 'Smash-style beef burgers', '1명이에요. 소고기 1인분 주세요.', 'None', True, None, [], 0.24, None, None),
('solo_quick', 'ChIJz9e3_UKifDURFbPf1XUajNQ', 'Chang Surin', None, 'Thai dishes', '1명이에요. 추천 메뉴 주세요.', 'Mild', True, None, [], 0.69, None, None),
# --- non_spicy ---
('non_spicy', 'ChIJzTVhbeSjfDUR9CGhGLxTK4I', 'byTOFU', None, 'Vegan tofu bowls, eggless egg sandwich, tempeh wraps', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, ['vegan'], 0.07, None, None),
('non_spicy', 'ChIJqc03fUuhfDURr59MywlJCEA', 'Morococo Cafe', None, 'Moroccan rice plates; Vegan Over Rice', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, ['veg_option'], 0.51, None, None),
('non_spicy', 'ChIJFwbCaE2ifDURDd1bzyRnrk0', 'LOCOS BBQ', None, 'American smoked BBQ (ribs, brisket platter)', '1명이에요. 추천 메뉴 주세요.', 'None', False, None, [], 0.81, None, 'American BBQ on Gyeongnidan-gil (2F); crowded even on weeknights, book via CatchTable. Gloves provided for ribs.'),
('non_spicy', 'ChIJT6Q_7E-ifDURrlfrhxqQV1g', 'Vegetus', None, 'Vegan burgers and homemade fries', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, ['vegan'], 0.28, None, None),
('non_spicy', 'ChIJT0MjXU-ifDURhyne7rIooDc', "Bonny's Pizza Pub", None, 'American-style pizza', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.55, None, None),
('non_spicy', 'ChIJaUNnZEqifDURDHPzYZnM1fE', 'Taco Amigo', None, 'Burritos and tacos', '1명이에요. 타코 1인분 주세요.', 'Mild', None, None, ['veg_option'], 0.82, None, "Casual Tex-Mex at the start of Gyeongnidan-gil with many vegetarian/vegan options. State 'no cilantro' clearly if needed."),
('non_spicy', 'ChIJm3V0fu2ifDURhfodZ1zdses', 'N.Grill (N Seoul Tower)', None, 'French course meal (revolving restaurant)', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.63, None, 'Revolving French restaurant on the 7F of N Seoul Tower. Reserve by phone; deposit refunded on arrival. Expensive.'),
# --- market_casual ---
('market_casual', 'ChIJU2ShEayjfDURwGoZWocQk3U', 'Cinnabon Namsan Tower', None, 'Cinnamon rolls', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.62, None, 'Bakery on 2F of the N Seoul Tower complex; outdoor seats with city views. Kiosk ordering.'),
('market_casual', 'ChIJwR9O20WjfDURv88G653JIWE', 'Rain Report Gyeongridan', None, 'English-style cafe, scones and tea', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.82, None, 'British-themed cafe off Sowol-ro above Gyeongnidan; mostly sweet menu. Go off-peak to avoid crowds.'),
('market_casual', 'ChIJS1KmUSWjfDURkqaTkyT_Yok', 'COMFORT', None, 'Cafe drinks (pink milk tea)', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.44, None, None),
('market_casual', 'ChIJ3xzucdijfDURvO2FYJZogWs', 'Nuldam Space - Haebangchon', None, 'Black sesame latte, matcha; cafe', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, ['veg_option'], 0.16, None, 'Rooftop cafe with vegan options and a write-a-letter-to-your-future-self service. English-speaking staff reported.'),
('market_casual', 'ChIJi6DauiOjfDURrZ9fH9WfrIc', 'Sunday Arvo', None, 'Australian-style brunch', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.66, None, None),
('market_casual', 'ChIJ02c9xZujfDUR4lAirj4_ius', 'Tortoise Haebangchon', None, 'Soufflé pancakes', '1명이에요. 팬케이크 1개 주세요.', 'None', None, None, [], 0.08, None, 'Soufflé pancake cafe on Sinheung-ro (2F). Soufflés take about 20 min after ordering; join the queue remotely via the Catchtable app.'),
('market_casual', 'ChIJUTHRNEWifDURwLPSsZgc3Os', 'Haebangchon Sinheung Market', None, 'Small market with eateries (Thai noodles, bars) and rooftop cafes', '1명이에요. 국수 1개 주세요.', 'Mild', None, None, [], 0.11, None, 'Small covered market turned food alley in Haebangchon; rooftop cafes look at Namsan Tower. Parking limited; take the bus.'),
]
