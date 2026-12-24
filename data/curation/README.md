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

## Route-corridor rule (owner decision, 2026-12-24)
Applies only to hubs whose queue entry has `"mode": "route"`: hubs with no picks (status `todo`) and hubs with only 1–2 picks (status `refill`). Hubs that already have 3+ picks keep the hub-circle rule above and are not changed.
- Search area: the hub circle (~0.9 km) PLUS a 1 km band on either side of the route travellers actually take to and from this hub in our itineraries (index.html day plans), e.g. Ichon Station → National Museum, Osiria Station → Haedong Yonggungsa, Samneung parking → Samneung trail. Use the stop just before and just after the hub; if a hub is not in any itinerary, use its nearest station or parking lot → hub.
- Same quality bar (Google 4.0+ with 100+ reviews, or the Naver fallback) and same storage rules (place_id only).
- dist_km = walking distance from the hub's `from` point in hubs.json (so the walking time stays honest); if a place is on the route rather than near the hub, say so in the note (e.g. "On the way from Ichon Station").
- `refill`: keep every existing pick, only add new ones (no duplicates). When done set status to `done`.
