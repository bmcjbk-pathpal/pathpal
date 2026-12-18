# Lunch curation tables

One file per hub (`<hub id>.py`) with a list `P` of tuples:
`(slot, place_id, name_en, name_ko or None, dish_en, show_to_staff_ko, spice, solo, price or None, tags, dist_km, badge or None, note or None)`

- slot: signature | solo_quick | non_spicy | market_casual. Each place in one slot only, up to 10 per slot.
- Bar: rating 4.0+ with 100+ reviews, within ~0.9 km of the hub, not permanently closed. Never filter by "open now".
- Store only the place id. Korean shops use the Naver Map id as `nv:<digits>` (owner's decision, 2026-12-19: Naver rule). Google ids (`ChIJ...`) stay valid for old rows. Never store ratings, hours, prices, coordinates or review text.
- Bar for Naver rows: Naver rating 4.0+ and 100+ reviews, checked by the owner on Naver Map.
- Distance: measured from the hub centre. For mountain/temple areas (e.g. Bulguksa) measure from the parking lot, not the temple building.
- name_ko only when sure, else None. Prices only from public non-Google sources or a clearly marked "about" range typical for the dish.
- solo: True / False (BBQ, hot pots needing 2+ servings) / None (unknown).
- Register the hub in data/hubs.json, then run `python3 tools/curate_to_json.py && python3 tools/build_lunch.py`.
