# eunpyeong lunch candidates. Selected 2026-12-22: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id read from a public listing page (airial.travel) and checked: it decodes to the same Google cid (feature id) shown in that page's Maps link. Ratings/hours/coords NOT stored, only place_id + our own fields.
# Only 1 place could be verified: Wanderlog (our usual place_id source) has almost no pages for this village.
# Not yet verified (no Google place_id found yet, check later): Cheongryu 청류 (Pyongyang naengmyeon, gomtang; KTO-listed), Longbread (sandwich brunch), Myeonggeumtang (tea house).
# Refill 2026-12-25 (route-corridor rule, owner decision 2026-12-24: hub circle + 1 km band along Gupabal Station -> bus 704 -> hanok village): added Lotte Mall Eunpyeong (place_id from Wanderlog place details, checked against its Google feature id; Google 4.0+/100+ bar passed).
# Still not verified (no Google place_id on any public page, check later): Cheongryu 청류 (514 Yeonseo-ro), Long Bread, Myeonggeumtang, Bukhansan Atelier, Gupabal Pasta.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- market_casual ---
('market_casual', 'ChIJD6qP_8uXfDURmcN6GJVDRMc', '1in1jan Cafe', '1인1잔', 'Coffee, traditional tea and Korean rice-cake desserts', '1명이에요. 음료 1잔 주세요.', 'None', True, 'about 5,000–8,500 KRW per drink (Creatrip guide, c. 2023)', [], 0.20, None, 'Hanok cafe with a rooftop view of Bukhansan. Drinks and desserts only, no full meals. One drink per person.'),
('market_casual', 'ChIJdeR3rKOXfDURsccX6RUd29w', 'Lotte Mall Eunpyeong (food court & restaurant floors)', None, 'Food court and restaurant floors: Korean rice bowls, noodles, cutlets, bakery-cafes', '비빔밥 1개 주세요.', 'None', None, 'about 10,000–15,000 KRW (typical for a food-court meal)', [], 2.2, None, 'On the way from Gupabal Station (Line 3), right where you board bus 704 to the village. Easy fallback lunch with many non-spicy choices.'),
]
