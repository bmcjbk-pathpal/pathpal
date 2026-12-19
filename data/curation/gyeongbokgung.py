# gyeongbokgung lunch candidates. Selected 2026-12-18: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- Local Signature ---
('signature', 'ChIJb5OOGL6ifDURU29ID3t8aOA', 'Tosokchon Samgyetang', '토속촌 삼계탕', 'Ginseng chicken soup (samgyetang)', '삼계탕 1개 주세요.', 'None', True, 'about 20,000–25,000 KRW', ['nonspicy'], 0.75, None, 'Very famous; expect a queue at noon. One bowl per person.'),
('signature', 'ChIJI9JAR8-ifDURSFjz37c33lE', 'Samcheongdong Sujebi', '삼청동수제비', 'Hand-torn dough soup (sujebi) in anchovy broth', '수제비 1개 주세요.', 'None', True, 'about 9,000–12,000 KRW', ['nonspicy'], 0.64, 'Michelin Bib Gourmand', 'Running since 1982. Go before 12:00 or after 13:00 to skip the line.'),
('signature', 'ChIJ13yZpsaifDURUpD__4MZcT4', 'Hwangsaengga Kalguksu', None, 'Knife-cut noodles in beef-bone broth (kalguksu)', '칼국수 1개 주세요.', 'None', True, 'about 11,000–14,000 KRW', ['nonspicy'], 0.14, 'Michelin Bib Gourmand', 'Lines most of the day; go outside peak lunch time.'),
('signature', 'ChIJB6TgGcSifDURzk0WJaCjK6I', 'Keunkiwajip', None, 'Soy-marinated raw crab (ganjang gejang) set', '간장게장 정식 1인분 주세요.', 'Mild', None, None, [], 0.49, None, 'A pricier, special-occasion lunch.'),
('signature', 'ChIJuxbnX_SifDUR9jhXOvzV2UE', 'Insadong Hangane Bulgogi Jumak', None, 'Beef bulgogi set with side dishes', '불고기 정식 1인분 주세요.', 'None', None, None, [], 0.52, None, 'Popular at noon. Some reviewers say solo diners were asked to order 2 portions.'),
('signature', 'ChIJk_rS9tqifDUROOvbykeDXZw', 'Bukchon Samgyetang', None, 'Ginseng chicken soup (samgyetang)', '삼계탕 1개 주세요.', 'None', True, 'about 18,000–22,000 KRW', ['nonspicy'], 0.77, None, 'A quieter alternative to Tosokchon. Portions are big.'),
('signature', 'ChIJ5b7F7MKifDURhhbjI3U6fDs', 'Insadong Geujip', None, 'Bibimbap, soft tofu stew and spicy pork', '비빔밥 1개 주세요.', 'Mild', None, None, [], 0.64, None, 'Some dishes are very spicy; bibimbap is the safe pick.'),
('signature', 'ChIJm4UkXMOifDURNKYjWJtS8_k', 'Insa Dodam', None, 'Bulgogi, bibimbap and pork-rib stew', '1명이에요. 불고기 정식 주세요.', 'Mild', True, None, ['veg_option'], 0.57, None, 'Vegetarian versions available; ask for less spice.'),
('signature', 'ChIJyXXbKhGjfDURI1f7JxSwW1o', '853 Paloksam', '853 팔오삼', 'Korean lunch sets and stews', '1명이에요. 점심 세트 주세요.', 'Mild', None, None, [], 0.65, None, 'Lunch sets are the easy choice.'),
('signature', 'ChIJlesKqbOjfDUR60RZggho-9U', 'Kkangtong Mandu', '깡통만두', 'Dumplings and dumpling hot pot (mandu-jeongol)', '만둣국 1개 주세요.', 'None', None, None, [], 0.54, None, 'The hot pot is sized for sharing; dumpling soup is fine for one.'),
# --- Solo & Quick ---
('solo_quick', 'ChIJBWL6TCWjfDURDXNNGmciff8', 'Bukchon Son-mandu (Samcheong-dong)', None, 'Handmade dumplings and dumpling soup', '만두 1인분 주세요.', 'None', True, 'about 6,000–10,000 KRW', [], 0.21, None, 'Close to the MMCA and the palace east gate.'),
('solo_quick', 'ChIJ1YaiKmSjfDURFZ9l1iYWWhc', 'Bukchon Son-mandu (Bukchon-ro)', None, 'Handmade dumplings and noodle soup', '만둣국 1개 주세요.', 'None', True, 'about 6,000–10,000 KRW', [], 0.51, None, 'Order at the kiosk.'),
('solo_quick', 'ChIJN0aOM-iifDUR98SZc1MQre0', 'Imun Seolnongtang', None, 'Ox-bone soup (seolleongtang) with rice', '설렁탕 1개 주세요.', 'None', True, 'about 12,000–15,000 KRW', ['nonspicy'], 0.79, '100+ years', "One of Seoul's oldest restaurants. Add salt and green onion yourself."),
('solo_quick', 'ChIJBbFYeZujfDURBWMelK-t8Xs', 'Maru Jayeonsik Gimbap', None, 'Vegan gimbap rolls', '김밥 1줄 주세요.', 'None', True, 'about 4,000–8,000 KRW', ['vegan'], 0.74, None, 'Lunch-time shop; good for takeaway.'),
('solo_quick', 'ChIJ4duWsDSjfDURoeGEJSQgAVw', 'Snack Seoul Samcheongdong', None, 'Tteokbokki, fried snacks and gimbap', '떡볶이 1인분 주세요.', 'Spicy', True, None, [], 0.54, None, 'Tteokbokki is spicy; fried snacks are not.'),
# --- Non-spicy / Dietary ---
('non_spicy', 'ChIJYY2vctGjfDURVRwnLTU_rhM', 'Sanchon', '산촌', 'Temple-food vegetarian set meal', '1명이에요.', 'None', True, None, ['vegan'], 0.79, None, 'Many small vegan plates; a slow, sit-down meal.'),
('non_spicy', 'ChIJZ276eMKifDURdE2GGx2MTrE', 'Balwoo Gongyang', None, 'Temple-food course (vegan)', '1명이에요. 점심 코스 주세요.', 'None', True, None, ['vegan'], 0.63, None, 'Next to Jogyesa Temple. Booking recommended; pricier course format.'),
('non_spicy', 'ChIJrRpuw8KifDUR1Waj4T_oADU', 'Osegye Hyang', '오세계향', 'Vegan versions of Korean classics', '1명이에요. 안 맵게 해주세요.', 'Mild', True, None, ['vegan'], 0.67, None, 'Fully vegan menu; some soups are spicy.'),
('non_spicy', 'ChIJxaWg5ZWifDURSP-qZzxsj30', 'Maji', None, 'Vegan temple-style set meal', '1명이에요.', 'None', None, None, ['vegan'], 0.81, None, 'Next to Tosokchon. No garlic or onion used.'),
('non_spicy', 'ChIJEdOO-cKifDUR43HMjQLoh9I', 'A Flower Blossom on the Rice', None, 'Organic bibimbap with vegetarian options', '비빔밥 1개 주세요. 안 맵게요.', 'None', True, None, ['veg_option'], 0.54, None, 'Ask to leave out the chili paste.'),
('non_spicy', 'ChIJd2U1aOqjfDURDk8JJVfQPhM', 'Vegan Insa', None, 'All-vegan Korean food', '1명이에요.', 'Mild', True, None, ['vegan'], 0.89, None, 'At the edge of the walking range.'),
# --- Market / Casual ---
('market_casual', 'ChIJKw66zRCjfDURuaw9qYPdI-k', 'London Bagel Museum Anguk', None, 'Bagels and bagel sandwiches', '베이글 샌드위치 1개 주세요.', 'None', True, None, [], 0.54, None, 'Hugely popular; long queues.'),
('market_casual', 'ChIJV1q5VsGifDURfN8tSh0IHhw', 'Osulloc Tea House MMCA', None, 'Jeju green tea, matcha bingsu and desserts', '녹차 1잔 주세요.', 'None', True, None, [], 0.11, None, 'A light bite, not a full lunch.'),
('market_casual', 'ChIJ6xwTRt6jfDUR7FQKdD1sSp0', 'Nuldam Space Gyeongbok Palace', None, 'Vegan bakery cafe', '1명이에요.', 'None', True, None, ['vegan'], 0.11, None, 'Oat and soy milk available.'),
('market_casual', 'ChIJt4WapMKifDURgV9gLJdAat0', 'Traditional Teahouse Insadong', None, 'Traditional Korean teas and rice-cake snacks', '전통차 1잔 주세요.', 'None', True, None, [], 0.77, None, 'A tea break rather than a full lunch.'),
('market_casual', 'ChIJ5R39HWOjfDUR4oJqFh2fZ8I', 'Thanks, Oat', None, 'Brunch bowls and avocado toast', '1명이에요.', 'None', True, None, ['veg_option'], 0.41, None, 'Gluten-free on request. Cats on the premises.'),
('market_casual', 'ChIJr1nKrsSifDURgg2lrxJlNZU', 'Cafe Layered Bukchon', None, 'Scones and cakes in a bakery cafe', '스콘 1개 주세요.', 'None', True, None, [], 0.54, None, None),
('market_casual', 'ChIJq2PHEtuifDURmv_bIIwdEJo', 'Fritz Coffee Wonseo', None, 'Bakery cafe (kouign-amann, croissants)', '1명이에요.', 'None', True, None, [], 0.76, None, 'Ground floor of the Arario Museum building.'),
]
