import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-003"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next3")
OUT.mkdir(parents=True, exist_ok=True)

FIG = {
    "id": "gid://shopify/Product/16492627624285",
    "title": "Volas Medieval Style Rabbit Family Figurine",
    "handle": "sollora-medieval-style-rabbit-family-figurine",
    "url": "https://www.volas.net/products/sollora-medieval-style-rabbit-family-figurine",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0058_Vostara_Medieval_Style_Rabbit_Family_Figurine.jpg?v=1788445873",
    "alt": "Three small brown animal figurines on a studio stand",
}
CAM = {
    "id": "gid://shopify/Product/16492627722589",
    "title": "Volas Retro Digital Camera with HD Filters",
    "handle": "sollora-retro-digital-camera-with-hd-filters",
    "url": "https://www.volas.net/products/sollora-retro-digital-camera-with-hd-filters",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0001_0f750c2f-9bb8-4ab6-93d6-8e416c6390b3_copy.jpg?v=1788454099",
    "alt": "Yellow and black compact camera with a box, strap and paper on a studio stand",
}
GUN = {
    "id": "gid://shopify/Product/16492627788125",
    "title": "Volas Electric Water Gun with Light Effect",
    "handle": "sollora-electric-water-gun-with-light-effect-1",
    "url": "https://www.volas.net/products/sollora-electric-water-gun-with-light-effect-1",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0024_ead2b41d-bf9e-400b-8f97-7a0af3828b5a.jpg?v=1788445635",
    "alt": "Clear and black pistol-shaped water blaster with a round tank in the grip",
}
KAR = {
    "id": "gid://shopify/Product/16492627853661",
    "title": "Volas Portable Bluetooth Karaoke Speaker with Microphone",
    "handle": "sollora-portable-bluetooth-karaoke-speaker-with-microphone",
    "url": "https://www.volas.net/products/sollora-portable-bluetooth-karaoke-speaker-with-microphone",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0048_d27a10ca-ecd9-402a-b515-d6fcd676abfe.jpg?v=1788445589",
    "alt": "Small cream speaker with a tan handle beside a matching microphone",
}
HAR = {
    "id": "gid://shopify/Product/16492628017501",
    "title": "Volas Pet Dog Rear Leg Injury Recovery Support Harness",
    "handle": "sollora-pet-dog-rear-leg-injury-recovery-support-harness",
    "url": "https://www.volas.net/products/sollora-pet-dog-rear-leg-injury-recovery-support-harness",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0051_Vostara_Pet_Dog_Rear_Leg_Injury_Recovery_Support_Harness.jpg?v=1788444525",
    "alt": "Golden retriever standing with a wide grey band around its midsection",
}
EMS = {
    "id": "gid://shopify/Product/16492628083037",
    "title": "Volas EMS Foot Massage Pad with Pulse Technology",
    "handle": "sollora-ems-foot-massage-pad-with-pulse-technology",
    "url": "https://www.volas.net/products/sollora-ems-foot-massage-pad-with-pulse-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0068_Vostara_Ankle_Balance_Board.jpg?v=1788444448",
    "alt": "Black square foot pad with two outlined foot shapes and a top button",
}


def mf(p, slot, keyword):
    return [
        {"namespace": "custom", "key": "content_system", "type": "single_line_text_field", "value": "volas-product-guides"},
        {"namespace": "custom", "key": "related_product_id", "type": "single_line_text_field", "value": p["id"]},
        {"namespace": "custom", "key": "related_product_handle", "type": "single_line_text_field", "value": p["handle"]},
        {"namespace": "custom", "key": "article_slot", "type": "number_integer", "value": str(slot)},
        {"namespace": "custom", "key": "primary_keyword", "type": "single_line_text_field", "value": keyword},
        {"namespace": "custom", "key": "batch_id", "type": "single_line_text_field", "value": BATCH},
    ]


def a(p, slot, title, handle, keyword, summary, tags, body):
    assert len(tags) == 10, (handle, len(tags))
    return {
        "article": {
            "blogId": BLOG,
            "title": title,
            "handle": handle,
            "author": AUTHOR,
            "isPublished": True,
            "summary": summary,
            "tags": tags,
            "image": {"url": p["image"], "altText": p["alt"]},
            "body": "\n".join(x.strip() for x in body.strip().splitlines() if x.strip()),
            "metafields": mf(p, slot, keyword),
        }
    }


def L(p, t=None):
    return f'<a href="{p["url"]}">{t or p["title"]}</a>'


arts = []

p = FIG
arts.append(a(p, 4, "How to Display the Volas Animal Family Figurines",
    "how-to-display-animal-family-figurines", "how to display animal figurines",
    "Set the three figures on a stable shelf. The listing does not give a height or a recommended surface.",
    ["display figurines", "animal ornaments", "Volas figurine", "shelf decoration", "resin display", "room decor", "three figures", "how-to", "home ornament", "buying guide"],
    f"""<p>The {L(p)} listing calls the set a charming animal family decoration and a perfect addition to any room.</p>
<p>Place the three figures from the first photo on a flat shelf or table you will not knock. No centimetre height or stand is listed. The photo shows simple modern shapes, including one with antlers, not a dressed medieval scene.</p>
<p>See the {L(p, "Volas figurine page")} if that display is what you want.</p>"""))

