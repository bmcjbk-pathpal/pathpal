# ikseon lunch candidates. Selected 2026-12-18: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- Local Signature ---
('signature', 'ChIJQR1ODmCjfDUREpgR7iCRQDI', 'Buchon Yukhoe Main Store', '부촌육회', 'Seoul-style raw beef (yukhoe) and beef bibimbap', '육회비빔밥 1개 주세요.', 'None', None, None, [], 0.54, 'Michelin Bib Gourmand', "In Gwangjang Market's yukhoe alley since 1965. Yukhoe is raw beef."),
('signature', 'ChIJFZv1uN2ifDUR6r3AK3lMtYs', 'Chanyang-jip', '찬양집', 'Clam and seafood knife-cut noodles (haemul kalguksu)', '해물칼국수 1개 주세요.', 'None', True, 'about 9,000–12,000 KRW', [], 0.35, 'Since 1965', 'Ikseon-dong alley shop. Big bowls. Contains shellfish.'),
('signature', 'ChIJq69hysKifDURs_eAxP1nnTM', 'Insadong Maneul Bossam', None, 'Boiled pork (bossam) with garlic', '1명이에요. 보쌈 정식 주세요.', 'Mild', None, None, [], 0.73, None, None),
('signature', 'ChIJr6xZMyCjfDURsoj2uOG3d_4', 'Eunjujeong', '은주정', 'Kimchi stew with unlimited side dishes', '1명이에요.', 'Spicy', True, None, [], 0.61, None, 'No menu: tell staff how many people you are. Closed Sundays (KTO).'),
# --- Solo & Quick ---
('solo_quick', 'ChIJ79MUz92ifDURhw2UsmUSLTw', 'Jongno Halmeoni Kalguksu (Main)', '종로할머니칼국수', 'Knife-cut noodles and big dumplings', '칼국수 1개 주세요.', 'None', True, 'about 9,000–12,000 KRW', [], 0.31, None, 'One bowl per person; busy with locals at noon.'),
('solo_quick', 'ChIJq8yI8DijfDURakxxZbxbRHI', 'Gohyang Kalguksu', None, 'Hand-cut noodle soup (kalguksu) at a market stall', '칼국수 1개 주세요.', 'None', True, 'about 7,000–9,000 KRW', [], 0.65, None, 'Gwangjang Market stall; queues but fast service.'),
('solo_quick', 'ChIJ7bg-IdyifDUR8p-ZqVAVLj4', 'Jalppajin Memil - Ikseon Branch', None, 'Buckwheat dumplings and cold buckwheat noodles', '메밀국수 1개 주세요.', 'None', True, 'about 9,000–12,000 KRW', [], 0.34, None, None),
('solo_quick', 'ChIJA_6EzjSjfDURnEGiIQcScmo', 'Bukchon Son-mandu (Insadong-gil)', None, 'Handmade dumplings', '만두 1인분 주세요.', 'None', True, 'about 6,000–10,000 KRW', [], 0.83, None, 'Little seating; go early.'),
('solo_quick', 'ChIJBbFYeZujfDURBWMelK-t8Xs', 'Maru Jayeonsik Gimbap', None, 'Vegan gimbap rolls', '김밥 1줄 주세요.', 'None', True, 'about 4,000–8,000 KRW', ['vegan'], 0.83, None, 'Good for takeaway.'),
# --- Non-spicy / Dietary ---
('non_spicy', 'ChIJ95h3lR-jfDURkB9hKZltPXM', 'Woo Lae Oak', '우래옥', 'Pyongyang-style cold buckwheat noodles (naengmyeon)', '물냉면 1개 주세요.', 'None', True, None, ['nonspicy'], 0.57, 'Michelin Bib Gourmand', 'Since 1946. Noodles are per person; the grilled beef needs 2+ orders. Closed Mondays.'),
('non_spicy', 'ChIJYY2vctGjfDURVRwnLTU_rhM', 'Sanchon', '산촌', 'Temple-food vegetarian set meal', '1명이에요.', 'None', True, None, ['vegan'], 0.74, None, 'Founded 1980; a slow, sit-down meal.'),
('non_spicy', 'ChIJrRpuw8KifDUR1Waj4T_oADU', 'Osegyehyang (Vegetarian Restaurant)', '오세계향', 'Vegan versions of Korean classics', '1명이에요. 안 맵게 해주세요.', 'Mild', True, None, ['vegan'], 0.84, None, 'Fully vegan menu. Closed Thursdays (KTO).'),
# --- Market / Casual ---
('market_casual', 'ChIJR12xFiGjfDURYCtX6g7J3Eg', 'Sunhui-ne Bindaetteok', None, 'Mung-bean pancake (bindaetteok)', '빈대떡 1장 주세요.', 'None', True, 'about 5,000–6,000 KRW', [], 0.6, None, 'Famous Gwangjang Market stall; pancakes fried in front of you, shared tables.'),
('market_casual', 'ChIJNQ3m-j-jfDURjUgkTKrY16o', 'Seoul Coffee Ikseon Main', None, 'Hanok cafe with Korean-style desserts', '1명이에요.', 'None', True, None, ['veg_option'], 0.39, None, 'Converted hanok in Ikseon-dong.'),
('market_casual', 'ChIJFSe90eejfDURnI3qwtRtTF8', 'Cheongsudang Bakery', None, 'Garden-style bakery cafe: cakes and matcha', '1명이에요.', 'None', True, None, ['veg_option'], 0.45, None, 'Long waits at peak times.'),
]
