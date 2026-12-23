# Lunch curation tables

One file per hub (`<hub id>.py`) with a list `P` of tuples:
`(slot, place_id, name_en, name_ko or None, dish_en, show_to_staff_ko, spice, solo, price or None, tags, dist_km, badge or None, note or None)`

- slot: signature | solo_quick | non_spicy | market_casual. Each place in one slot only, up to 10 per slot.
- Bar: rating 4.0+ with 100+ reviews, within ~0.9 km of the hub, not permanently closed. Never filter by "open now".
- Store only the Google place_id (`ChIJ...`). Never store Google ratings, hours, prices, coordinates or review text.
- Fallback (owner's decision, 2026-12-23; replaces the 2026-12-19 rule): for hubs where Google place_ids cannot be confirmed, Naver Map ids as `nv:<digits>`. Naver bar: 1,000+ visitor reviews (방문자 리뷰; Naver shows no star rating), not closed, within ~0.9 km. Review count is used only to select, never stored. Only use a Naver id and count read from a Naver Map page itself; if Naver cannot be opened, skip the place and report it.
- Distance: measured from the hub centre. For mountain/temple areas (e.g. Bulguksa) measure from the parking lot, not the temple building.
- name_ko only when sure, else None. Prices only from public non-Google sources or a clearly marked "about" range typical for the dish.
- solo: True / False (BBQ, hot pots needing 2+ servings) / None (unknown).
- Register the hub in data/hubs.json, then run `python3 tools/curate_to_json.py && python3 tools/build_lunch.py`.