arts.append(a(p, 5, "What Resin Craftsmanship Means on the Volas Figurine Listing",
    "what-resin-figurine-listing-means", "resin animal figurine listing",
    "The listing says high-quality resin craftsmanship. It does not name a finish, weight or a care method.",
    ["resin figurine", "resin ornament", "Volas figurine", "animal decoration", "material listing", "home ornament", "gift figurine", "buying guide", "default variant", "display piece"],
    f"""<p>The {L(p)} listing includes high-quality resin craftsmanship.</p>
<p>That is the material language on the page. No paint type, weight or wipe-clean method is published. The first photo looks like smooth brown figures; do not invent wood from the look alone.</p>
<p>Read the {L(p, "Volas figurine details")}.</p>"""))

arts.append(a(p, 6, "The Volas Figurine as a Listed Gift Choice",
    "figurine-as-listed-gift-choice", "animal figurine gift",
    "The listing says it is a wonderful gift choice. It does not name an occasion or include wrapping.",
    ["figurine gift", "animal ornament gift", "Volas figurine", "resin decoration", "room gift", "default variant", "home decor gift", "buying guide", "display set", "product guide"],
    f"""<p>The {L(p)} listing ends with wonderful gift choice.</p>
<p>That is a general gift line, not a birthday, housewarming or boxed-set promise. There is one default variant. Judge the three figures in the photos before you treat it as a present.</p>
<p>Open the {L(p, "Volas figurine listing")}.</p>"""))

arts.append(a(p, 7, "What Medieval Style Means on the Volas Figurine Page",
    "what-medieval-style-figurine-means", "medieval style figurine",
    "Medieval style is the listing’s phrase. The first photo shows simple modern animal shapes, not costume figures.",
    ["medieval style figurine", "vintage figurine listing", "Volas figurine", "animal family", "photo vs title", "resin decoration", "honest listing", "home ornament", "buying guide", "display piece"],
    f"""<p>The {L(p)} title and first bullet say classic vintage medieval style.</p>
<p>The first photo does not show armour, robes or a castle. It shows three small brown animals, one with antlers. Use medieval style as listed wording, and the photo as what you will compare on a shelf.</p>
<p>Compare both on the {L(p, "Volas figurine page")}.</p>"""))

arts.append(a(p, 8, "Using the Volas Figurine as Room Decoration",
    "figurine-for-room-decoration", "animal figurine room decoration",
    "The listing says it is a perfect addition to any room. It does not name a mantel, nursery or garden use.",
    ["room decoration figurine", "shelf ornament", "Volas figurine", "animal family decoration", "home styling", "resin display", "any room listing", "buying guide", "indoor decor", "product guide"],
    f"""<p>The {L(p)} listing says perfect addition to any room.</p>
<p>That is indoor-decor language. The page does not say weatherproof, outdoor or a specific room. Keep the figures dry and on a stable indoor surface unless a later booklet says otherwise.</p>
<p>See the {L(p, "Volas figurine")} if you want that shelf look.</p>"""))

