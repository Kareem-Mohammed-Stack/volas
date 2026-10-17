import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-002"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next2")
OUT.mkdir(parents=True, exist_ok=True)

CHEW = {
    "id": "gid://shopify/Product/16492627034461",
    "title": "Volas Pet Chew Toy with Food Dispenser",
    "handle": "pet-chew-toy-with-food-dispenser",
    "url": "https://www.volas.net/products/pet-chew-toy-with-food-dispenser",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0053_Vostara_Pet_Chew_Toy_with_Food_Dispenser.jpg?v=1788446308",
    "alt": "Golden puppy sitting behind red, green and orange textured chew balls",
}
RING = {
    "id": "gid://shopify/Product/16492627263837",
    "title": "Volas Smart Ring",
    "handle": "smart-ring",
    "url": "https://www.volas.net/products/smart-ring",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0011_Gemini_Generated_Image_lgrmadlgrmadlgrm.jpg?v=1788446100",
    "alt": "Black and metallic smart rings standing on a studio podium",
}
LICK = {
    "id": "gid://shopify/Product/16492627362141",
    "title": "Volas Silicone Pet Licking Slow Feeder Pad",
    "handle": "sollora-silicone-pet-licking-slow-feeder-pad",
    "url": "https://www.volas.net/products/sollora-silicone-pet-licking-slow-feeder-pad",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0040_Vostara_Silicone_Pet_Licking_Slow_Feeder_Pad.jpg?v=1788446014",
    "alt": "Blue square silicone lick pad with textured sections on a studio stand",
}
BAG = {
    "id": "gid://shopify/Product/16492627460445",
    "title": "Volas Handmade Woven Crossbody Bag",
    "handle": "sollora-handmade-woven-crossbody-bag",
    "url": "https://www.volas.net/products/sollora-handmade-woven-crossbody-bag",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0062_Vostara_Handmade_Woven_Crossbody_Bag.jpg?v=1788445975",
    "alt": "Small black crocheted handbag with a top handle on a studio stand",
}
PONY = {
    "id": "gid://shopify/Product/16492627525981",
    "title": "Volas Synthetic Hair Ponytail with Claw Clip",
    "handle": "sollora-synthetic-hair-ponytail-with-claw-clip",
    "url": "https://www.volas.net/products/sollora-synthetic-hair-ponytail-with-claw-clip",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0037_Vostara_Synthetic_Hair_Ponytail_with_Claw_Clip.jpg?v=1788445930",
    "alt": "Dark wavy ponytail hairpiece with a clip at the top",
}
FIG = {
    "id": "gid://shopify/Product/16492627624285",
    "title": "Volas Medieval Style Rabbit Family Figurine",
    "handle": "sollora-medieval-style-rabbit-family-figurine",
    "url": "https://www.volas.net/products/sollora-medieval-style-rabbit-family-figurine",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0058_Vostara_Medieval_Style_Rabbit_Family_Figurine.jpg?v=1788445873",
    "alt": "Three small brown animal figurines on a studio stand",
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

p = CHEW
arts.append(a(p, 4, "Who the Volas Treat-Dispensing Chew Toy Is For",
    "who-the-treat-dispenser-chew-toy-is-for", "who a treat dispenser chew toy is for",
    "It suits someone who wants an interactive treat-dispensing chew toy in Red or Green and will supervise play.",
    ["who needs a chew toy", "treat dispenser toy", "Volas pet chew toy", "interactive dog toy", "Red or Green", "Pets collection", "supervised play", "bite-resistant toy", "food dispenser", "buying guide"],
    f"""<p>The {L(p)} is for a pet owner who wants one toy that dispenses treats and can be chewed, and who will stay nearby during play.</p>
<p>A good match: you want an interactive dispenser, Red or Green is enough choice, and you accept that no species, weight or treat size is listed. A weaker match: you need a published material name, dishwasher steps or a dental result. Those are not on the page.</p>
<p>Dental-health and anxiety lines are marketing copy. They are not used here as proven outcomes.</p>
<p>See the {L(p, "Volas chew toy options")} in Pets.</p>"""))

arts.append(a(p, 5, "How to Fill the Volas Pet Chew Toy Dispenser",
    "how-to-fill-treat-dispensing-chew-toy", "how to fill a treat dispensing chew toy",
    "Add treats or kibble that can move through the dispenser. The listing does not name a treat size or capacity.",
    ["fill a treat dispenser", "load chew toy", "Volas pet chew toy", "kibble dispenser", "interactive feeding", "Pets collection", "Red Green toy", "treat size", "how to fill", "food dispenser toy"],
    f"""<p>The {L(p)} is a chew toy with a food dispenser. Filling it is the first use step.</p>
<p>Add dry treats or kibble that can move through the opening. If nothing comes out, the pieces are probably too large. If they fall out immediately, they may be too small. The listing does not publish a capacity or a brand of treat.</p>
<p>Offer the Red or Green toy after you fill it, and watch your pet.</p>
<p>Open the {L(p, "Volas chew toy page")} to choose a colour.</p>"""))

arts.append(a(p, 6, "How to Supervise Play With the Volas Chew Toy",
    "how-to-supervise-chew-toy-play", "how to supervise chew toy play",
    "Stay with your pet, stop if the toy is damaged, and do not treat bite-resistant as indestructible.",
    ["supervise chew toy", "safe chew play", "Volas pet chew toy", "interactive toy safety", "Pets collection", "damaged toy", "bite-resistant", "treat dispenser", "pet play", "how-to"],
    f"""<p>The {L(p)} is listed as interactive and bite-resistant. That still means you should watch play.</p>
<p>Offer the filled toy, stay in the room, and take it away if a piece breaks off or the dispenser splits. Bite-resistant is not the same as unbreakable. The page does not replace a veterinarian if your pet swallows a fragment.</p>
<p>See the {L(p, "Volas pet chew toy")} before you buy Red or Green.</p>"""))

arts.append(a(p, 7, "What Bite-Resistant Means on the Volas Chew Toy",
    "what-bite-resistant-means-chew-toy", "what bite-resistant means on a chew toy",
    "The listing says durable bite-resistant material. It does not name the material or a hardness rating.",
    ["bite-resistant chew toy", "durable dog toy", "Volas pet chew toy", "chew toy material", "treat dispenser", "Pets collection", "not indestructible", "interactive toy", "Red or Green", "buying guide"],
    f"""<p>The {L(p)} listing includes durable bite-resistant material. No polymer name, thickness or test score is published.</p>
<p>Read that as a durability claim, not a promise the toy cannot break. Colour does not change the wording. Stop play if the toy is damaged.</p>
<p>Review the {L(p, "Volas chew toy listing")} if that is the product you want.</p>"""))

arts.append(a(p, 8, "How to Inspect and Store the Volas Chew Toy",
    "how-to-inspect-and-store-chew-toy", "how to inspect and store a chew toy",
    "Check the toy after play and store Red or Green as a pair. No wash method is listed.",
    ["store chew toy", "inspect dog toy", "Volas pet chew toy", "toy care", "Pets collection", "Red Green toy", "after play", "treat dispenser care", "no wash listed", "how-to"],
    f"""<p>The {L(p)} listing does not include a wash cycle. After play, look for cracks or loose pieces, empty leftover treats, and store the Red or Green toy dry.</p>
<p>Do not add dishwasher or sterilising steps that are not written. If the toy is damaged, stop using it.</p>
<p>Return to the {L(p, "Volas chew toy options")} if you want the other colour.</p>"""))

arts.append(a(p, 9, "Using the Volas Chew Toy for Indoor Play",
    "chew-toy-for-indoor-play", "chew toy for indoor play",
    "Use it as an interactive indoor treat toy. The listing does not set an outdoor or crate rule.",
    ["indoor chew toy", "treat toy at home", "Volas pet chew toy", "interactive indoor play", "Pets collection", "food dispenser", "Red or Green", "home enrichment", "supervised indoor", "how-to"],
    f"""<p>The {L(p)} is easy to use as an indoor interactive toy: fill it, offer it, and stay nearby.</p>
<p>The page does not say it floats, bounces for fetch or fits a crate. Keep play on a surface you can watch. Dental and anxiety claims are not used here.</p>
<p>Choose Red or Green on the {L(p, "Volas chew toy page")}.</p>"""))

arts.append(a(p, 10, "What the Volas Chew Toy Listing Does Not Specify",
    "what-chew-toy-listing-does-not-specify", "what the chew toy listing does not specify",
    "No species, weight range, treat size, material name or wash method is published. Shop only what is written.",
    ["chew toy specifications", "treat dispenser limits", "Volas pet chew toy", "missing product details", "Pets collection", "buying checklist", "Red Green options", "interactive toy", "honest listing", "pet toy guide"],
    f"""<p>Before you buy the {L(p)}, it helps to see the gaps as well as the bullets.</p>
<p>The page does not list a pet species or weight, a treat size, a material name, a wash method or a replacement guarantee. It does list a treat dispenser, bite-resistant language, interactive use and Red or Green.</p>
<p>If those written facts are enough, open the {L(p, "Volas pet chew toy")}.</p>"""))

p = RING
arts.append(a(p, 1, "How to Use the Volas Smart Ring",
    "how-to-use-volas-smart-ring", "how to use a smart ring",
    "Wear the ring, choose Black or Gold, and treat the listed heart-rate and wellness data as consumer readings, not a diagnosis.",
    ["smart ring", "how to use a smart ring", "Volas Smart Ring", "wearable ring", "Black or Gold", "wellness tracker", "Electrics", "everyday wearable", "Bluetooth ring", "buying guide"],
    f"""<p>The {L(p)} is a finger wearable listed with heart-rate, blood-oxygen and wellness data, sports modes, Bluetooth 5.3, a 7–9 day battery and 5ATM water resistance. Colours are Black and Gold.</p>
<p>Wear it on a finger where it sits securely. Pairing, app name and ring sizes are not on the page. The listed data are consumer wellness readings, not a medical diagnosis.</p>
<p>See the {L(p, "Volas Smart Ring options")} in Electrics and acessories.</p>"""))

arts.append(a(p, 2, "Black or Gold: Choosing a Volas Smart Ring Colour",
    "how-to-choose-smart-ring-colour", "how to choose smart ring colour",
    "Colour is the only option. Both colours share the same listed battery, Bluetooth and water-resistance lines.",
    ["smart ring colour", "black smart ring", "gold smart ring", "Volas Smart Ring", "choose ring colour", "wearable colour", "Electrics", "everyday ring", "Black or Gold", "buying guide"],
    f"""<p>The {L(p)} comes in Black and Gold only. No size selector is listed.</p>
<p>Colour changes the look. It does not change the listed 7–9 day battery, Bluetooth 5.3 or 5ATM line. If you need a ring size, that measurement is not on the page.</p>
<p>Choose a colour on the {L(p, "Volas Smart Ring colour options")}.</p>"""))

arts.append(a(p, 3, "What the Volas Smart Ring Listing Says It Monitors",
    "what-volas-smart-ring-monitors", "what the smart ring monitors",
    "The listing says heart rate, blood oxygen and wellness data. It does not publish accuracy scores or a clinical use.",
    ["smart ring heart rate", "blood oxygen ring", "wellness data", "Volas Smart Ring", "wearable monitor", "consumer tracker", "Electrics", "not a medical device", "everyday data", "buying guide"],
    f"""<p>The first bullet on the {L(p)} says it monitors heart rate, blood oxygen and wellness data.</p>
<p>That is the listed feature set. The page does not give accuracy ranges, a sampling rate or a medical-device statement. Do not use the ring as a substitute for clinical care.</p>
<p>Read the {L(p, "Volas Smart Ring details")} before you buy.</p>"""))

arts.append(a(p, 4, "What Bluetooth 5.3 Means on the Volas Smart Ring",
    "smart-ring-bluetooth-5-3", "smart ring Bluetooth 5.3",
    "The listing says fast Bluetooth 5.3 wireless connectivity. It does not name a phone app or compatible operating systems.",
    ["Bluetooth 5.3 ring", "smart ring connectivity", "Volas Smart Ring", "wireless wearable", "pair a smart ring", "Electrics", "phone connection", "Black Gold ring", "wearable tech", "product guide"],
    f"""<p>The {L(p)} listing includes fast Bluetooth 5.3 wireless connectivity.</p>
<p>That tells you the radio version named on the page. It does not name an app, a phone brand or iOS/Android support. If you need those details before you buy, they are not published here.</p>
<p>Open the {L(p, "Volas Smart Ring page")} for the written bullets.</p>"""))

arts.append(a(p, 5, "The Volas Smart Ring’s Listed 7–9 Day Battery",
    "smart-ring-battery-life", "smart ring 7 to 9 day battery",
    "The listing says long-lasting 7–9 day battery performance. Charge time and battery size are not published.",
    ["smart ring battery", "7 day battery ring", "Volas Smart Ring", "wearable battery life", "rechargeable ring", "Electrics", "everyday tracker", "Black or Gold", "battery claim", "product guide"],
    f"""<p>The {L(p)} listing says long-lasting 7–9 day battery performance.</p>
<p>That is a range on the page, not a lab report. Charge minutes, charger type and whether the ring can be used while charging are not listed. Colour does not change the battery sentence.</p>
<p>See the {L(p, "Volas Smart Ring listing")} if that range is enough for you.</p>"""))

arts.append(a(p, 6, "What 5ATM Water Resistance Means on the Volas Smart Ring",
    "what-5atm-means-smart-ring", "5ATM water resistant smart ring",
    "The listing says 5ATM water-resistant for everyday activities. It does not publish a swim or shower protocol.",
    ["5ATM smart ring", "water resistant ring", "Volas Smart Ring", "everyday water resistance", "wearable rating", "Electrics", "Black Gold ring", "daily wear", "listed rating", "buying guide"],
    f"""<p>The {L(p)} page says 5ATM water-resistant for everyday activities.</p>
<p>5ATM is the rating written on the listing. The page does not say you can swim, dive or shower with it, and it does not define everyday activities further. Do not invent a depth chart.</p>
<p>Review the {L(p, "Volas Smart Ring details")} for the full bullet list.</p>"""))

arts.append(a(p, 7, "What Sports Modes Are Listed on the Volas Smart Ring",
    "smart-ring-sports-modes", "smart ring sports modes",
    "The listing says diverse sports modes for active everyday use. It does not name those modes.",
    ["smart ring sports modes", "activity tracker ring", "Volas Smart Ring", "everyday sports", "wearable fitness", "Electrics", "wellness ring", "Black or Gold", "listed features", "product guide"],
    f"""<p>The {L(p)} listing includes diverse sports modes for active everyday use.</p>
<p>The modes themselves are not named. Do not assume running, cycling or gym presets. The ring is still the same Black or Gold wearable with the other listed bullets.</p>
<p>Open the {L(p, "Volas Smart Ring page")} if you can shop without a mode list.</p>"""))

arts.append(a(p, 8, "Who the Volas Smart Ring Is For",
    "who-the-volas-smart-ring-is-for", "who a smart ring is for",
    "It suits someone who wants a Black or Gold finger wearable with the listed wellness, Bluetooth and battery lines, and can accept missing size and app details.",
    ["who needs a smart ring", "Volas Smart Ring", "wearable shopper", "everyday tracker", "Electrics", "accessories", "Black Gold", "wellness ring", "buying guide", "consumer wearable"],
    f"""<p>The {L(p)} is for someone who wants a ring-shaped wearable and can work from the short listing.</p>
<p>It may suit you if Black or Gold is enough, and you want the listed wellness data, Bluetooth 5.3, 7–9 day battery and 5ATM line. It is a weaker fit if you need a published ring size, an app name or medical-grade accuracy.</p>
<p>See the {L(p, "Volas Smart Ring")} if that profile is you.</p>"""))

arts.append(a(p, 9, "What the Volas Smart Ring Page Does Not Include",
    "what-smart-ring-listing-omits", "what the smart ring listing does not include",
    "No ring size, app name, charger type or accuracy score is published.",
    ["smart ring specifications", "missing ring size", "Volas Smart Ring", "wearable limits", "app not listed", "Electrics", "buying checklist", "Black Gold options", "honest listing", "product guide"],
    f"""<p>The {L(p)} page is short. Besides colour, it does not list ring sizes, an app, a charger, sensors by name or accuracy figures.</p>
<p>What it does list: heart rate, blood oxygen and wellness data; sports modes; Bluetooth 5.3; 7–9 day battery; 5ATM water resistance; Black and Gold.</p>
<p>Buy from those written facts on the {L(p, "Volas Smart Ring product page")}.</p>"""))

arts.append(a(p, 10, "Wearing the Volas Smart Ring Day to Day",
    "wearing-volas-smart-ring-day-to-day", "wearing a smart ring day to day",
    "Wear it as an everyday finger device. Use the listed 5ATM and battery lines without adding unlisted sport or swim rules.",
    ["everyday smart ring", "wear a smart ring", "Volas Smart Ring", "daily wearable", "Electrics", "Black or Gold", "7-9 day battery", "5ATM everyday", "wellness ring", "how-to"],
    f"""<p>The {L(p)} is framed for everyday use: wellness data, sports modes, a multi-day battery and 5ATM for everyday activities.</p>
<p>Put it on a finger that holds it securely. Charge it according to any booklet in the box; the page does not name a cable. Do not treat it as a clinical monitor.</p>
<p>Choose Black or Gold on the {L(p, "Volas Smart Ring page")}.</p>"""))

p = LICK
arts.append(a(p, 1, "How to Use the Volas Silicone Licking Slow Feeder Pad",
    "how-to-use-silicone-lick-pad", "how to use a silicone lick pad",
    "Press the suction base onto a smooth surface, add treats or food, and stay with your pet. One default variant is listed.",
    ["lick mat", "slow feeder pad", "how to use a lick mat", "Volas lick pad", "silicone feeder", "Pets collection", "suction lick mat", "treat enrichment", "food-grade silicone", "pet feeding"],
    f"""<p>The {L(p)} is a silicone pad with a suction base, listed for treats and mealtime enrichment and described as easy to clean and reusable.</p>
<ol>
<li>Press the suction base onto a clean, smooth surface.</li>
<li>Add treats or food the grooves can hold. No food type is named on the page.</li>
<li>Stay with your pet. The listing does not replace supervision.</li>
</ol>
<p>See the {L(p, "Volas lick pad details")} in Pets.</p>"""))

arts.append(a(p, 2, "What Food-Grade Silicone Means on the Volas Lick Pad",
    "what-food-grade-silicone-lick-pad-means", "food grade silicone lick mat",
    "The listing says premium food-grade silicone. It does not name a certification or a dishwasher cycle.",
    ["food grade silicone", "silicone lick mat", "Volas lick pad", "pet feeding mat", "Pets collection", "slow feeder", "material listing", "reusable pad", "treat mat", "buying guide"],
    f"""<p>The {L(p)} listing includes premium food-grade silicone material.</p>
<p>That is the material language on the page. No brand of silicone, BPA statement or test certificate is published. Easy to clean is a separate bullet, without a wash temperature.</p>
<p>Open the {L(p, "Volas silicone lick pad page")}.</p>"""))

arts.append(a(p, 3, "How the Volas Lick Pad Suction Base Is Listed",
    "how-lick-pad-suction-base-works", "lick mat suction base",
    "The listing says a strong and secure suction base. Press it onto a smooth surface and check it before you add food.",
    ["suction lick mat", "non-slip lick pad", "Volas lick pad", "secure feeder", "Pets collection", "slow feeder pad", "place a lick mat", "silicone suction", "mealtime enrichment", "how-to"],
    f"""<p>The {L(p)} listing says strong and secure suction base.</p>
<p>Press the pad onto a smooth, dry surface and tug gently before you add food. The page does not name bath tiles, crates or glass. If the pad will not hold, use a flatter cleaner surface rather than inventing a mount.</p>
<p>See the {L(p, "Volas lick pad")} in Pets.</p>"""))

arts.append(a(p, 4, "Using the Volas Lick Pad for Treats and Mealtime",
    "lick-pad-for-treats-and-meals", "lick mat for treats and meals",
    "The listing says it is ideal for treats and mealtime enrichment. No recipe or portion size is published.",
    ["lick mat treats", "slow feeder meals", "Volas lick pad", "mealtime enrichment", "Pets collection", "silicone feeder", "spreadable food", "reusable pad", "pet enrichment", "how-to"],
    f"""<p>The {L(p)} is listed as ideal for treats and mealtime enrichment.</p>
<p>Spread food or treats into the surface, then let your pet lick. The page does not name peanut butter, yoghurt or a freeze step. Use food that is safe for your pet; ask a veterinarian if you need diet advice. Healthier-eating marketing is not treated as a proven result here.</p>
<p>Review the {L(p, "Volas slow feeder pad")}.</p>"""))

arts.append(a(p, 5, "How to Clean the Volas Easy-Clean Lick Pad",
    "how-to-clean-silicone-lick-pad", "how to clean a lick mat",
    "The listing says easy to clean and reusable. It does not publish dishwasher, temperature or soap rules.",
    ["clean a lick mat", "wash silicone feeder", "Volas lick pad", "easy clean pad", "Pets collection", "reusable lick mat", "slow feeder care", "food-grade silicone", "after feeding", "how-to"],
    f"""<p>The {L(p)} listing says easy to clean and reusable.</p>
<p>After use, remove leftover food and wash the pad. The page does not say dishwasher-safe or give a water temperature. Do not add those steps. Dry it before the next use.</p>
<p>Open the {L(p, "Volas lick pad page")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Silicone Lick Pad Is For",
    "who-the-silicone-lick-pad-is-for", "who a lick mat is for",
    "It suits someone who wants a suctioned silicone pad for treats or slower mealtimes and will supervise.",
    ["who needs a lick mat", "slow feeder pad", "Volas lick pad", "Pets collection", "silicone feeder", "treat enrichment", "default variant", "buying guide", "reusable pad", "pet feeding"],
    f"""<p>The {L(p)} is for a pet owner who wants a flat silicone feeder with suction, not a chew-dispenser toy.</p>
<p>There is one default variant. It may suit you if food-grade silicone, a suction base and easy-clean language are enough. It is a weaker fit if you need a listed size in centimetres or a dishwasher mark.</p>
<p>See the {L(p, "Volas lick pad")} in Pets.</p>"""))

arts.append(a(p, 7, "Volas Lick Pad or Chew Dispenser: Which Listing Matches",
    "lick-pad-or-chew-dispenser", "lick mat vs treat dispenser",
    "The lick pad is a suctioned silicone surface. The chew toy is a treat-dispensing chew body. They are different Pets products.",
    ["lick mat vs chew toy", "slow feeder or dispenser", "Volas lick pad", "Pets collection", "treat enrichment", "food-grade silicone", "suction pad", "buying comparison", "pet feeding", "product guide"],
    f"""<p>The {L(p)} is a silicone pad with suction for treats and mealtime enrichment.</p>
<p>A chew toy with a food dispenser is a different Volas product. If you want a flat lick surface, stay with this pad. If you want a chewable dispenser, that is not this listing.</p>
<p>Open the {L(p, "Volas silicone lick pad")} when you want the pad.</p>"""))

arts.append(a(p, 8, "What the Volas Lick Pad Listing Does Not Specify",
    "what-lick-pad-listing-omits", "what the lick pad listing does not specify",
    "No size in centimetres, dishwasher mark, freeze instruction or pet weight is published.",
    ["lick mat specifications", "slow feeder limits", "Volas lick pad", "missing details", "Pets collection", "buying checklist", "silicone pad", "honest listing", "treat mat", "product guide"],
    f"""<p>The {L(p)} page does not give a width, a dishwasher icon, a freeze time or a pet size.</p>
<p>It does list food-grade silicone, a suction base, treats and mealtime enrichment, and easy-clean reusable use. Shop those facts only.</p>
<p>Read the {L(p, "Volas lick pad details")}.</p>"""))

arts.append(a(p, 9, "What Reusable Means on the Volas Lick Pad",
    "what-reusable-lick-pad-means", "reusable lick mat",
    "The listing says reusable as well as easy to clean. It does not give a reuse count.",
    ["reusable lick mat", "silicone feeder reuse", "Volas lick pad", "Pets collection", "easy clean", "slow feeder pad", "food-grade silicone", "everyday pad", "treat mat", "buying guide"],
    f"""<p>The {L(p)} listing pairs easy to clean with a reusable design.</p>
<p>That means you are meant to wash it and use it again. No reuse count or warranty is published. Inspect the suction and surface; stop if the pad is torn.</p>
<p>See the {L(p, "Volas silicone lick pad")}.</p>"""))

arts.append(a(p, 10, "Where to Place the Volas Suction Lick Pad",
    "where-to-place-suction-lick-pad", "where to put a lick mat",
    "Use a smooth surface that holds the listed suction base, then add food. Specific rooms are not named.",
    ["place a lick mat", "suction feeder", "Volas lick pad", "Pets collection", "slow feeder setup", "smooth surface", "mealtime pad", "silicone suction", "how-to", "treat enrichment"],
    f"""<p>Place the {L(p)} where the suction base can hold: a smooth, clean surface you can watch.</p>
<p>The listing does not name a bath, crate or floor. If suction fails, move the pad rather than adding unlisted clips. Add food after the pad is stable.</p>
<p>Open the {L(p, "Volas lick pad page")}.</p>"""))

p = BAG
arts.append(a(p, 1, "What the Volas Woven Crossbody Listing Actually Includes",
    "what-woven-crossbody-listing-includes", "handmade woven crossbody bag listing",
    "The page describes a handmade crossbody bag and also says a complete DIY crochet kit is included. Check the photos before you decide.",
    ["woven crossbody bag", "DIY crochet kit", "handmade bag", "Volas woven bag", "what is included", "acessories", "White Black Yellow Navy", "buying guide", "honest listing", "crossbody bag"],
    f"""<p>The {L(p)} listing contains two ideas at once: beautiful handmade craftsmanship and a complete DIY crochet kit, plus a stylish crossbody design.</p>
<p>The first photo shows a finished small black crocheted bag with a top handle, not a visible long crossbody strap. The page does not say whether you receive a finished bag, a kit, or both. Look at the remaining photos and the colours White, Black, Yellow and Navy before you order.</p>
<p>Open the {L(p, "Volas woven crossbody page")} and read both the bullets and the images.</p>"""))

arts.append(a(p, 2, "How to Choose a Colour for the Volas Woven Crossbody Bag",
    "how-to-choose-woven-bag-colour", "woven bag colour options",
    "Colour is White, Black, Yellow or Navy. The handmade and DIY-kit lines are written for the product, not per colour.",
    ["woven bag colour", "navy crossbody", "yellow woven bag", "black crossbody bag", "white woven bag", "Volas woven bag", "choose bag colour", "acessories", "four colours", "buying guide"],
    f"""<p>The {L(p)} has four colours: White, Black, Yellow and Navy.</p>
<p>Pick the colour you will actually carry. The listing does not give different sizes or kit contents by colour. The handmade and DIY-kit sentences stay the same.</p>
<p>Select a colour on the {L(p, "Volas woven bag colour options")}.</p>"""))

arts.append(a(p, 3, "How to Wear the Volas Woven Crossbody Design",
    "how-to-wear-woven-crossbody-bag", "how to wear a crossbody bag",
    "A crossbody sits across the torso. The listing does not say whether the strap is adjustable.",
    ["how to wear a crossbody", "woven crossbody bag", "Volas woven bag", "everyday bag", "acessories", "lightweight bag", "hands-free bag", "White Black Yellow Navy", "wear a bag", "how-to"],
    f"""<p>The {L(p)} is listed as a stylish, elegant crossbody that is lightweight and convenient for everyday use.</p>
<p>Wear a crossbody with the strap across the body so the bag sits at the hip or waist. The page does not publish strap length or say the strap adjusts. Check the photos for the strap you will actually get.</p>
<p>See the {L(p, "Volas woven crossbody bag")}.</p>"""))

arts.append(a(p, 4, "Using the Volas Woven Bag for Everyday Carry",
    "woven-bag-for-everyday-carry", "everyday woven crossbody",
    "The listing says lightweight and convenient for everyday use. Capacity and pocket layout are not published.",
    ["everyday crossbody", "lightweight woven bag", "Volas woven bag", "daily bag", "acessories", "convenient bag", "four colours", "handmade bag", "carry essentials", "buying guide"],
    f"""<p>The {L(p)} listing includes lightweight and convenient for everyday use, and perfect for every occasion.</p>
<p>That is lifestyle language, not a litre capacity or a pocket list. If you need to know whether a phone or bottle fits, the page does not say. Use the photos.</p>
<p>Choose a colour on the {L(p, "Volas woven bag page")}.</p>"""))

arts.append(a(p, 5, "Handmade Bag or DIY Crochet Kit: Reading the Volas Listing",
    "handmade-bag-or-diy-crochet-kit", "DIY crochet kit or finished bag",
    "Both phrases appear on the same page. Do not assume one and ignore the other.",
    ["DIY crochet kit", "handmade crossbody", "Volas woven bag", "kit or finished bag", "acessories", "crochet bag kit", "honest product page", "White Black Yellow Navy", "buying caution", "woven bag"],
    f"""<p>Two bullets on the {L(p)} sit side by side: handmade craftsmanship and complete DIY crochet kit included.</p>
<p>Those can describe different products. Until the merchant clarifies, treat both as listed and use the photos to see whether you are looking at a finished bag, yarn and hooks, or both. This guide will not pick one story.</p>
<p>Compare images on the {L(p, "Volas woven crossbody listing")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Woven Crossbody Is For",
    "who-the-woven-crossbody-is-for", "who a woven crossbody bag is for",
    "It suits someone who wants a lightweight crossbody in one of four colours and is willing to check whether the listing is a bag, a kit, or both.",
    ["who needs a crossbody", "woven bag shopper", "Volas woven bag", "acessories", "everyday bag", "DIY kit shopper", "four colours", "lightweight bag", "buying guide", "handmade look"],
    f"""<p>The {L(p)} may suit you if you want a lightweight crossbody look in White, Black, Yellow or Navy and you have checked the photos for bag versus kit.</p>
<p>It is a weaker fit if you need a published size, leather type or a guaranteed finished bag. Those are not cleanly specified.</p>
<p>Open the {L(p, "Volas woven bag")} if you can shop with that uncertainty resolved by the photos.</p>"""))

arts.append(a(p, 7, "White, Black, Yellow or Navy on the Volas Woven Bag",
    "woven-bag-white-black-yellow-navy", "woven bag colours UK",
    "Those four colours are the only variants. Occasion language is the same for each.",
    ["navy woven bag", "yellow crossbody", "black woven bag", "white crossbody", "Volas woven bag", "bag colours", "acessories", "colour options", "everyday colours", "buying guide"],
    f"""<p>The {L(p)} variants are White, Black, Yellow and Navy.</p>
<p>Perfect for every occasion is written once for the product. It does not assign Navy to evening or Yellow to summer. Choose the colour you will use most.</p>
<p>Pick a variant on the {L(p, "Volas woven crossbody options")}.</p>"""))

arts.append(a(p, 8, "What the Volas Woven Bag Page Does Not Specify",
    "what-woven-bag-listing-omits", "woven bag measurements",
    "No height, strap length, closure type or material weight is published.",
    ["crossbody bag size", "woven bag specifications", "Volas woven bag", "missing measurements", "acessories", "buying checklist", "strap length", "honest listing", "four colours", "product guide"],
    f"""<p>The {L(p)} page does not list centimetre measurements, strap adjustability, a zip or magnet, or yarn weight for the kit claim.</p>
<p>It does list four colours, everyday lightweight language, handmade wording and a DIY crochet kit line. Use the photos for shape.</p>
<p>Read the {L(p, "Volas woven bag details")} before you order.</p>"""))

arts.append(a(p, 9, "Carrying the Volas Woven Crossbody Hands-Free",
    "carrying-woven-crossbody-hands-free", "hands-free woven bag",
    "A crossbody is a hands-free shape. Confirm the strap in the photos, because adjustability is not listed.",
    ["hands-free bag", "crossbody everyday", "Volas woven bag", "lightweight carry", "acessories", "wear across body", "four colours", "convenient bag", "how-to", "woven bag"],
    f"""<p>The {L(p)} is described as a crossbody that is convenient for everyday use.</p>
<p>That shape is hands-free when the strap sits across the body. The listing does not say the strap is removable or adjustable. Check the first product photo for the strap you will wear.</p>
<p>See the {L(p, "Volas woven crossbody bag")}.</p>"""))

arts.append(a(p, 10, "Check the Photos Before You Buy the Volas Woven Bag",
    "check-photos-before-buying-woven-bag", "check woven bag photos",
    "Because the listing mentions both a handmade bag and a DIY kit, the photos are the best check before checkout.",
    ["woven bag photos", "product photo check", "Volas woven bag", "DIY or finished", "acessories", "buying caution", "four colours", "handmade listing", "crossbody photos", "product guide"],
    f"""<p>If you are considering the {L(p)}, look at every product image as well as the bullets.</p>
<p>Handmade bag copy and DIY crochet kit copy both appear. The first photo is a finished black top-handle bag. Photos decide whether you are comfortable ordering. Colour still has to be chosen from White, Black, Yellow and Navy.</p>
<p>Compare the {L(p, "Volas woven bag images and options")}.</p>"""))

p = PONY
arts.append(a(p, 1, "How to Put On the Volas Claw-Clip Ponytail",
    "how-to-put-on-claw-clip-ponytail", "how to put on a claw clip ponytail",
    "Tie your hair, open the claw clip and clamp it over the base. The listing does not name a hair length.",
    ["claw clip ponytail", "how to put on a ponytail extension", "Volas ponytail", "clip-on ponytail", "synthetic ponytail", "wavy hair piece", "hair how-to", "instant ponytail", "claw clip", "hairpiece"],
    f"""<p>The {L(p)} is listed with a secure, easy claw-clip attachment and a natural-looking wavy texture.</p>
<ol>
<li>Gather your own hair and secure it.</li>
<li>Open the claw clip.</li>
<li>Clamp it over the base of that hair so the clip grips.</li>
</ol>
<p>No colour or length option is listed. There is one default title.</p>
<p>See the {L(p, "Volas claw-clip ponytail page")}.</p>"""))

arts.append(a(p, 2, "What the Volas Synthetic Claw-Clip Ponytail Is",
    "what-synthetic-claw-clip-ponytail-is", "synthetic claw clip ponytail",
    "It is a synthetic wavy hairpiece with a claw clip, listed to add length and volume. No centimetre length is published.",
    ["synthetic ponytail", "claw clip hairpiece", "Volas ponytail", "wavy ponytail", "instant volume", "hair extension clip", "heat-resistant synthetic", "default variant", "buying guide", "ponytail piece"],
    f"""<p>The {L(p)} is a synthetic hair ponytail with a claw clip. The listing says it instantly boosts length and volume, looks wavy and is heat-resistant synthetic hair.</p>
<p>Those are product-page claims, not measured inches. There is no colour selector. Shop the photos for the shade and wave you see.</p>
<p>Open the {L(p, "Volas ponytail listing")}.</p>"""))

arts.append(a(p, 3, "What Heat-Resistant Means on the Volas Synthetic Ponytail",
    "what-heat-resistant-synthetic-ponytail-means", "heat resistant synthetic ponytail",
    "The listing says heat-resistant synthetic hair. It does not publish a temperature limit.",
    ["heat-resistant synthetic hair", "synthetic ponytail heat", "Volas ponytail", "claw clip piece", "styling synthetic", "wavy ponytail", "hair care", "buying guide", "default variant", "hairpiece"],
    f"""<p>The {L(p)} listing includes heat-resistant synthetic hair.</p>
<p>No maximum temperature is published. Do not invent a straightener setting. If you apply heat, stay conservative and follow any booklet in the box. The page does not require heat for everyday wear.</p>
<p>Read the {L(p, "Volas ponytail details")}.</p>"""))

arts.append(a(p, 4, "The Listed Wavy Texture on the Volas Ponytail",
    "volas-ponytail-wavy-texture", "wavy claw clip ponytail",
    "The listing says a natural-looking wavy hair texture. Judge the wave from the product photos.",
    ["wavy ponytail", "natural looking ponytail", "Volas ponytail", "claw clip wave", "synthetic texture", "hairpiece", "instant style", "buying guide", "default title", "clip-on pony"],
    f"""<p>The {L(p)} listing says natural-looking wavy hair texture.</p>
<p>Natural-looking is a description, not a blend guarantee for every hair colour. There is no colour option. Use the first product photo to judge the wave and shade.</p>
<p>See the {L(p, "Volas claw-clip ponytail")}.</p>"""))

arts.append(a(p, 5, "Who the Volas Claw-Clip Ponytail Is For",
    "who-the-claw-clip-ponytail-is-for", "who a claw clip ponytail is for",
    "It suits someone who wants a quick clip-on wavy synthetic ponytail and can accept one default variant.",
    ["who needs a ponytail piece", "claw clip ponytail", "Volas ponytail", "instant length", "synthetic hairpiece", "easy attachment", "buying guide", "wavy clip-on", "default variant", "hair accessory"],
    f"""<p>The {L(p)} may suit you if you want a claw-clip ponytail for extra length and volume and the photo shade works for you.</p>
<p>It is a weaker fit if you need a listed colour match, a measured length or a human-hair piece. Those are not on the page.</p>
<p>Open the {L(p, "Volas ponytail page")}.</p>"""))

arts.append(a(p, 6, "How to Take Off and Store the Volas Ponytail",
    "how-to-store-claw-clip-ponytail", "how to store a claw clip ponytail",
    "Open the clip, lift the piece off, and store it so the wave is not crushed. No wash method is listed.",
    ["store ponytail extension", "take off claw clip ponytail", "Volas ponytail", "hairpiece care", "synthetic storage", "claw clip", "wavy ponytail", "how-to", "default variant", "hair accessory"],
    f"""<p>To remove the {L(p)}, open the claw clip and lift it off your own hair.</p>
<p>Store it so the clip is closed on air or a stand and the wave is not flattened. The listing does not include a wash or conditioner method. Do not invent one.</p>
<p>Return to the {L(p, "Volas ponytail listing")} if you need the photos again.</p>"""))

arts.append(a(p, 7, "What the Volas Ponytail Listing Does Not Include",
    "what-ponytail-listing-omits", "ponytail length and colour",
    "No length in inches or centimetres, no colour selector and no weight are published.",
    ["ponytail specifications", "missing hair length", "Volas ponytail", "colour not listed", "claw clip piece", "buying checklist", "synthetic hairpiece", "honest listing", "default title", "product guide"],
    f"""<p>The {L(p)} page does not list length, colour, gram weight or a heat-temperature number.</p>
<p>It does list claw-clip attachment, wavy texture, heat-resistant synthetic hair and instant length and volume. Shop the photos plus those bullets.</p>
<p>Read the {L(p, "Volas ponytail details")}.</p>"""))

arts.append(a(p, 8, "How the Claw-Clip Attachment Is Listed to Work",
    "how-claw-clip-ponytail-attaches", "claw clip attachment ponytail",
    "The listing says secure and easy claw-clip attachment. Clamp it over hair you have already gathered.",
    ["claw clip attachment", "secure ponytail clip", "Volas ponytail", "easy clip-on", "how it attaches", "synthetic piece", "wavy pony", "how-to", "hairpiece", "instant ponytail"],
    f"""<p>The {L(p)} listing says secure and easy claw-clip attachment.</p>
<p>That is the fastening system: a claw clip, not a drawstring or wrap-around comb. Secure still depends on how well the clip grips your gathered hair. The page does not promise all-day hold for every hair type.</p>
<p>See the {L(p, "Volas claw-clip ponytail")}.</p>"""))

arts.append(a(p, 9, "When the Volas Ponytail Listing Says It Is For",
    "when-to-wear-claw-clip-ponytail", "ponytail for every occasion",
    "The listing says perfect for every occasion. That is occasion language, not a sports or swim rating.",
    ["ponytail for occasions", "everyday hairpiece", "Volas ponytail", "clip-on style", "wavy synthetic", "event hair", "buying guide", "claw clip pony", "instant volume", "hair accessory"],
    f"""<p>The {L(p)} listing ends with perfect for every occasion.</p>
<p>That is a general occasion line. It does not list gym, swimming or sleep use. Wear it when you want the clip-on wavy look shown in the photos.</p>
<p>Open the {L(p, "Volas ponytail page")}.</p>"""))

arts.append(a(p, 10, "Blending the Volas Ponytail With Your Own Hair",
    "blending-claw-clip-ponytail", "blend a claw clip ponytail",
    "There is no colour option. Use the product photo to judge whether the shade and wave will sit over your own hair.",
    ["blend ponytail extension", "match claw clip ponytail", "Volas ponytail", "synthetic shade", "wavy blend", "hairpiece tips", "default variant", "buying guide", "clip-on pony", "natural look"],
    f"""<p>The {L(p)} is sold as one default piece. You cannot pick a colour on the page.</p>
<p>Gather your hair, clamp the clip over the base, and hide the clip with your own hair if you can. If the photo shade is far from your hair, this listing does not offer another colour.</p>
<p>Compare the {L(p, "Volas ponytail photo")} before you buy.</p>"""))

p = FIG
arts.append(a(p, 1, "What the Volas Medieval Style Rabbit Family Figurine Listing Says",
    "what-rabbit-family-figurine-listing-says", "resin animal figurine",
    "The listing describes vintage medieval style, resin craftsmanship and an animal-family decoration. Check the photos; they show three small animal figures.",
    ["animal figurine", "resin ornament", "Volas figurine", "rabbit family decoration", "home ornament", "gift figurine", "medieval style listing", "room decoration", "buying guide", "display piece"],
    f"""<p>The {L(p)} listing says classic vintage medieval style, high-quality resin craftsmanship, a charming animal family decoration, a room addition and a gift choice.</p>
<p>There is one default variant. No height is published. Medieval style is the listing’s phrase; the photos show simple modern animal shapes, including a long-necked figure as well as rabbit-like figures. Shop both the words and the images.</p>
<p>Open the {L(p, "Volas figurine page")}.</p>"""))

arts.append(a(p, 2, "What the Volas Animal Figurine Photos Show",
    "what-figurine-photos-show", "animal figurine photos",
    "The first photo shows three small brown animal figures on a stand. That is what you should expect to compare with the rabbit-family title.",
    ["figurine photos", "animal ornaments", "Volas figurine", "what you get", "display set", "resin decoration", "home styling", "buying visual", "three figures", "product guide"],
    f"""<p>The first {L(p)} photo shows three small brown animal figures: one with antlers, and two with long ears, on a studio stand.</p>
<p>The title says rabbit family. The photo is wider than rabbits only. Use that photo, not an invented medieval scene, when you decide.</p>
<p>Look at the {L(p, "Volas figurine images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas Animal Family Figurine Is For",
    "who-the-animal-figurine-is-for", "who resin figurines are for",
    "It suits someone who wants a small animal decoration and accepts the listing’s resin, gift and room-decor language plus the photo set.",
    ["who buys figurines", "home decoration", "Volas figurine", "gift ornament", "resin animals", "room display", "buying guide", "default variant", "animal family", "shelf decor"],
    f"""<p>The {L(p)} may suit you if you want a small animal display piece and the photos look like what you want on a shelf.</p>
<p>It is a weaker fit if you need a measured size, a strictly medieval costume set or only rabbits. The page does not give centimetres, and the first photo includes a non-rabbit figure.</p>
<p>See the {L(p, "Volas figurine listing")} if the photos are enough.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]

existing = {
    "how-to-use-pet-chew-toy-food-dispenser",
    "how-to-choose-chew-toy-color",
    "how-a-treat-dispensing-chew-toy-works",
}
assert existing.isdisjoint(handles)

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next2-{i:02d}.json"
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

Path(OUT / "NEXT-002-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
