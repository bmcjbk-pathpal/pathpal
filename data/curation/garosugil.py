# garosugil lunch candidates. Selected 2026-12-19: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id confirmed via public listing pages and checked against the Google feature id. Ratings/hours/coords NOT stored, only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- signature ---
('signature', 'ChIJKy0uI_SjfDURgKtVX5IcakY', 'Sinsa Kkotgedang', '신사꽃게당', 'Ganjang gejang (soy-marinated raw crab) with rice', '1명이에요. 간장게장 1인 세트 주세요.', 'None', True, 'About 75,000 KRW (solo set)', [], 0.31, None, 'Single-person sets exist but are only for tables of one. Premium-priced.'),
('signature', 'ChIJe3UoNQKjfDURa_IWZVyc2w4', 'Ggupdang Sinsa (Korean BBQ)', '꿉당', 'Aged pork neck grilled over charcoal', '2인분 주세요.', 'None', False, None, ['bbq'], 0.55, 'Michelin Bib Gourmand', 'BBQ: usually for 2 or more. Across Gangnam-daero on the Seocho side.'),
('signature', 'ChIJdxdnbY2jfDURtAY1itqNb5A', 'Gangnam Myeonok', None, 'Galbi-jjim (braised short ribs) and naengmyeon (cold noodles)', '1명이에요. 냉면 1개 주세요.', 'Mild', None, None, [], 0.71, None, None),
('signature', 'ChIJMcnUX-2jfDURvSSGbYjqQdI', 'Pyeongyang Myeonok', None, 'Pyongyang-style naengmyeon (cold buckwheat noodles)', '1명이에요. 물냉면 1개 주세요.', 'None', None, None, [], 0.57, None, None),
('signature', 'ChIJ5fChyL6jfDURa3pRIQMuLpA', 'Sinsajeon', None, 'Jeon (Korean savoury pancakes) and makgeolli', '모둠전 하나 주세요.', 'Mild', None, None, [], 0.21, None, 'More of a pancake-and-makgeolli pub; pancakes are for sharing.'),
('signature', 'ChIJRyf-hJSjfDURFYADM6riwvU', 'Sigol Bapsang', None, 'Korean home-style set meal with many side dishes', '1명이에요. 백반 1인분 주세요.', 'Mild', None, None, [], 0.4, None, None),
# --- solo_quick ---
('solo_quick', 'ChIJL7y3vumjfDURCmnvoBAjfVw', 'Mimi Myeonga', '미미면가 가로수길점', 'Soba noodles; signature sea-urchin cold soba', '1명이에요. 소바 1개 주세요.', 'None', True, 'About 10,000–23,000 KRW', [], 0.17, 'Michelin Guide', 'Counter seats and kiosk ordering; good for solo diners.'),
('solo_quick', 'ChIJ-SRL1OujfDURKL9-Dlrud2A', 'Quan An Dao', '콴 안다오', 'Vietnamese pho bo and bun cha', '1명이에요. 쌀국수 1개 주세요.', 'Mild', True, 'About 9,000–13,000 KRW', [], 0.26, None, 'Single seats available.'),
('solo_quick', 'ChIJK4bsIGajfDURbJQ6YFAESzk', 'NEGI Dining Lounge', None, 'Japanese set meals (teishoku) and tempura', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.15, None, 'On the 4th floor.'),
# --- non_spicy ---
('non_spicy', 'ChIJdW5hYemjfDURV5FubITzv1Y', 'Bon Juk & Bibimbap Cafe Sinsa', None, 'Juk (rice porridge) and bibimbap', '1명이에요. 전복죽 1개 주세요.', 'None', None, None, ['veg_option'], 0.31, None, 'Gentle, non-spicy Korean food; ask for vegetable porridge if vegetarian. 2nd floor.'),
('non_spicy', 'ChIJ2_x4BOujfDUR7w6CsUcx30c', 'The Original Pancake House Garosugil', None, 'American pancakes and brunch', '1명이에요. 팬케이크 1개 주세요.', 'None', None, None, ['veg_option'], 0.13, None, None),
('non_spicy', 'ChIJDfndwEWjfDURHdcm-B_Rt2Q', 'Onlygo & Co', None, 'Western brunch and Italian dishes', '1명이에요. 추천 메뉴 주세요.', 'None', None, None, [], 0.51, None, None),
# --- market_casual ---
('market_casual', 'ChIJB6wv-5ejfDURCTgOvJEf79Q', 'Cafe Gong Myoung', None, 'Coffee and desserts', '1명이에요. 추천 메뉴 주세요.', 'None', True, None, [], 0.08, None, 'Cafe stop, not a full meal.'),
('market_casual', 'ChIJjb64rOyjfDURimIcYdftZB4', 'Milestone Coffee', None, 'Vienna coffee (einspänner) and tiramisu', '아인슈페너 1잔 주세요.', 'None', True, None, [], 0.19, None, 'Cafe stop, not a full meal.'),
('market_casual', 'ChIJ8YnyMOqjfDURqgu2eA2GqvY', 'Nata o Bica Sinsa', '나따오비까 신사점', 'Portuguese egg tarts', '에그타르트 2개 주세요.', 'None', True, None, [], 0.24, None, 'Takeaway counter; quick snack.'),
('market_casual', 'ChIJGyxY0ZSjfDURaFKRtqvuS-E', 'Starbucks Garosu-gil', None, 'Coffee and light bites', '1명이에요. 추천 메뉴 주세요.', 'None', True, None, [], 0.32, None, 'Familiar safe stop with restrooms.'),
]