arts.append(a(p, 9, "What the Volas Figurine Listing Does Not Specify",
    "what-figurine-listing-does-not-specify", "figurine measurements",
    "No height, weight, count in writing or care method is published. The photos show three figures.",
    ["figurine specifications", "missing figurine size", "Volas figurine", "resin ornament", "buying checklist", "honest listing", "default variant", "animal decoration", "home ornament", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a weight, a wash method or a written count of pieces.</p>
<p>The first photo shows three figures. The bullets list medieval style, resin, animal-family decoration, room use and a gift line. Shop those facts plus the images.</p>
<p>Read the {L(p, "Volas figurine details")}.</p>"""))

arts.append(a(p, 10, "Placing the Three Volas Animal Figures Together",
    "placing-three-animal-figurines", "how to place animal figurines",
    "The first photo shows three figures on one stand. The listing does not say they must stay as a set.",
    ["three animal figurines", "place figurines", "Volas figurine", "animal family set", "shelf grouping", "resin ornaments", "how-to", "home display", "default variant", "decor grouping"],
    f"""<p>The first {L(p)} photo groups three small brown figures on one stand.</p>
<p>You can keep that grouping on a shelf. The page does not say they are sold separately or glued together. One figure in the photo has antlers; two have long ears. Place them where they will not be knocked by children or pets if that matters in your home.</p>
<p>Open the {L(p, "Volas figurine images")}.</p>"""))

p = CAM
arts.append(a(p, 1, "How to Use the Volas Retro Digital Camera",
    "how-to-use-volas-retro-digital-camera", "how to use a retro digital camera",
    "The listing says it is compact, lightweight and easy to carry, with 4K photo and video, a fill light, filters and versatile modes. No button map is published.",
    ["retro digital camera", "how to use a digital camera", "Volas camera", "4K camera", "Electrics", "compact camera", "HD filters", "fill light camera", "buying guide", "point and shoot"],
    f"""<p>The {L(p)} is listed with timeless retro-inspired style, crisp 4K photo and video, a built-in fill light and artistic filters, compact lightweight carry and steady shooting with versatile modes. There is one default variant.</p>
<p>The page does not name a power button, a menu or a memory-card type. Use any booklet in the box for the controls. Do not invent a resolution beyond the listed 4K line.</p>
<p>See the {L(p, "Volas retro camera")} in Electrics.</p>"""))

arts.append(a(p, 2, "What 4K Photo and Video Means on the Volas Camera Listing",
    "what-4k-means-volas-camera", "4K retro digital camera",
    "The listing says crisp 4K photo and video performance. It does not publish a frame rate or sensor size.",
    ["4K digital camera", "4K photo video", "Volas camera", "retro camera 4K", "Electrics", "listed resolution", "compact camera", "buying guide", "photo and video", "product guide"],
    f"""<p>The {L(p)} listing includes crisp 4K photo and video performance.</p>
<p>4K is the wording on the page. No frame rate, bit rate or sensor name is published. The first photo looks like a compact retro body; that does not change the 4K bullet.</p>
<p>Read the {L(p, "Volas camera details")}.</p>"""))

arts.append(a(p, 3, "Fill Light and Artistic Filters on the Volas Camera",
    "volas-camera-fill-light-and-filters", "digital camera fill light and filters",
    "The listing says a built-in fill light and artistic filters. It does not name those filters or a light strength.",
    ["camera fill light", "artistic camera filters", "Volas camera", "HD filters", "retro digital camera", "Electrics", "built-in light", "buying guide", "compact camera", "product guide"],
    f"""<p>The {L(p)} listing says built-in fill light and artistic filters.</p>
<p>The filters are not named. The fill light has no published brightness. Do not invent a beauty mode or a colour-filter list. Use the camera as listed, and any in-box guide for turning the light on.</p>
<p>Open the {L(p, "Volas retro camera page")}.</p>"""))

arts.append(a(p, 4, "How Compact the Volas Retro Camera Is Listed to Be",
    "compact-lightweight-retro-camera", "compact retro digital camera",
    "The listing says compact, lightweight and easy to carry. No centimetre size or weight is published.",
    ["compact digital camera", "lightweight camera", "Volas camera", "easy to carry camera", "Electrics", "retro camera", "travel camera listing", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes compact, lightweight and easy to carry.</p>
<p>That is carry language, not a gram weight or a pocket measurement. The first photo shows a small yellow-and-black body with a box and a wrist strap. No colour option is listed.</p>
<p>See the {L(p, "Volas camera")} if that size in the photo is enough.</p>"""))

arts.append(a(p, 5, "What Versatile Modes Means on the Volas Camera",
    "volas-camera-versatile-modes", "digital camera versatile modes",
    "The listing says steady shooting with versatile modes. Those modes are not named.",
    ["camera modes", "versatile shooting", "Volas camera", "steady shooting", "Electrics", "retro digital camera", "photo video modes", "buying guide", "listed features", "product guide"],
    f"""<p>The {L(p)} listing includes steady shooting with versatile modes.</p>
<p>The modes themselves are not listed. Do not assume portrait, night or slow motion. Steady shooting is listing copy, not a gimbal or optical-stabilisation spec.</p>
<p>Review the {L(p, "Volas retro camera listing")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Retro Digital Camera Is For",
    "who-the-volas-retro-camera-is-for", "who a retro digital camera is for",
    "It suits someone who wants a compact retro-styled camera with the listed 4K, fill-light and filter lines, and can accept missing button and card details.",
    ["who needs a retro camera", "Volas camera", "Electrics", "compact camera shopper", "4K point and shoot", "buying guide", "default variant", "HD filters", "everyday camera", "product guide"],
    f"""<p>The {L(p)} is for someone who wants a small retro-looking camera and can shop from a short listing.</p>
<p>It may suit you if the 4K, fill-light, filter and compact lines are enough. It is a weaker fit if you need a named memory card, a battery minute count or a colour selector.</p>
<p>Open the {L(p, "Volas retro camera")} in Electrics.</p>"""))

arts.append(a(p, 7, "What the Volas Camera Photos Show",
    "what-volas-camera-photos-show", "retro camera photos",
    "The first photo shows a yellow-and-black compact camera with a box, a strap and a sheet of paper.",
    ["camera photos", "what is in the box", "Volas camera", "yellow compact camera", "Electrics", "product photo", "wrist strap", "buying visual", "retro body", "product guide"],
    f"""<p>The first {L(p)} photo shows a yellow-and-black compact camera, a box with a window, a thin black strap and a white sheet.</p>
<p>The page does not itemise the box. Do not treat the paper as a printed manual title. There is no colour variant to pick; the photo is the colour you can see.</p>
<p>Look at the {L(p, "Volas camera images")}.</p>"""))

arts.append(a(p, 8, "What the Volas Camera Listing Does Not Include",
    "what-volas-camera-listing-omits", "digital camera specifications",
    "No memory-card type, battery minutes, screen size or filter names are published.",
    ["camera specifications", "missing camera details", "Volas camera", "Electrics", "buying checklist", "4K listing", "honest listing", "compact camera", "default variant", "product guide"],
    f"""<p>The {L(p)} page does not list a card slot, a battery size, a screen measurement, a USB type or named filters.</p>
<p>It does list retro style, 4K photo and video, a fill light and artistic filters, compact carry and versatile modes. Buy from those written facts and the photos.</p>
<p>Read the {L(p, "Volas camera details")}.</p>"""))

arts.append(a(p, 9, "Carrying the Volas Compact Retro Camera",
    "carrying-volas-compact-retro-camera", "carry a compact digital camera",
    "The listing says easy to carry. The first photo includes a thin strap. No bag or case is listed.",
    ["carry a compact camera", "lightweight retro camera", "Volas camera", "Electrics", "travel camera", "wrist strap photo", "how-to", "everyday camera", "default variant", "product guide"],
    f"""<p>The {L(p)} is listed as compact, lightweight and easy to carry.</p>
<p>The first photo includes a thin black strap. The page does not say the strap is a wrist strap, a neck strap or in every box. No case is listed. Use a pocket or bag that fits the body you see in the photo.</p>
<p>See the {L(p, "Volas retro camera page")}.</p>"""))

arts.append(a(p, 10, "What Retro-Inspired Style Means on the Volas Camera",
    "what-retro-style-volas-camera-means", "retro inspired digital camera",
    "The listing says timeless retro-inspired classic style. That is a look, not a film-camera mechanism.",
    ["retro inspired camera", "classic style camera", "Volas camera", "Electrics", "digital retro look", "compact body", "buying guide", "4K digital", "product photo", "product guide"],
    f"""<p>The {L(p)} listing opens with timeless retro-inspired classic style.</p>
<p>The product is still listed as a digital camera with 4K photo and video. Retro-inspired is the look. Do not assume film, a flash cube or a wind-on wheel. The first photo is a compact yellow-and-black body.</p>
<p>Open the {L(p, "Volas camera listing")}.</p>"""))

p = GUN
arts.append(a(p, 1, "How to Use the Volas Electric Water Gun",
    "how-to-use-electric-water-gun", "how to use an electric water gun",
    "Fill it as a water blaster, use it outdoors as listed, and treat child-safe construction as listing copy, not an age mark.",
    ["electric water gun", "how to use a water blaster", "Volas water gun", "automatic water spray", "outdoor summer play", "Best sellers", "LED water gun", "self-refill", "buying guide", "water toy"],
    f"""<p>The {L(p)} is listed with nonstop automatic water spray, an LED flame light effect, a rapid self-refilling system, sturdy child-safe construction and outdoor summer play. There is one default variant.</p>
<p>Use it with clean water outdoors. The page does not name a tank size, a charge time or an age. Child-safe construction is a listing phrase, not a published standard.</p>
<p>See the {L(p, "Volas electric water gun")} in Best sellers.</p>"""))

arts.append(a(p, 2, "What Automatic Spray Means on the Volas Water Gun",
    "what-automatic-spray-water-gun-means", "automatic electric water gun",
    "The listing says nonstop automatic water spray action. It does not publish a range or a litre-per-minute figure.",
    ["automatic water gun", "electric water spray", "Volas water gun", "nonstop spray", "water blaster", "Best sellers", "outdoor toy", "buying guide", "listed action", "product guide"],
    f"""<p>The {L(p)} listing includes nonstop automatic water spray action.</p>
<p>That means the page describes powered spraying, not a published distance. No pump-count or battery size is listed. Keep the spray for outdoor play as the last bullet says.</p>
<p>Read the {L(p, "Volas water gun details")}.</p>"""))

arts.append(a(p, 3, "The Listed LED Flame Light on the Volas Water Gun",
    "volas-water-gun-led-light-effect", "water gun LED light effect",
    "The listing says an eye-catching LED flame light effect. It does not say the light is a real flame.",
    ["LED water gun", "flame light effect", "Volas water gun", "light up blaster", "Best sellers", "outdoor play", "electric water toy", "buying guide", "listed light", "product guide"],
    f"""<p>The {L(p)} listing says eye-catching LED flame light effect.</p>
<p>LED flame is a light effect, not fire. The page does not say how to switch the light or whether it works without spraying. The first photo is a clear-and-black pistol-shaped blaster.</p>
<p>Open the {L(p, "Volas water gun page")}.</p>"""))

arts.append(a(p, 4, "What Self-Refilling Means on the Volas Water Gun",
    "what-self-refilling-water-gun-means", "self refilling water gun",
    "The listing says a rapid self-refilling water system. It does not name a hose, a pool or a tank size.",
    ["self-refilling water gun", "refill water blaster", "Volas water gun", "Best sellers", "automatic refill", "outdoor water toy", "buying guide", "listed system", "electric blaster", "product guide"],
    f"""<p>The {L(p)} listing includes rapid self-refilling water system.</p>
<p>The page does not explain the method. Do not invent a dock, a garden-hose fitting or a litre rating. Use clean water and any in-box steps. The first photo shows a round tank in the grip.</p>
<p>See the {L(p, "Volas electric water gun")}.</p>"""))

arts.append(a(p, 5, "Using the Volas Water Gun for Outdoor Summer Play",
    "water-gun-for-outdoor-summer-play", "outdoor electric water gun",
    "The listing says it is great for exciting outdoor summer play. Indoor use is not listed.",
    ["outdoor water gun", "summer water blaster", "Volas water gun", "Best sellers", "garden play", "electric water toy", "how-to", "LED blaster", "buying guide", "water play"],
    f"""<p>The {L(p)} listing ends with great for exciting outdoor summer play.</p>
<p>Keep play outside unless a later booklet says otherwise. The page does not set a pool, beach or garden rule. Do not spray toward faces or electrical sockets. Exciting is marketing language.</p>
<p>Review the {L(p, "Volas water gun listing")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Electric Water Gun Is For",
    "who-the-electric-water-gun-is-for", "who an electric water gun is for",
    "It suits someone who wants an automatic outdoor water blaster with a listed LED effect and can accept missing age and tank details.",
    ["who needs a water gun", "electric water blaster", "Volas water gun", "Best sellers", "summer toy", "buying guide", "default variant", "outdoor play", "LED water toy", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a powered water blaster for outdoor play and the photo shape is what you expect.</p>
<p>It is a weaker fit if you need a published age mark, a tank size or a spare-battery option. Those are not on the page. Child-safe construction is not a substitute for supervision.</p>
<p>Open the {L(p, "Volas water gun")} in Best sellers.</p>"""))

arts.append(a(p, 7, "What Child-Safe Construction Means on This Listing",
    "what-child-safe-water-gun-listing-means", "child-safe water gun listing",
    "The listing says sturdy and child-safe construction. No age, standard or test report is published.",
    ["child-safe water gun", "sturdy water blaster", "Volas water gun", "Best sellers", "listed safety wording", "honest listing", "outdoor toy", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes sturdy and child-safe construction.</p>
<p>That is merchant wording. The page does not name an age, a standard or a material. Adults should still decide who uses a powered water blaster and watch play. This article will not invent an age grade.</p>
<p>Read the {L(p, "Volas water gun details")}.</p>"""))

arts.append(a(p, 8, "What the Volas Water Gun Listing Does Not Specify",
    "what-water-gun-listing-omits", "electric water gun specifications",
    "No tank size, charge time, range, age or battery type is published.",
    ["water gun specifications", "missing water gun details", "Volas water gun", "Best sellers", "buying checklist", "honest listing", "electric blaster", "default variant", "outdoor toy", "product guide"],
    f"""<p>The {L(p)} page does not list litres, a USB type, a spray distance, an age or a weight.</p>
<p>It does list automatic spray, an LED flame light, self-refilling, child-safe construction and outdoor summer play. Shop those bullets and the photo.</p>
<p>See the {L(p, "Volas electric water gun page")}.</p>"""))

arts.append(a(p, 9, "Filling the Volas Self-Refill Water Gun",
    "filling-self-refill-electric-water-gun", "how to fill an electric water gun",
    "Use clean water. The listing names a self-refilling system but does not give fill steps.",
    ["fill a water gun", "self-refill blaster", "Volas water gun", "Best sellers", "how-to", "clean water", "outdoor toy", "electric water toy", "grip tank photo", "product guide"],
    f"""<p>The {L(p)} listing names a rapid self-refilling water system. It does not print the steps.</p>
<p>Use clean tap water. The first photo shows a round tank in the grip; that is the reservoir you can see. Do not add soap or dye unless a booklet says you may. Empty the tank after play if you store it.</p>
<p>Open the {L(p, "Volas water gun")}.</p>"""))

arts.append(a(p, 10, "What the Volas Water Gun Photo Shows",
    "what-volas-water-gun-photo-shows", "electric water gun photo",
    "The first photo is a clear-and-black pistol-shaped blaster with a round grip tank. SUPER is visible on the body.",
    ["water gun photo", "what the blaster looks like", "Volas water gun", "Best sellers", "pistol water toy", "clear tank", "buying visual", "LED toy", "default variant", "product guide"],
    f"""<p>The first {L(p)} photo shows a clear-and-black pistol-shaped water blaster with a round tank in the grip and the word SUPER on the side.</p>
<p>That is the shape to compare with the listing. The page does not name a colour option. Light-effect play is listed; the still photo does not show the LED on.</p>
<p>Look at the {L(p, "Volas water gun image")}.</p>"""))

p = KAR
arts.append(a(p, 1, "How to Use the Volas Bluetooth Karaoke Speaker",
    "how-to-use-bluetooth-karaoke-speaker", "how to use a karaoke speaker",
    "Pair the listed Bluetooth speaker, use the included wireless microphone, and treat IPX7 as the written water rating.",
    ["karaoke speaker", "how to use a karaoke speaker", "Volas karaoke", "Bluetooth speaker", "wireless microphone", "Electrics", "IPX7 speaker", "portable karaoke", "buying guide", "rechargeable speaker"],
    f"""<p>The {L(p)} is listed with 360° surround sound, a wireless karaoke microphone included, IPX7 waterproof and durable design, Bluetooth, FM radio and TF card compatibility, plus a portable rechargeable battery with LED lighting. There is one default variant.</p>
<p>The page does not name a pairing code or an app. Use the in-box steps to charge and connect. IPX7 is the written rating; the page does not say you can submerge it for a set time.</p>
<p>See the {L(p, "Volas karaoke speaker")} in Electrics.</p>"""))

arts.append(a(p, 2, "The Wireless Microphone Included With the Volas Karaoke Speaker",
    "wireless-microphone-included-karaoke", "karaoke speaker with microphone",
    "The listing says a wireless karaoke microphone is included. It does not name a spare mic or a charging dock.",
    ["wireless karaoke microphone", "speaker with mic", "Volas karaoke", "Electrics", "included microphone", "portable karaoke", "buying guide", "Bluetooth karaoke", "default variant", "product guide"],
    f"""<p>The {L(p)} listing says wireless karaoke microphone included.</p>
<p>The first photo shows one cream microphone beside the speaker. The page does not say how the mic charges or whether a second mic is in the box. Do not invent a range in metres.</p>
<p>Open the {L(p, "Volas karaoke page")}.</p>"""))

arts.append(a(p, 3, "What IPX7 Means on the Volas Karaoke Speaker Listing",
    "what-ipx7-means-karaoke-speaker", "IPX7 waterproof karaoke speaker",
    "The listing says IPX7 waterproof and durable design. It does not publish a test time or a swimming use.",
    ["IPX7 speaker", "waterproof karaoke speaker", "Volas karaoke", "Electrics", "durable speaker", "listed water rating", "portable speaker", "buying guide", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes IPX7 waterproof and durable design.</p>
<p>IPX7 is the rating written on the page. This article will not add a depth or a minute count. Keep charging ports dry unless a booklet says otherwise. Durable is listing copy, not a drop-test score.</p>
<p>Read the {L(p, "Volas karaoke details")}.</p>"""))

arts.append(a(p, 4, "Bluetooth, FM and TF Card on the Volas Karaoke Speaker",
    "karaoke-speaker-bluetooth-fm-tf", "Bluetooth FM TF karaoke speaker",
    "The listing names Bluetooth, FM radio and TF card compatibility. It does not name a Bluetooth version or a card size.",
    ["Bluetooth karaoke", "FM radio speaker", "TF card speaker", "Volas karaoke", "Electrics", "portable speaker", "listed inputs", "buying guide", "wireless speaker", "product guide"],
    f"""<p>The {L(p)} listing includes Bluetooth, FM radio and TF card compatibility.</p>
<p>No Bluetooth version, FM region or TF (microSD) size is published. Do not invent a 32GB limit. Pairing steps are not on the page.</p>
<p>See the {L(p, "Volas karaoke speaker listing")}.</p>"""))

arts.append(a(p, 5, "The Listed Rechargeable Battery and LED Lighting",
    "karaoke-speaker-battery-and-led", "rechargeable karaoke speaker LED",
    "The listing says a portable rechargeable battery with LED lighting. Charge time and play time are not published.",
    ["rechargeable karaoke speaker", "LED speaker", "Volas karaoke", "Electrics", "portable battery", "listed lighting", "buying guide", "wireless speaker", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes a portable rechargeable battery with LED lighting.</p>
<p>No hour rating or charger type is published. The first photo does not show the LEDs on. Charge it with any cable described in the box, not with an invented wattage.</p>
<p>Open the {L(p, "Volas karaoke page")}.</p>"""))

arts.append(a(p, 6, "What 360° Surround Means on the Volas Karaoke Listing",
    "what-360-surround-karaoke-means", "360 surround karaoke speaker",
    "The listing says 360° surround sound for an immersive experience. It does not name a wattage or a speaker count.",
    ["360 surround speaker", "immersive karaoke", "Volas karaoke", "Electrics", "portable sound", "listed audio", "buying guide", "Bluetooth speaker", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing opens with 360° surround sound for an immersive experience.</p>
<p>That is audio marketing on the page, not a watt or driver count. The first photo is a small cube speaker. Immersive is not a room-size promise.</p>
<p>Read the {L(p, "Volas karaoke details")}.</p>"""))

arts.append(a(p, 7, "Who the Volas Karaoke Speaker Is For",
    "who-the-karaoke-speaker-is-for", "who a portable karaoke speaker is for",
    "It suits someone who wants a small portable speaker with a listed wireless mic, Bluetooth, FM, TF card and IPX7 line.",
    ["who needs a karaoke speaker", "portable karaoke", "Volas karaoke", "Electrics", "speaker with mic", "buying guide", "IPX7", "default variant", "Bluetooth karaoke", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a compact karaoke set and can work from the listed Bluetooth, mic, FM, TF and IPX7 lines.</p>
<p>It is a weaker fit if you need published watts, a battery hour or two microphones. Those are not on the page.</p>
<p>See the {L(p, "Volas karaoke speaker")} in Electrics.</p>"""))

arts.append(a(p, 8, "What the Volas Karaoke Listing Does Not Include",
    "what-karaoke-listing-omits", "karaoke speaker specifications",
    "No wattage, battery hours, Bluetooth version, TF size or charge-port type is published.",
    ["karaoke specifications", "missing speaker details", "Volas karaoke", "Electrics", "buying checklist", "honest listing", "portable speaker", "default variant", "IPX7", "product guide"],
    f"""<p>The {L(p)} page does not list watts, play time, a Bluetooth version, a card capacity or a USB type.</p>
<p>It does list 360° surround wording, a wireless mic, IPX7, Bluetooth, FM, TF card and a rechargeable battery with LED lighting. Shop those facts.</p>
<p>Open the {L(p, "Volas karaoke details")}.</p>"""))

arts.append(a(p, 9, "Using the Volas Karaoke Speaker as a Portable Set",
    "using-portable-karaoke-speaker", "portable karaoke speaker use",
    "The listing frames it as portable and rechargeable. The first photo shows a small handled speaker and one mic.",
    ["portable karaoke set", "carry a karaoke speaker", "Volas karaoke", "Electrics", "handled speaker", "how-to", "wireless mic", "rechargeable speaker", "default variant", "product guide"],
    f"""<p>The {L(p)} is listed as portable, with a rechargeable battery. The first photo shows a small cream speaker with a tan handle and one microphone.</p>
<p>Carry it as that photo suggests. The page does not list a bag or a shoulder strap. Charge it before you take it out; hours are not published.</p>
<p>See the {L(p, "Volas karaoke speaker page")}.</p>"""))

arts.append(a(p, 10, "Pairing the Listed Bluetooth Karaoke Speaker",
    "pairing-volas-bluetooth-karaoke-speaker", "pair a Bluetooth karaoke speaker",
    "The listing names Bluetooth. It does not publish pairing steps, a PIN or compatible phones.",
    ["pair Bluetooth speaker", "connect karaoke speaker", "Volas karaoke", "Electrics", "wireless pairing", "how-to", "portable speaker", "listed Bluetooth", "buying guide", "product guide"],
    f"""<p>The {L(p)} listing includes Bluetooth compatibility.</p>
<p>Turn the speaker on using any in-box control, then pair from your phone’s Bluetooth list. The page does not name iOS, Android or a PIN. If pairing fails, the listing has no extra troubleshooting steps.</p>
<p>Read the {L(p, "Volas karaoke listing")}.</p>"""))

p = HAR
arts.append(a(p, 1, "What the Volas Rear-Leg Support Harness Listing Says",
    "what-rear-leg-harness-listing-says", "dog rear leg support harness",
    "The listing talks about hind-leg recovery and mobility support. That is not a veterinary treatment claim.",
    ["dog support harness", "rear leg harness", "Volas dog harness", "Pets collection", "mobility support", "denim harness", "buying guide", "adjustable dog harness", "honest listing", "pet walking"],
    f"""<p>The {L(p)} listing says it aids hind-leg recovery and mobility support, uses strong denim and flexible elastic webbing, has an adjustable fit for various dog sizes, is comfortable for everyday walks and offers secure assistance while allowing free movement.</p>
<p>Those are product-page lines, not a diagnosis or a recovery plan. Ask a veterinarian about your own dog. The first photo shows a wide band around a dog’s midsection, not a labelled rear-leg sling.</p>
<p>See the {L(p, "Volas dog harness")} in Pets.</p>"""))

arts.append(a(p, 2, "Denim and Elastic Webbing on the Volas Dog Harness",
    "denim-elastic-dog-harness-listing", "denim dog support harness",
    "The listing names strong denim and flexible elastic webbing. It does not name a denim weight or a wash cycle.",
    ["denim dog harness", "elastic webbing harness", "Volas dog harness", "Pets collection", "material listing", "support harness", "buying guide", "default variant", "pet walking", "product guide"],
    f"""<p>The {L(p)} listing includes strong denim and flexible elastic webbing.</p>
<p>No ounce weight, colour name or wash method is published. There is one default title. Use the photo for the grey band you can see, and the bullets for the named materials.</p>
<p>Open the {L(p, "Volas harness details")}.</p>"""))

arts.append(a(p, 3, "What Adjustable Fit Means on This Dog Harness Listing",
    "what-adjustable-dog-harness-fit-means", "adjustable dog support harness",
    "The listing says an adjustable fit for various dog sizes. No centimetre chart or size names are published.",
    ["adjustable dog harness", "dog harness sizes", "Volas dog harness", "Pets collection", "various sizes listing", "buying guide", "default variant", "mobility harness", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says adjustable fit for various dog sizes.</p>
<p>The page does not list Small, Medium or Large, or a chest measurement. There is one default variant. Measure your dog and compare the photo; if you cannot tell the fit, the listing does not add a chart.</p>
<p>See the {L(p, "Volas dog harness page")}.</p>"""))

arts.append(a(p, 4, "Using the Volas Harness on Everyday Walks",
    "dog-harness-for-everyday-walks", "dog support harness for walks",
    "The listing says comfortable support for everyday walks. It does not replace a lead or a vet’s advice.",
    ["dog harness walks", "everyday dog support", "Volas dog harness", "Pets collection", "mobility walks", "how-to", "adjustable harness", "buying guide", "pet walking", "product guide"],
    f"""<p>The {L(p)} listing includes comfortable support for everyday walks.</p>
<p>If you use it on a walk, check the fit, stay with your dog and use a lead as you normally would. The page does not say the harness replaces a collar or treats an injury. Comfortable is listing copy.</p>
<p>Read the {L(p, "Volas harness listing")}.</p>"""))

arts.append(a(p, 5, "Who the Volas Rear-Leg Support Harness Is For",
    "who-the-rear-leg-harness-is-for", "who a dog support harness is for",
    "It suits someone who wants a listed mobility-support harness and will check the photo fit, not treat the page as veterinary care.",
    ["who needs a dog harness", "mobility support harness", "Volas dog harness", "Pets collection", "buying guide", "adjustable fit", "default variant", "hind leg support listing", "pet walking", "product guide"],
    f"""<p>The {L(p)} may suit a dog owner who wants the listed denim-and-elastic support wrap and can judge the midsection band in the photo.</p>
<p>It is a weaker fit if you need a published size chart or a clinician’s device. The listing is not a treatment plan.</p>
<p>Open the {L(p, "Volas dog harness")} in Pets.</p>"""))

arts.append(a(p, 6, "What the Volas Dog Harness Listing Does Not Specify",
    "what-dog-harness-listing-omits", "dog harness size chart",
    "No size names, centimetre chart, wash method or weight limit is published.",
    ["dog harness specifications", "missing harness size", "Volas dog harness", "Pets collection", "buying checklist", "honest listing", "default variant", "mobility harness", "denim harness", "product guide"],
    f"""<p>The {L(p)} page does not list a size name, a chest chart, a dog-weight limit or a wash cycle.</p>
<p>It does list hind-leg recovery and mobility wording, denim and elastic webbing, adjustable fit, everyday walks and free movement. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas harness details")}.</p>"""))

arts.append(a(p, 7, "How to Check the Fit of the Volas Dog Harness",
    "how-to-check-dog-harness-fit", "check dog harness fit",
    "Compare your dog with the photo. The listing says adjustable but does not show the sliders.",
    ["check harness fit", "adjust dog harness", "Volas dog harness", "Pets collection", "how-to", "adjustable listing", "mobility support", "default variant", "pet walking", "product guide"],
    f"""<p>The {L(p)} listing says adjustable fit. The first photo is a wide grey band on a standing golden retriever.</p>
<p>Hold the product against your dog’s midsection and rear as the title suggests, and look for any sliders or fasteners in the other images. This article will not invent buckle steps. If the band is loose or cuts in, do not use it as shown.</p>
<p>Compare the {L(p, "Volas harness photos")}.</p>"""))

arts.append(a(p, 8, "Mobility Support Is Not a Treatment on This Listing",
    "harness-mobility-support-not-treatment", "dog mobility support harness",
    "Recovery and mobility lines are listing copy. They are not a cure, a diagnosis or a substitute for a veterinarian.",
    ["dog mobility support", "not a treatment", "Volas dog harness", "Pets collection", "honest listing", "hind leg wording", "buying guide", "vet advice", "support harness", "product guide"],
    f"""<p>The {L(p)} title and first bullet use injury recovery and hind-leg recovery language.</p>
<p>Those phrases are not used here as proven medical results. Do not delay veterinary care. The harness, if you buy it, is a listed support product with denim, elastic and an adjustable-fit line.</p>
<p>Read the {L(p, "Volas dog harness page")} for the written bullets only.</p>"""))

arts.append(a(p, 9, "What the Volas Harness Photo Shows",
    "what-dog-harness-photo-shows", "dog harness product photo",
    "The first photo shows a golden retriever with a wide grey band around the belly, not labelled rear-leg loops.",
    ["harness photo", "what the harness looks like", "Volas dog harness", "Pets collection", "buying visual", "midsection band", "golden retriever photo", "honest photo", "default variant", "product guide"],
    f"""<p>The first {L(p)} photo shows a golden retriever on a stand with a wide grey-and-black band around its midsection.</p>
<p>The title says rear-leg injury recovery support harness. The first photo does not label rear-leg openings. Use every product image, not this one frame alone, before you decide.</p>
<p>Look at the {L(p, "Volas harness images")}.</p>"""))

arts.append(a(p, 10, "Secure Assistance and Free Movement on the Listing",
    "harness-secure-assistance-free-movement", "dog harness free movement",
    "The listing says secure assistance while allowing free movement. It does not define how much movement.",
    ["secure dog harness", "free movement harness", "Volas dog harness", "Pets collection", "listed assistance", "everyday walks", "buying guide", "mobility wording", "adjustable harness", "product guide"],
    f"""<p>The {L(p)} listing says secure assistance while allowing free movement.</p>
<p>Those two ideas sit on the same line. The page does not define a range of motion or a lift handle. Watch your dog if you use it, and stop if the band rubs or slips.</p>
<p>Open the {L(p, "Volas dog harness")} in Pets.</p>"""))

p = EMS
arts.append(a(p, 1, "What the Volas EMS Foot Massage Pad Listing Says",
    "what-ems-foot-pad-listing-says", "EMS foot massage pad",
    "The listing names EMS microcurrent, pulse massage, acupressure wording and one-touch operation. That is not a medical treatment.",
    ["EMS foot pad", "foot massage pad", "Volas foot pad", "pulse massage", "microcurrent listing", "one-touch pad", "buying guide", "home use listing", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says EMS microcurrent technology, intelligent pulse massage, acupressure foot stimulation, portable home therapy and easy one-touch operation. There is one default variant.</p>
<p>Home therapy and acupressure are listing phrases, not a diagnosis or a proven medical result. Do not use this page as clinical advice. The first photo is a black square pad with two foot outlines and a top button.</p>
<p>See the {L(p, "Volas EMS foot pad")}.</p>"""))

arts.append(a(p, 2, "What the Volas Foot Pad Photos Show",
    "what-ems-foot-pad-photos-show", "foot massage pad photos",
    "The first photo is a black square pad with two outlined foot shapes. The file name mentions a balance board; the picture is a foot pad.",
    ["foot pad photo", "what the pad looks like", "Volas foot pad", "EMS pad", "buying visual", "square foot mat", "one-touch button", "honest photo", "default variant", "product guide"],
    f"""<p>The first {L(p)} photo shows a black square pad with two white-outlined foot shapes and a small control at the top edge.</p>
<p>The image file name mentions an ankle balance board. The picture itself is a foot pad, which matches the product title. Shop the photo you see, not the leftover file name.</p>
<p>Look at the {L(p, "Volas foot pad image")}.</p>"""))

arts.append(a(p, 3, "Who the Volas EMS Foot Massage Pad Is For",
    "who-the-ems-foot-pad-is-for", "who an EMS foot pad is for",
    "It suits someone who wants a listed one-touch foot pad and will treat pulse and therapy wording as consumer copy, not treatment.",
    ["who needs a foot pad", "EMS foot massager", "Volas foot pad", "buying guide", "home foot pad", "one-touch operation", "default variant", "pulse listing", "honest listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a portable foot pad with the listed one-touch and pulse lines, and the photo pad is what you expect.</p>
<p>It is a weaker fit if you need a published programme list, a medical-device statement or a size in centimetres. Those are not on the page. Skip it if a clinician has told you not to use electrical foot pads.</p>
<p>Open the {L(p, "Volas EMS foot pad page")}.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]

existing = {
    "what-rabbit-family-figurine-listing-says",
    "what-figurine-photos-show",
    "who-the-animal-figurine-is-for",
}
assert existing.isdisjoint(handles)

live = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))
live_handles = {n["handle"] for n in live}
overlap = live_handles.intersection(handles)
assert not overlap, overlap

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next3-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({
        "file": path.name,
        "title": art["title"],
        "handle": art["handle"],
        "product": prod,
        "slot": slot,
        "keyword": next(m["value"] for m in art["metafields"] if m["key"] == "primary_keyword"),
        "tags": art["tags"],
        "image": art["image"]["url"],
    })
    print(f"{i:02d}", art["handle"], "slot", slot, "tags", len(art["tags"]))

Path(OUT / "NEXT-003-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
