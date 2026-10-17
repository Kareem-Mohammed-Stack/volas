import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-011"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next11")
OUT.mkdir(parents=True, exist_ok=True)

HANGER = {
    "id": "gid://shopify/Product/16492633981277",
    "title": "Volas Aluminum Alloy Folding Pants Hanger",
    "handle": "aluminum-alloy-folding-pants-hanger",
    "url": "https://www.volas.net/products/aluminum-alloy-folding-pants-hanger",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0011_483766f2-bc2d-42cd-b39f-d1e76d0af23a_1.jpg?v=1788454059",
    "alt": "Gold folding bar hanger with two hooks and round holes",
}
TILLER = {
    "id": "gid://shopify/Product/16492633588061",
    "title": "Volas Handheld Electric Garden Tiller and Weeder",
    "handle": "handheld-electric-garden-tiller-and-weeder",
    "url": "https://www.volas.net/products/handheld-electric-garden-tiller-and-weeder",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0015_Gemini_Generated_Image_y16pfhy16pfhy16p.jpg?v=1788433953",
    "alt": "Three orange cordless garden tools including a tiller head and a long pole",
}
NECK = {
    "id": "gid://shopify/Product/16492634145117",
    "title": "Volas Adjustable Heating Massage Neck Pillow with Memory Foam",
    "handle": "vostora-adjustable-heating-massage-neck-pillow-with-memory-foam",
    "url": "https://www.volas.net/products/vostora-adjustable-heating-massage-neck-pillow-with-memory-foam",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0026_Vostora_Adjustable_Heating_Massage_Neck_Pillow_with_Memory_Foam.jpg?v=1788433487",
    "alt": "Grey contour neck pillow with an orange honeycomb panel",
}
CARRIER = {
    "id": "gid://shopify/Product/16492634308957",
    "title": "Volas pet Carrier Backpack for Small Dogs",
    "handle": "pet-carrier-backpack-for-small-dogps",
    "url": "https://www.volas.net/products/pet-carrier-backpack-for-small-dogps",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0054_Vostara_pet_Carrier_Backpack_for_Small_Dogs.jpg?v=1788432253",
    "alt": "Cream and brown front-carry pet bag with a bear pocket and leg holes",
}
BED = {
    "id": "gid://shopify/Product/16492634440029",
    "title": "Volas Round Fluffy Plush Pet Bed",
    "handle": "vostara-round-fluffy-plush-pet-bed",
    "url": "https://www.volas.net/products/vostara-round-fluffy-plush-pet-bed",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0042_Vostara_Round_Fluffy_Plush_Pet_Bed.jpg?v=1788432185",
    "alt": "Round grey plush pet bed with a cat lying in it",
}
NECKLACE = {
    "id": "gid://shopify/Product/16492634603869",
    "title": "Volas Solar System Pendant Necklace",
    "handle": "vostara-solar-system-pendant-necklace",
    "url": "https://www.volas.net/products/vostara-solar-system-pendant-necklace",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0010_Gemini_Generated_Image_r8rnl6r8rnl6r8rn.jpg?v=1788431670",
    "alt": "Round glass planet pendant on a silver chain",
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

p = HANGER
arts.append(a(p, 4, "Aluminium Alloy Build on the Pants Hanger",
    "pants-hanger-aluminium-alloy-build", "aluminium alloy pants hanger",
    "The listing says a strong and durable aluminium alloy build. A thickness is not published.",
    ["aluminium pants hanger", "alloy closet hanger", "Volas pants hanger", "Best sellers", "listed alloy", "buying guide", "default variant", "honest listing", "gold hanger", "product guide"],
    f"""<p>The {L(p)} listing includes a strong and durable aluminium alloy build.</p>
<p>Durable is listing copy. The first photo is a gold-coloured bar. No millimetre thickness is published.</p>
<p>See the {L(p, "Volas hanger details")}.</p>"""))

arts.append(a(p, 5, "Foldable Storage on the Pants Hanger",
    "foldable-pants-hanger-storage", "foldable closet pants hanger",
    "The listing says a foldable design for flexible storage. A folded size is not published.",
    ["foldable pants hanger", "folding closet hanger", "Volas pants hanger", "Best sellers", "listed fold", "buying guide", "default variant", "how-to", "space-saving", "product guide"],
    f"""<p>The {L(p)} listing includes a foldable design for flexible storage.</p>
<p>The first photo is the bar open with a hook at each end. This article will not invent a hinge. Fold it as any booklet describes when the rail is empty.</p>
<p>Read the {L(p, "Volas hanger listing")}.</p>"""))

arts.append(a(p, 6, "Multiple Garments on the Pants Hanger Listing",
    "pants-hanger-multiple-garments", "hanger for multiple pants",
    "Holds multiple pants and garments is listing copy. A garment count is not published.",
    ["multiple pants hanger", "garment hanger listing", "Volas pants hanger", "Best sellers", "honest listing", "buying guide", "default variant", "round holes", "listed capacity", "product guide"],
    f"""<p>The {L(p)} listing says it holds multiple pants and garments.</p>
<p>Multiple is listing copy. Count the holes on the first photo. This article will not invent how many trousers fit.</p>
<p>Look at the {L(p, "Volas hanger images")}.</p>"""))

arts.append(a(p, 7, "Space-Saving Closet Use on the Hanger",
    "pants-hanger-space-saving-closet", "space saving pants hanger",
    "Space-saving closet organisation is listing copy. A rail width is not published.",
    ["space-saving pants hanger", "closet organisation hanger", "Volas pants hanger", "Best sellers", "listed space", "buying guide", "default variant", "honest listing", "foldable", "product guide"],
    f"""<p>The {L(p)} listing says space-saving closet organisation.</p>
<p>Organisation is listing copy. Measure your rail before you hang the bar. A centimetre length is not published.</p>
<p>Open the {L(p, "Volas hanger page")}.</p>"""))

arts.append(a(p, 8, "What the Pants Hanger Listing Does Not Specify",
    "what-pants-hanger-listing-omits", "folding pants hanger specifications",
    "No bar length, hole count in writing or a weight limit is published.",
    ["hanger specifications", "missing hanger size", "Volas pants hanger", "Best sellers", "buying checklist", "honest listing", "default variant", "aluminium alloy", "foldable", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a written hole count or a kilogram limit.</p>
<p>It does list aluminium alloy, a foldable design, multiple garments and space-saving closet use. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas hanger details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Pants Hanger",
    "how-to-use-folding-pants-hanger", "how to use a folding pants hanger",
    "Hang the listed bar on a rail and use the holes for hangers. A weight limit is not published.",
    ["how to use pants hanger", "hang folding closet bar", "Volas pants hanger", "Best sellers", "how-to", "default variant", "buying guide", "round holes", "foldable", "product guide"],
    f"""<p>The {L(p)} is listed as a foldable closet hanger. One default variant is listed.</p>
<p>Hook one or both ends on a rail. Put other hangers through the holes if that is how you use it. Do not overload the bar.</p>
<p>Read the {L(p, "Volas hanger")}.</p>"""))

arts.append(a(p, 10, "Sleek Closet Accessory Wording on the Hanger",
    "pants-hanger-sleek-modern-wording", "sleek folding pants hanger",
    "Sleek and modern closet accessory is listing copy. Colour options are not published.",
    ["sleek pants hanger", "modern closet hanger", "Volas pants hanger", "Best sellers", "honest listing", "buying guide", "default variant", "listed look", "gold bar", "product guide"],
    f"""<p>The {L(p)} listing includes a sleek and modern closet accessory.</p>
<p>Sleek is listing copy. There is one default variant. The first photo is gold-coloured. This article will not invent other finishes.</p>
<p>Look at the {L(p, "Volas hanger images")}.</p>"""))

p = TILLER
arts.append(a(p, 1, "What the Garden Tiller Listing Says",
    "what-garden-tiller-listing-says", "handheld electric garden tiller",
    "The listing says cordless gardening, soil cultivation and weed removal, a compact lightweight tool, use in beds and pots, and a rechargeable design.",
    ["handheld garden tiller", "cordless weeder", "Volas garden tiller", "Electrics", "listed cordless", "buying guide", "default variant", "soil cultivation", "rechargeable tiller", "product guide"],
    f"""<p>The {L(p)} listing says powerful cordless gardening performance, quick soil cultivation and weed removal, compact lightweight handling, use for garden beds, pots and small areas, and a rechargeable design. It is in Electrics.</p>
<p>The first photo shows three orange cordless tools: a tiller head, a pointed bit and a long pole. That is more than one shape. There is one default variant.</p>
<p>See the {L(p, "Volas tiller page")}.</p>"""))

arts.append(a(p, 2, "What the Tiller Photos Show",
    "what-garden-tiller-photos-show", "cordless tiller product photo",
    "The first photo is three orange cordless tools with battery packs, including a bladed tiller head and a long pole.",
    ["tiller photo", "what the tiller looks like", "Volas garden tiller", "Electrics", "three tools in photo", "buying visual", "default variant", "honest photo", "orange tiller", "product guide"],
    f"""<p>The first {L(p)} photo shows an orange tiller with metal blades, a second orange body with a pointed bit and a third on a long black pole.</p>
<p>The page lists one default variant. This article will not invent a three-tool kit. Check later images for what arrives in the box.</p>
<p>Look at the {L(p, "Volas tiller images")}.</p>"""))

arts.append(a(p, 3, "Cordless Use on the Garden Tiller",
    "cordless-garden-tiller-listing", "cordless handheld garden tiller",
    "The listing says powerful cordless gardening performance. A run time is not published.",
    ["cordless garden tiller", "wireless weeder", "Volas garden tiller", "Electrics", "listed cordless", "buying guide", "default variant", "honest listing", "battery pack photo", "product guide"],
    f"""<p>The {L(p)} listing includes powerful cordless gardening performance.</p>
<p>Powerful is listing copy. The first photo shows battery packs on the handles. Hours of use are not published.</p>
<p>Read the {L(p, "Volas tiller listing")}.</p>"""))

arts.append(a(p, 4, "Soil and Weed Wording on the Tiller",
    "garden-tiller-soil-and-weed-wording", "electric tiller for weeds",
    "Quick soil cultivation and weed removal is listing copy, not a timed garden test.",
    ["soil tiller listing", "weed removal wording", "Volas garden tiller", "Electrics", "honest listing", "buying guide", "default variant", "listed cultivation", "handheld tiller", "product guide"],
    f"""<p>The {L(p)} listing says quick soil cultivation and weed removal.</p>
<p>Quick is listing copy. Use it on soil you are allowed to turn. Keep the blades away from buried cables and from hands.</p>
<p>Open the {L(p, "Volas tiller")}.</p>"""))

arts.append(a(p, 5, "Compact Lightweight Wording on the Tiller",
    "garden-tiller-compact-lightweight", "lightweight handheld tiller",
    "Compact, lightweight and easy to manoeuvre is listing copy. A kilogram weight is not published.",
    ["lightweight tiller", "compact garden tiller", "Volas garden tiller", "Electrics", "listed weight wording", "buying guide", "default variant", "honest listing", "handheld", "product guide"],
    f"""<p>The {L(p)} listing says compact, lightweight and easy to manoeuvre.</p>
<p>Those words are merchant copy. No kilogram figure is published. The long pole in the first photo is a different reach than the short handle.</p>
<p>See the {L(p, "Volas tiller details")}.</p>"""))

arts.append(a(p, 6, "Beds, Pots and Small Areas on the Listing",
    "garden-tiller-beds-pots-small-areas", "tiller for pots and beds",
    "The listing says it is ideal for garden beds, pots and small areas. A pot size is not published.",
    ["tiller for garden beds", "pot tiller listing", "Volas garden tiller", "Electrics", "listed uses", "buying guide", "default variant", "small garden", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for garden beds, pots and small areas.</p>
<p>Those places are listing copy. Judge the tiller head size from the photo next to your pots. This article will not invent a centimetre width.</p>
<p>Look at the {L(p, "Volas tiller page")}.</p>"""))

arts.append(a(p, 7, "Who the Garden Tiller Is For",
    "who-the-garden-tiller-is-for", "who a handheld tiller is for",
    "It may suit someone who wants the listed cordless tiller and can accept a missing run time.",
    ["who needs a garden tiller", "Volas garden tiller", "Electrics", "buying guide", "cordless", "default variant", "honest listing", "rechargeable", "small garden", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed handheld tiller and the orange photo looks like the size you can hold.</p>
<p>It is a weaker fit if you need a published run time or a confirmed kit list from the three tools in the first photo.</p>
<p>Read the {L(p, "Volas tiller listing")}.</p>"""))

arts.append(a(p, 8, "What the Tiller Listing Does Not Specify",
    "what-garden-tiller-listing-omits", "handheld tiller specifications",
    "No voltage in writing, run time, blade width or a kit list is published.",
    ["tiller specifications", "missing tiller size", "Volas garden tiller", "Electrics", "buying checklist", "honest listing", "default variant", "cordless", "rechargeable", "product guide"],
    f"""<p>The {L(p)} page does not list volts in the text, hours of use, a blade width or what is in the box.</p>
<p>It does list cordless use, soil and weed wording, compact handling and a rechargeable design. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas tiller details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Garden Tiller",
    "how-to-use-garden-tiller", "how to use a handheld tiller",
    "Charge the listed tool, then till soil as any booklet shows. A depth is not published.",
    ["how to use garden tiller", "start cordless tiller", "Volas garden tiller", "Electrics", "how-to", "default variant", "buying guide", "rechargeable", "weed removal", "product guide"],
    f"""<p>The {L(p)} is listed as rechargeable and cordless. One default variant is listed.</p>
<p>Charge it as labelled. Keep both hands on the handle. Do not use it on stone or near buried lines. Stop if the blades jam.</p>
<p>See the {L(p, "Volas tiller")}.</p>"""))

arts.append(a(p, 10, "Rechargeable Design on the Tiller Listing",
    "garden-tiller-rechargeable-design", "rechargeable garden tiller",
    "Rechargeable design for convenient gardening is listing copy. A charge time is not published.",
    ["rechargeable tiller", "charge garden tiller", "Volas garden tiller", "Electrics", "listed recharge", "buying guide", "default variant", "honest listing", "cordless", "product guide"],
    f"""<p>The {L(p)} listing includes a rechargeable design for convenient gardening.</p>
<p>Convenient is listing copy. Use the charger in the box. This article will not invent hours to a full charge.</p>
<p>Look at the {L(p, "Volas tiller images")}.</p>"""))

p = NECK
arts.append(a(p, 1, "What the Neck Pillow Listing Says",
    "what-neck-pillow-listing-says", "adjustable heating massage neck pillow",
    "The listing says ergonomic neck support, memory foam, adjustable height, heating and massage, and use at home, office and travel.",
    ["heating neck pillow", "memory foam neck pillow", "Volas neck pillow", "Best sellers", "adjustable pillow", "buying guide", "default variant", "listed massage", "travel pillow", "product guide"],
    f"""<p>The {L(p)} listing says ergonomic neck and cervical support, soft memory foam, adjustable height, heating and massage for relaxing comfort, and use for home, office and travel. It is in Best sellers.</p>
<p>Relaxing is listing copy, not a result here. The first photo is a grey contour pillow with an orange honeycomb panel.</p>
<p>See the {L(p, "Volas neck pillow page")}.</p>"""))

arts.append(a(p, 2, "What the Neck Pillow Photo Shows",
    "what-neck-pillow-photos-show", "neck pillow product photo",
    "The first photo is a grey contoured pillow with an orange top panel and a round control on one end.",
    ["neck pillow photo", "what the pillow looks like", "Volas neck pillow", "Best sellers", "grey orange pillow", "buying visual", "default variant", "honest photo", "contour pillow", "product guide"],
    f"""<p>The first {L(p)} photo shows a curved grey pillow, an orange quilted strip and a small round dial on the left end.</p>
<p>That matches a neck pillow shape. There is one default variant. Heating glow is not in this still.</p>
<p>Look at the {L(p, "Volas pillow images")}.</p>"""))

arts.append(a(p, 3, "Memory Foam Wording on the Neck Pillow",
    "neck-pillow-memory-foam-wording", "memory foam heating neck pillow",
    "Soft memory foam for enhanced comfort is listing copy. A foam density is not published.",
    ["memory foam neck pillow", "soft neck pillow listing", "Volas neck pillow", "Best sellers", "listed foam", "buying guide", "default variant", "honest listing", "adjustable", "product guide"],
    f"""<p>The {L(p)} listing includes soft memory foam for enhanced comfort.</p>
<p>Enhanced is listing copy. No density or a cover wash icon is published. Follow any care label in the box.</p>
<p>Read the {L(p, "Volas pillow listing")}.</p>"""))

arts.append(a(p, 4, "Adjustable Height on the Neck Pillow",
    "neck-pillow-adjustable-height", "adjustable height neck pillow",
    "The listing says adjustable height for a personalised fit. A centimetre range is not published.",
    ["adjustable neck pillow", "personalised pillow height", "Volas neck pillow", "Best sellers", "listed height", "buying guide", "default variant", "how-to", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes adjustable height for a personalised fit.</p>
<p>Personalised is listing copy. The first photo does not show how the height changes. Check later images or the booklet.</p>
<p>Open the {L(p, "Volas neck pillow")}.</p>"""))

arts.append(a(p, 5, "Heating and Massage Wording on the Pillow",
    "neck-pillow-heating-massage-wording", "heating massage neck pillow",
    "Heating and massage for relaxing comfort is listing copy, not a treatment result.",
    ["heating massage pillow", "relaxing pillow listing", "Volas neck pillow", "Best sellers", "honest listing", "buying guide", "default variant", "not a result", "listed heat", "product guide"],
    f"""<p>The {L(p)} listing says heating and massage for relaxing comfort.</p>
<p>Relaxing is listing copy. This article will not claim it treats neck pain. Use heat only as labelled and stop if it feels too hot.</p>
<p>See the {L(p, "Volas pillow details")}.</p>"""))

arts.append(a(p, 6, "Home, Office and Travel Use on the Pillow",
    "neck-pillow-home-office-travel", "travel heating neck pillow",
    "The listing says it is ideal for home, office and travel. A bag size is not published.",
    ["travel neck pillow", "office neck pillow", "Volas neck pillow", "Best sellers", "listed uses", "buying guide", "default variant", "home pillow", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for home, office and travel.</p>
<p>Those places are listing copy. A folded size is not published. Do not use heat in a moving car if a booklet says not to.</p>
<p>Look at the {L(p, "Volas pillow page")}.</p>"""))

arts.append(a(p, 7, "Who the Neck Pillow Is For",
    "who-the-neck-pillow-is-for", "who a heating neck pillow is for",
    "It may suit someone who wants the listed pillow and can accept a missing size.",
    ["who needs a neck pillow", "Volas neck pillow", "Best sellers", "buying guide", "memory foam", "default variant", "honest listing", "adjustable", "heating listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed contour pillow and the grey photo looks like the shape you want.</p>
<p>It is a weaker fit if you need a published size or a named heat setting. This article will not say it fixes a neck condition.</p>
<p>Read the {L(p, "Volas pillow listing")}.</p>"""))

arts.append(a(p, 8, "What the Neck Pillow Listing Does Not Specify",
    "what-neck-pillow-listing-omits", "heating neck pillow specifications",
    "No centimetre size, heat setting names or a power type is published.",
    ["neck pillow specifications", "missing pillow size", "Volas neck pillow", "Best sellers", "buying checklist", "honest listing", "default variant", "memory foam", "adjustable", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, named heat settings or mains versus battery power.</p>
<p>It does list memory foam, adjustable height, heating and massage wording and home, office and travel use. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas pillow details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Neck Pillow",
    "how-to-use-heating-neck-pillow", "how to use a heating neck pillow",
    "Place the listed pillow under the neck and use the control as labelled. Wear time is not published.",
    ["how to use neck pillow", "start heating neck pillow", "Volas neck pillow", "Best sellers", "how-to", "default variant", "buying guide", "adjustable", "massage listing", "product guide"],
    f"""<p>The {L(p)} is listed as adjustable with heating and massage. One default variant is listed.</p>
<p>Sit or lie so the contour is under your neck. Use the end control as any booklet shows. Do not sleep on high heat if the label says not to.</p>
<p>See the {L(p, "Volas neck pillow")}.</p>"""))

arts.append(a(p, 10, "Support Wording on the Neck Pillow Listing",
    "neck-pillow-support-wording-not-a-result", "ergonomic neck pillow listing copy",
    "Ergonomic neck and cervical support is listing copy, not a clinic result.",
    ["ergonomic pillow listing", "cervical support wording", "Volas neck pillow", "Best sellers", "honest listing", "buying guide", "default variant", "not a result", "listed support", "product guide"],
    f"""<p>The {L(p)} listing says ergonomic neck and cervical support.</p>
<p>Those words are merchant copy. This article will not claim it treats a spine condition. Shop the photo shape, not an invented medical result.</p>
<p>Look at the {L(p, "Volas pillow page")}.</p>"""))

p = CARRIER
arts.append(a(p, 1, "What the Pet Carrier Listing Says",
    "what-pet-carrier-backpack-listing-says", "pet carrier backpack small dogs",
    "The listing says a cozy secure fit, mesh panels, padded straps, a lightweight build and use for walks and trips.",
    ["pet carrier backpack", "small dog carrier", "Volas pet carrier", "Pets", "listed mesh", "buying guide", "default variant", "padded straps", "walks and trips", "product guide"],
    f"""<p>The {L(p)} listing says a cozy and secure pet-fit design, airy mesh panels, padded adjustable shoulder straps, a strong yet lightweight build, and use for walks, trips and everyday adventures. It is in Pets.</p>
<p>The first photo is a cream and brown front-carry bag with a bear pocket and leg holes, not a boxed backpack in that still.</p>
<p>See the {L(p, "Volas carrier page")}.</p>"""))

arts.append(a(p, 2, "What the Pet Carrier Photo Shows",
    "what-pet-carrier-photos-show", "dog carrier backpack photo",
    "The first photo is a cream front-carry bag with brown straps, a bear pocket and openings for legs.",
    ["carrier photo", "what the carrier looks like", "Volas pet carrier", "Pets", "bear pocket bag", "buying visual", "default variant", "honest photo", "front-carry", "product guide"],
    f"""<p>The first {L(p)} photo shows a soft bag with a drawstring top, mesh sides and a teddy-bear pocket.</p>
<p>The title says backpack. This still looks like a front-carry pouch. Check later images for a back-carry shape. There is one default variant.</p>
<p>Look at the {L(p, "Volas carrier images")}.</p>"""))

arts.append(a(p, 3, "Mesh Ventilation on the Pet Carrier",
    "pet-carrier-mesh-ventilation", "mesh pet carrier backpack",
    "The listing says airy mesh panels for better ventilation. A mesh size is not published.",
    ["mesh pet carrier", "ventilated dog carrier", "Volas pet carrier", "Pets", "listed mesh", "buying guide", "default variant", "honest listing", "small dog", "product guide"],
    f"""<p>The {L(p)} listing includes airy mesh panels for better ventilation.</p>
<p>Better is listing copy. Mesh is visible on the sides in the first photo. Do not cover the mesh while a pet is inside.</p>
<p>Read the {L(p, "Volas carrier listing")}.</p>"""))

arts.append(a(p, 4, "Padded Straps on the Pet Carrier",
    "pet-carrier-padded-shoulder-straps", "padded straps pet carrier",
    "The listing says padded adjustable shoulder straps. A strap length is not published.",
    ["padded pet carrier straps", "adjustable dog carrier", "Volas pet carrier", "Pets", "listed straps", "buying guide", "default variant", "how-to", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes padded adjustable shoulder straps.</p>
<p>The first photo shows brown straps. A centimetre length is not published. Adjust them before you put a pet in the bag.</p>
<p>Open the {L(p, "Volas carrier")}.</p>"""))

arts.append(a(p, 5, "Small Dogs on the Carrier Title",
    "pet-carrier-for-small-dogs", "carrier backpack for small dogs",
    "The title says small dogs. A weight limit is not published.",
    ["small dog carrier bag", "pet backpack listing", "Volas pet carrier", "Pets", "listed small dogs", "buying guide", "default variant", "honest listing", "no weight limit", "product guide"],
    f"""<p>The {L(p)} title says small dogs. The listing does not give a kilogram limit.</p>
<p>Measure your pet and the bag in later photos. This article will not invent a weight. Stay with a pet that can sit in the openings without strain.</p>
<p>See the {L(p, "Volas carrier details")}.</p>"""))

arts.append(a(p, 6, "Walks and Trips Wording on the Carrier",
    "pet-carrier-walks-and-trips", "pet carrier for walks and trips",
    "Great for walks, trips and everyday adventures is listing copy. Airline rules are not published.",
    ["walks pet carrier", "travel dog carrier listing", "Volas pet carrier", "Pets", "listed trips", "buying guide", "default variant", "honest listing", "everyday use", "product guide"],
    f"""<p>The {L(p)} listing says it is great for walks, trips and everyday adventures.</p>
<p>Great is listing copy. This page does not name airline cabin rules. Check your own travel rules before you pack a pet.</p>
<p>Look at the {L(p, "Volas carrier page")}.</p>"""))

arts.append(a(p, 7, "Who the Pet Carrier Is For",
    "who-the-pet-carrier-is-for", "who a small dog carrier is for",
    "It may suit someone with a small dog who wants the listed bag and can accept a missing weight limit.",
    ["who needs a pet carrier", "Volas pet carrier", "Pets", "buying guide", "small dog", "default variant", "honest listing", "mesh panels", "front-carry photo", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed small-dog bag and the bear-pocket photo looks like the carry style you want.</p>
<p>It is a weaker fit if you need a published weight or a confirmed backpack shape from the first photo alone.</p>
<p>Read the {L(p, "Volas carrier listing")}.</p>"""))

arts.append(a(p, 8, "What the Pet Carrier Listing Does Not Specify",
    "what-pet-carrier-listing-omits", "pet carrier backpack specifications",
    "No kilogram limit, bag size or a wash mark is published.",
    ["carrier specifications", "missing pet weight limit", "Volas pet carrier", "Pets", "buying checklist", "honest listing", "default variant", "mesh", "padded straps", "product guide"],
    f"""<p>The {L(p)} page does not list kilograms, centimetres or a wash icon.</p>
<p>It does list a cozy fit, mesh panels, padded straps and walks and trips wording. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas carrier details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Pet Carrier",
    "how-to-use-pet-carrier-backpack", "how to use a pet carrier backpack",
    "Put the listed bag on, then settle a small dog as labelled. A weight limit is not published.",
    ["how to use pet carrier", "put on dog carrier bag", "Volas pet carrier", "Pets", "how-to", "default variant", "buying guide", "adjustable straps", "mesh", "product guide"],
    f"""<p>The {L(p)} is listed with adjustable straps. One default variant is listed.</p>
<p>Fit the straps first. Place the pet so the head is free and the mesh is open. Do not leave a pet unattended in the bag.</p>
<p>See the {L(p, "Volas carrier")}.</p>"""))

arts.append(a(p, 10, "Cozy Secure Fit Wording on the Carrier",
    "pet-carrier-cozy-secure-fit-wording", "cozy secure pet carrier",
    "Cozy and secure pet-fit design is listing copy, not a crash-test result.",
    ["cozy pet carrier", "secure dog carrier listing", "Volas pet carrier", "Pets", "honest listing", "buying guide", "default variant", "listed fit", "small dog", "product guide"],
    f"""<p>The {L(p)} listing says a cozy and secure pet-fit design.</p>
<p>Secure is listing copy. This article will not claim it is a crash-tested carrier. Use a lead if you walk with the bag open.</p>
<p>Look at the {L(p, "Volas carrier images")}.</p>"""))

p = BED
arts.append(a(p, 1, "What the Round Pet Bed Listing Says",
    "what-round-pet-bed-listing-says", "round fluffy plush pet bed",
    "The listing says ultra-soft plush, a round nesting shape, a non-slip bottom, various sizes and colours, and use for cats and small dogs.",
    ["round plush pet bed", "fluffy cat bed", "Volas pet bed", "Pets", "Color option", "buying guide", "listed plush", "non-slip bed", "small dog bed", "product guide"],
    f"""<p>The {L(p)} listing says an ultra-soft plush surface, a round nesting shape, a non-slip bottom, availability in various sizes and colours, and use for cats and small dogs. It is in Pets.</p>
<p>The Color option lists Gray, Brown, Beige and Green. The first photo is a grey round bed with a cat in it. The cat is styling.</p>
<p>See the {L(p, "Volas pet bed page")}.</p>"""))

arts.append(a(p, 2, "What the Pet Bed Photo Shows",
    "what-round-pet-bed-photos-show", "plush pet bed product photo",
    "The first photo is a round grey fluffy bed with a cat lying in the middle.",
    ["pet bed photo", "what the bed looks like", "Volas pet bed", "Pets", "grey round bed", "buying visual", "Color Gray", "honest photo", "cat styling", "product guide"],
    f"""<p>The first {L(p)} photo shows a doughnut-shaped grey plush bed and a cat resting inside.</p>
<p>The cat is not included. Color as stored includes Gray. Check other images before you pick Brown, Beige or Green.</p>
<p>Look at the {L(p, "Volas bed images")}.</p>"""))

arts.append(a(p, 3, "Gray, Brown, Beige and Green Bed Colours",
    "round-pet-bed-color-options", "plush pet bed colour options",
    "The Color option lists Gray, Brown, Beige and Green. The first photo is grey.",
    ["pet bed Color options", "Gray Brown Beige Green", "Volas pet bed", "Pets", "listed Color", "buying guide", "round bed", "honest photo", "plush", "product guide"],
    f"""<p>The {L(p)} Color option lists Gray, Brown, Beige and Green.</p>
<p>Those are the names as stored. The first photo is Gray. This article will not invent how Brown or Green look in a room.</p>
<p>Read the {L(p, "Volas bed options")}.</p>"""))

arts.append(a(p, 4, "Plush Surface Wording on the Pet Bed",
    "round-pet-bed-plush-wording", "ultra soft plush pet bed",
    "Ultra-soft plush surface for cozy rest is listing copy. A fibre name is not published.",
    ["ultra-soft pet bed", "plush cat bed", "Volas pet bed", "Pets", "listed plush", "buying guide", "Color option", "honest listing", "round bed", "product guide"],
    f"""<p>The {L(p)} listing includes an ultra-soft plush surface for cozy rest.</p>
<p>Cozy is listing copy. No polyester name or a wash icon is published. Follow any care label in the box.</p>
<p>Open the {L(p, "Volas pet bed")}.</p>"""))

arts.append(a(p, 5, "Round Nesting Shape on the Pet Bed",
    "round-pet-bed-nesting-shape", "round nesting pet bed",
    "The listing says a round nesting shape for comfortable sleeping. A diameter is not published.",
    ["round nesting pet bed", "doughnut pet bed", "Volas pet bed", "Pets", "listed shape", "buying guide", "Color option", "honest listing", "plush", "product guide"],
    f"""<p>The {L(p)} listing includes a round nesting shape for comfortable sleeping.</p>
<p>Comfortable is listing copy. The first photo is a raised rim around a lower middle. No centimetre diameter is published.</p>
<p>See the {L(p, "Volas bed details")}.</p>"""))

arts.append(a(p, 6, "Non-Slip Bottom on the Pet Bed",
    "round-pet-bed-non-slip-bottom", "non slip plush pet bed",
    "The listing says a non-slip bottom for better stability. The first photo does not show the underside.",
    ["non-slip pet bed", "stable cat bed", "Volas pet bed", "Pets", "listed bottom", "buying guide", "Color option", "honest photo", "round bed", "product guide"],
    f"""<p>The {L(p)} listing includes a non-slip bottom for better stability.</p>
<p>Better is listing copy. The first photo is the top of the bed. Check later images for the underside.</p>
<p>Look at the {L(p, "Volas bed images")}.</p>"""))

arts.append(a(p, 7, "Cats and Small Dogs on the Bed Listing",
    "round-pet-bed-cats-and-small-dogs", "pet bed for cats and small dogs",
    "The listing says it is ideal for cats and small dogs. A pet weight is not published.",
    ["cat plush bed", "small dog pet bed", "Volas pet bed", "Pets", "listed pets", "buying guide", "Color option", "honest listing", "round bed", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for cats and small dogs.</p>
<p>The first photo uses a cat for scale. No kilogram limit is published. A large dog will not match this round nest.</p>
<p>Read the {L(p, "Volas bed listing")}.</p>"""))

arts.append(a(p, 8, "Sizes Wording Versus the Color Option",
    "round-pet-bed-sizes-versus-color", "plush pet bed sizes",
    "The listing says various sizes and colours. The option list is Color only. No size names are published.",
    ["pet bed sizes listing", "Color only pet bed", "Volas pet bed", "Pets", "title versus options", "buying guide", "honest listing", "Gray Brown Beige", "round bed", "product guide"],
    f"""<p>The {L(p)} listing says various sizes and colours. The option on the page is Color: Gray, Brown, Beige and Green.</p>
<p>This article will not invent Small or Large. Shop the Color list plus the photo, not an unpublished size chart.</p>
<p>Open the {L(p, "Volas bed options")}.</p>"""))

arts.append(a(p, 9, "Who the Round Pet Bed Is For",
    "who-the-round-pet-bed-is-for", "who a round plush pet bed is for",
    "It may suit a cat or small-dog carer who wants the listed nest and can accept a missing diameter.",
    ["who needs a pet bed", "Volas pet bed", "Pets", "buying guide", "Color option", "honest listing", "round plush", "cats and small dogs", "non-slip listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed round bed and the grey photo looks like the right footprint.</p>
<p>It is a weaker fit if you need a published diameter or a confirmed size besides Color.</p>
<p>See the {L(p, "Volas pet bed")} in Pets.</p>"""))

arts.append(a(p, 10, "How to Choose a Pet Bed Colour",
    "how-to-choose-pet-bed-colour", "choose plush pet bed colour",
    "Pick Gray, Brown, Beige or Green on the Color option. The first photo is grey.",
    ["choose pet bed colour", "Color Gray pet bed", "Volas pet bed", "Pets", "how-to", "listed Color", "round bed", "buying guide", "plush", "product guide"],
    f"""<p>The {L(p)} Color list is Gray, Brown, Beige and Green.</p>
<p>Open the swatches on the page. The first photo is Gray. The cat in that photo is styling.</p>
<p>Look at the {L(p, "Volas bed images")}.</p>"""))

p = NECKLACE
arts.append(a(p, 1, "What the Solar System Necklace Listing Says",
    "what-solar-system-necklace-listing-says", "solar system pendant necklace",
    "The listing says a galaxy-inspired pendant, a glass globe, an electroplated metal setting, a lightweight everyday design and a gift for space fans.",
    ["solar system necklace", "galaxy pendant", "Volas necklace", "acessories", "Design option", "buying guide", "glass globe", "listed metal", "astronomy gift listing", "product guide"],
    f"""<p>The {L(p)} listing says a stunning galaxy-inspired pendant, a transparent glass globe with intricate details, a strong electroplated metal alloy setting, a lightweight design for everyday use, and a thoughtful gift for astronomy and space fans. It is in acessories.</p>
<p>The Design option lists Earth, Moon, Sun, Jupiter, Red Planet, Orange Planet, Galaxy, Saturn and Blue Planet. The first photo is a banded planet globe on a silver chain.</p>
<p>See the {L(p, "Volas necklace page")}.</p>"""))

arts.append(a(p, 2, "What the Necklace Photo Shows",
    "what-solar-system-necklace-photos-show", "planet pendant product photo",
    "The first photo is a round glass pendant with banded brown and cream stripes on a silver chain.",
    ["necklace photo", "what the pendant looks like", "Volas necklace", "acessories", "planet globe", "buying visual", "Design Jupiter", "honest photo", "silver chain", "product guide"],
    f"""<p>The first {L(p)} photo shows a domed glass disc, brown and cream bands and a cable chain.</p>
<p>That look matches the listed Jupiter Design more than Moon or Sun. Confirm the Design picker on the page. Chain length is not published.</p>
<p>Look at the {L(p, "Volas necklace images")}.</p>"""))

arts.append(a(p, 3, "Who the Solar System Necklace Is For",
    "who-the-solar-system-necklace-is-for", "who a planet pendant necklace is for",
    "It may suit someone who wants the listed glass pendant and can pick a Design from the option list.",
    ["who needs a planet necklace", "Volas necklace", "acessories", "buying guide", "Design option", "honest listing", "glass globe", "everyday pendant", "space fans listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed glass globe and the first photo looks like the Design you want.</p>
<p>It is a weaker fit if you need a published chain length or a named metal beyond electroplated alloy. Gift wording is listing copy, not a result.</p>
<p>Open the {L(p, "Volas necklace")} in acessories.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-folding-pants-hanger-listing-says",
    "what-folding-pants-hanger-photos-show",
    "who-the-folding-pants-hanger-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("grabora", "dyson", "airpods", "ghd", "dyson")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, (word, payload["article"]["handle"])

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next11-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-011-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-14",
    "blocked": [
        {"handle": "grabora-eye-red-light-therapy-glasses", "reason": "Therapy / treatment title; handle uses another brand name."},
        {"handle": "vostara-professional-hair-dryer-with-negative-ion-technology-1", "reason": "Title is a hair dryer; first photo is gold styling wands."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
