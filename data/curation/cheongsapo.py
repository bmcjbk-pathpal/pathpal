# cheongsapo lunch candidates. Selected 2026-12-23: Google Maps rating >= 4.0 with 100+ reviews, within ~0.9 km of the hub centre, not closed.
# place_id read from public listing pages (docentpro place pages) and checked: it decodes to the same Google cid shown in that page's Maps link. Ratings/hours/coords NOT stored, only place_id + our own fields.
# Only 2 places pass: many Cheongsapo cafes closed recently (H.US Coffee, Cafe Rooftop Cheongsapo; La Bella Citta temporarily closed), the big clam-grill houses rate below 4.0, and most of Dalmaji-gil is over 0.9 km away.
# Not yet verified / just below the bar (check later): Cheongsapo Badaramyun Cafe (self-cook ramen, 86 reviews), Moon Burger (about 98 reviews), Haeundae No.1 Grilled Clams, Cafe Sandy Blue, DIART Coffee (no place_id found).
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- signature ---
('signature', 'ChIJpz2jRgKNaDUReaWQsDhI4jc', 'Doheenae', '도희네', 'Grilled shellfish platter (clams with cheese and butter), seafood kalguksu, abalone porridge', '모둠조개구이 주세요.', 'None', None, None, [], 0.48, None, 'Seaside grilled-shellfish restaurant on Cheongsapo-ro. Shellfish platters are made for sharing; abalone porridge and seafood noodles are smaller single dishes. English menu available.'),
# --- market_casual ---
('market_casual', 'ChIJB5EOPwqNaDURd2B6rvs9qN0', 'Cheongsapo Hanok Lounge', None, 'Coffee, sweet potato latte, black sesame latte, waffles, bingsu', '1명이에요. 음료 1잔 주세요.', 'None', None, None, [], 0.14, None, 'Hanok-style cafe right by Cheongsapo station of the Blueline Park sky capsule. Drinks and desserts, no full meals.'),
]
