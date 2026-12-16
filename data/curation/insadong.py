# Insadong lunch candidates. Selected 2026-12-16 with Google Maps: rating >= 4.0 and 100+ reviews, within ~10 min walk.
# Ratings/hours/coords from Google are NOT stored (Google policy) — only place_id + our own fields.
# (slot, place_id, name_en, name_ko, dish_en, show_ko, spice, solo, price, tags, dist_km, badge, note)
P=[
# --- Local Signature ---
('signature','ChIJBXBbv8KifDURu3CVFSwMyjg','Gaeseong Mandu Koong','개성만두 궁','Clear Gaeseong-style dumpling soup','고기만둣국 1개 주세요.','None',True,'15,000–16,000 KRW',[],0.07,'Michelin Bib Gourmand','One dish per person; dumpling hot pot is for 2+. Expect a short queue at noon.'),
('signature','ChIJRV_Dy8KifDURgKpYPHbdobc','Insadong Sujebi','인사동수제비','Hand-torn dough soup and seafood pancake','수제비 1개 주세요.','None',True,None,[],0.06,None,'Broth uses oysters. Kimchi on the side is spicy.'),
('signature','ChIJeVvmFgCjfDURY8bnvNWVg5g','SotNaeEum (pot rice)','솥내음','Hot-pot rice (sotbap) sets','솥밥 1인분 주세요.','Mild',True,None,[],0.20,None,'Upstairs on Insadong-gil.'),
('signature','ChIJYVaYgDCjfDURHPBmZlJw4pE','Solsot (pot rice)','솔솥','Stone-pot rice with toppings','솥밥 1개 주세요.','None',True,None,[],0.40,None,None),
('signature','ChIJgbuUagCjfDURALl_O3bXjxk','Goeum Clear Beef Soup','맑은곰탕고음','Clear beef-bone soup (gomtang) with rice','곰탕 1개 주세요.','None',True,None,['nonspicy'],0.24,None,'Clear, light broth. Good for kids and spice-shy eaters.'),
('signature','ChIJDVF6VACjfDURsOtVbJbQkTY','Insadong Anjip','인사동 안집','Bibimbap at lunch, Korean BBQ','비빔밥 1개 주세요.','Mild',None,None,['bbq'],0.14,None,'BBQ usually needs 2+ servings; bibimbap is fine for one.'),
('signature','ChIJGUt210SjfDURJc3unHQWJYQ','Doma Insadong','도마 인사동','Braised short-rib rice and grilled meat sets','1명이에요. 갈비 솥밥 주세요.','Spicy',True,None,[],0.01,None,'One order per person. Many dishes are spicy.'),
('signature','ChIJA_6EzjSjfDURnEGiIQcScmo','Bukchon Son-mandu','북촌손만두','Handmade dumplings, steamed or in soup','만두 1인분 주세요.','None',True,None,[],0.07,None,None),
('signature','ChIJMRR7ewCjfDURM6p58_6cN50','Ikseon-dong Yeonriji','익선동 연리지','Korean home-style meals in a hanok alley','1명이에요. 추천 메뉴 주세요.','Mild',None,None,[],0.41,None,None),
('signature','ChIJJawtZQCjfDURYKP2MnwsfQk','Gowoondon (pork BBQ)','고운돈','Korean pork BBQ','2인분 주세요.','None',False,None,['bbq'],0.38,None,'BBQ: usually minimum 2 servings.'),
# --- Solo & Quick ---
('solo_quick','ChIJ79MUz92ifDURhw2UsmUSLTw','Jongno Halmeoni Kalguksu','종로할머니칼국수','Knife-cut noodles and big dumplings','칼국수 1개 주세요.','None',True,'about 10,000 KRW',[],0.46,'30+ years','Busy at noon; tables turn fast.'),
('solo_quick','ChIJFZv1uN2ifDUR6r3AK3lMtYs','Chanyangjip','찬양집','Clam & mussel knife-cut noodles, one main dish','해물칼국수 1개 주세요.','None',True,'about 10,000 KRW',[],0.41,'50+ years old','Bar seats for one. Contains shellfish.'),
('solo_quick','ChIJ57PlXHyjfDURhHVyhPJ1Pb0'.replace('57PlX','bUyaL'),'Bukchon Kalguksu','북촌칼국수','Knife-cut noodle soup','칼국수 1개 주세요.','None',True,'about 10,000 KRW',[],0.15,None,None),
('solo_quick','ChIJZ1rutVGjfDURwHcw6YZ3hQU','Gossine Donghae Makguksu','고씨네동해막국수 종로직영점','Cold buckwheat noodles (makguksu)','물막국수 1개 주세요. 안 맵게요.','Mild',True,'about 10,000 KRW',['veg_option'],0.13,None,'Ask for the non-spicy broth version.'),
('solo_quick','ChIJ9yY8lu6jfDURraLao0qe2rY','Ssada Gimbap (Jongno)','싸다김밥 종로관철점','Gimbap rolls and tteokbokki, fast','김밥 1줄 주세요.','Mild',True,'about 4,000–8,000 KRW',[],0.50,None,None),
('solo_quick','ChIJf66KgOeifDUR3xUQ6MMFzR0','Gimgane Gimbap (Jongno 3-ga)','김가네김밥 종로3가점','Gimbap and simple Korean bowls','김밥 1줄 주세요.','Mild',True,'about 4,000–9,000 KRW',[],0.36,None,None),
('solo_quick','ChIJcThqSwCjfDUR2cT-7y-9pWg','Jeongmiso Gimbap','정미소','Gimbap with vegan options, takeaway','김밥 1줄 주세요.','None',True,None,['veg_option'],0.39,None,'Good for takeaway.'),
('solo_quick','ChIJN3aCzF-jfDURf89sCmNNvM0','Cheongchun Sujebi','청춘수제비','Sujebi dough soup for one','수제비 1개 주세요.','None',True,None,[],0.11,None,None),
# --- Non-spicy / Dietary ---
('non_spicy','ChIJa6pUz8KifDURf0LtmgnayGA','Hangwachae (vegan buffet)','한과채','Temple-style vegan buffet: porridge, greens, tofu','1명이에요. 채식 뷔페 할게요.','Mild',True,'15,000 KRW',['vegan'],0.06,None,'Lunch only (Mon–Sat 11:30–14:30). Basement on Insadong 10-gil.'),
('non_spicy','ChIJm4UkXMOifDURNKYjWJtS8_k','Insa Dodam','인사도담','Korean dishes with marked vegan & vegetarian options','1명이에요. 비건 메뉴 있어요?','Mild',True,None,['veg_option'],0.21,None,'Vegan dishes are marked on the menu.'),
('non_spicy','ChIJd2U1aOqjfDURDk8JJVfQPhM','Vegan Insa','비건인사','All-vegan Korean food in a hanok','1명이에요.','Mild',True,None,['vegan'],0.28,None,'Fully vegan menu.'),
('non_spicy','ChIJrRpuw8KifDUR1Waj4T_oADU','Osegye Hyang (vegan)','오세계향','Vegan versions of Korean classics','1명이에요. 안 맵게 해주세요.','Mild',True,None,['vegan'],0.11,None,'Fully vegan menu; some soups are spicy.'),
('non_spicy','ChIJYY2vctGjfDURVRwnLTU_rhM','Sanchon (temple food)','산촌','Temple-food set course','1명이에요.','None',True,None,['vegan'],0.03,None,'Set course; a slower, sit-down meal.'),
('non_spicy','ChIJZ276eMKifDURdE2GGx2MTrE','Balwoo Gongyang (temple food)','발우공양','Temple-food course by the Jogye Order','1명이에요. 예약했어요.','None',True,None,['vegan'],0.22,'Taste of Seoul 100 (2022)','Reservation recommended. Opposite Jogyesa Temple.'),
('non_spicy','ChIJBbFYeZujfDURBWMelK-t8Xs','Maru Jayeonsik Gimbap (vegan)','마루자연식김밥','Vegan gimbap and simple dishes','김밥 1줄 주세요.','None',True,None,['vegan'],0.08,None,'Fully vegan.'),
# --- Market / Casual ---
('market_casual','ChIJt4WapMKifDURgV9gLJdAat0','Insadong Chatjip (tea house)','인사동찻집','Traditional teas, pumpkin sikhye, rice cakes','호박식혜 1잔 주세요.','None',True,'about 8,000–12,000 KRW',[],0.03,None,'A light stop, not a full meal.'),
('market_casual','ChIJ29PuiMKifDURseHCIo5zWms','Sinyet Chatjip (tea house)','신옛찻집','Hanok tea house: pear tea, injeolmi','대추차 1잔 주세요.','None',True,'about 8,000–12,000 KRW',[],0.17,None,'A light stop, not a full meal.'),
('market_casual','ChIJ6R8UrjOjfDURtfltssdMaY0','Namusae Tea House','나무새찻집','Tea and traditional sweets','유자차 1잔 주세요.','None',True,'about 8,000–12,000 KRW',[],0.16,None,None),
('market_casual','ChIJIQKaxcKifDURi4QrCAAUgzw','Dawon (Kyung-In Museum tea garden)','경인미술관 다원','Tea in a garden courtyard','오미자차 1잔 주세요.','None',True,'about 8,000–12,000 KRW',[],0.08,None,None),
('market_casual','ChIJK2A_DJajfDURlmhasEDAnnA','Ikseon Jabbang (brunch)','익선잡방','Brunch plates in Ikseon-dong','1명이에요.','None',True,None,[],0.33,None,None),
]
