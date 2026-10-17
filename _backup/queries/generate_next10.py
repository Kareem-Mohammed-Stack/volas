import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-010"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next10")
OUT.mkdir(parents=True, exist_ok=True)

SOLAR = {
    "id": "gid://shopify/Product/16492632244573",
    "title": "Volas Solar Powered Outdoor Garden Hanging Light",
    "handle": "solar-powered-outdoor-garden-hanging-light",
    "url": "https://www.volas.net/products/solar-powered-outdoor-garden-hanging-light",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0039_Vostara_Solar_Powered_Outdoor_Garden_Hanging_Light.jpg?v=1788438318",
    "alt": "Copper hanging lantern with cut-out flowers and a thin handle",
}
BEADS = {
    "id": "gid://shopify/Product/16492632572253",
    "title": "Volas Luminous Magic Beads DIY Educational Craft",
    "handle": "luminous-magic-beads-diy-educational-craft",
    "url": "https://www.volas.net/products/luminous-magic-beads-diy-educational-craft",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0016_Gemini_Generated_Image_mkizlrmkizlrmkiz.jpg?v=1788437909",
    "alt": "Open purple bead case with colourful beads and sample figures",
}
BRACE = {
    "id": "gid://shopify/Product/16492632670557",
    "title": "Volas Posture Corrector for Shoulder and Back Support",
    "handle": "posture-corrector-for-shoulder-and-back-support",
    "url": "https://www.volas.net/products/posture-corrector-for-shoulder-and-back-support",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0009_0ea7d0e5-daa1-4cd8-bdf4-761f490c106c.jpg?v=1788437859",
    "alt": "Black back brace with crossed straps and a wide waist band",
}
SINK = {
    "id": "gid://shopify/Product/16492633031005",
    "title": "Volas Hanging Sink Drain Basket for Kitchen Use",
    "handle": "hanging-sink-drain-basket-for-kitchen-use",
    "url": "https://www.volas.net/products/hanging-sink-drain-basket-for-kitchen-use",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0015_95e81bcd-4e58-4ea7-b4b1-856da682f294_jpeg.jpg?v=1788454098",
    "alt": "Olive hanging cup with a long hook for a sink rim",
}
BASKET = {
    "id": "gid://shopify/Product/16492633850205",
    "title": "Volas Handwoven Storage Basket with Removable Compartments",
    "handle": "handwoven-storage-basket-with-removable-compartments",
    "url": "https://www.volas.net/products/handwoven-storage-basket-with-removable-compartments",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0008_db6d6d2c456b4520cd2735f1bb750bb5.jpg?v=1788454099",
    "alt": "Two-tone woven basket with handles and a striped lining",
}
HANGER = {
    "id": "gid://shopify/Product/16492633981277",
    "title": "Volas Aluminum Alloy Folding Pants Hanger",
    "handle": "aluminum-alloy-folding-pants-hanger",
    "url": "https://www.volas.net/products/aluminum-alloy-folding-pants-hanger",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0011_483766f2-bc2d-42cd-b39f-d1e76d0af23a_1.jpg?v=1788454059",
    "alt": "Gold folding bar hanger with two hooks and round holes",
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

p = SOLAR
arts.append(a(p, 4, "Weatherproof Wording on the Solar Lantern",
    "solar-lantern-weatherproof-wording", "weatherproof solar garden light",
    "Durable and weatherproof construction is listing copy. No IP rating is published.",
    ["weatherproof solar light", "outdoor lantern listing", "Volas garden light", "honest listing", "buying guide", "default variant", "hanging lantern", "solar powered", "listed durability", "product guide"],
    f"""<p>The {L(p)} listing includes durable and weatherproof construction.</p>
<p>Weatherproof is listing copy. No IP score or a material name is published. Hang it as any booklet describes and wipe it after rain if you want to keep the copper look.</p>
<p>See the {L(p, "Volas solar lantern details")}.</p>"""))

arts.append(a(p, 5, "Automatic Night-Time Use on the Solar Light",
    "solar-lantern-automatic-night-activation", "automatic solar hanging light",
    "The listing says automatic nighttime activation. A dusk sensor name is not published.",
    ["automatic solar lantern", "night-time garden light", "Volas garden light", "listed auto on", "buying guide", "default variant", "solar powered", "hanging light", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says automatic nighttime activation.</p>
<p>That is listing copy. The first photo does not show a switch. This article will not invent a lux threshold. Place it where daylight can reach the top cap.</p>
<p>Read the {L(p, "Volas lantern listing")}.</p>"""))

arts.append(a(p, 6, "Decorative Lantern Design on This Light",
    "solar-lantern-decorative-design", "decorative solar garden lantern",
    "Stylish decorative lantern design is listing copy for the copper cylinder with flower cut-outs.",
    ["decorative solar lantern", "flower cut-out lantern", "Volas garden light", "listed look", "buying guide", "default variant", "copper lantern", "hanging light", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a stylish decorative lantern design.</p>
<p>Stylish is listing copy. The first photo is a copper drum with punched flowers and a thin handle. Glow through those holes is not in the still.</p>
<p>Look at the {L(p, "Volas lantern images")}.</p>"""))

arts.append(a(p, 7, "Garden and Patio Use on the Solar Light",
    "solar-lantern-garden-and-patio-use", "solar patio hanging light",
    "The listing says it is ideal for gardens, patios and outdoor spaces. A hang height is not published.",
    ["garden solar light", "patio hanging lantern", "Volas garden light", "listed outdoor use", "buying guide", "default variant", "solar powered", "weatherproof listing", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for gardens, patios and outdoor spaces.</p>
<p>Those rooms are listing copy, not a wind rating. Pick a hook that can hold the lantern. A hang height is not published.</p>
<p>Open the {L(p, "Volas solar light page")}.</p>"""))

arts.append(a(p, 8, "What the Solar Lantern Listing Does Not Specify",
    "what-solar-lantern-listing-omits", "solar hanging light specifications",
    "No hang height, lumen figure, runtime or an IP score is published.",
    ["solar lantern specifications", "missing lantern size", "Volas garden light", "buying checklist", "honest listing", "default variant", "solar powered", "weatherproof listing", "automatic night", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, lumens, hours after sunset or an IP name.</p>
<p>It does list solar power, a decorative lantern, weatherproof wording and automatic night-time use. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas lantern details")}.</p>"""))

arts.append(a(p, 9, "How to Hang the Volas Solar Lantern",
    "how-to-hang-solar-garden-light", "how to hang a solar lantern",
    "Hang the listed lantern where daylight can reach it. A hook size is not published.",
    ["how to hang solar lantern", "install hanging garden light", "Volas garden light", "how-to", "default variant", "buying guide", "solar powered", "outdoor lantern", "automatic night", "product guide"],
    f"""<p>The {L(p)} is listed as a hanging outdoor lantern. One default variant is listed.</p>
<p>Use the wire handle on a hook. Keep the top in daylight if you want the listed night-time activation. Do not invent a charge time here.</p>
<p>Read the {L(p, "Volas solar light")}.</p>"""))

arts.append(a(p, 10, "Solar Power Wording on the Garden Light",
    "solar-powered-garden-light-wording", "solar powered hanging lantern",
    "Solar-powered outdoor illumination is listing copy. A panel wattage is not published.",
    ["solar powered lantern", "outdoor solar illumination", "Volas garden light", "listed solar", "buying guide", "default variant", "honest listing", "hanging light", "garden patio", "product guide"],
    f"""<p>The {L(p)} listing says solar-powered outdoor illumination.</p>
<p>A panel is small on the first photo cap. No watt figure is published. This article will not claim all-night brightness.</p>
<p>Open the {L(p, "Volas lantern page")}.</p>"""))

p = BEADS
arts.append(a(p, 1, "What the Luminous Beads Listing Says",
    "what-luminous-beads-listing-says", "luminous magic beads craft",
    "The listing says a DIY craft, a glow-in-the-dark effect, educational wording, kid-friendly materials and a large variety of colours.",
    ["luminous beads kit", "glow in the dark beads", "Volas craft beads", "DIY beads", "listed colours", "buying guide", "default variant", "kid-friendly listing", "educational craft", "product guide"],
    f"""<p>The {L(p)} listing says a fun and creative DIY craft, an enchanting glow-in-the-dark effect, an educational and creativity-boosting activity, safe non-toxic and kid-friendly materials, and a large variety of beads and bright colours.</p>
<p>The first photo is a purple case with trays of beads and sample figures. Those figures are styling, not a named character list.</p>
<p>See the {L(p, "Volas beads page")}.</p>"""))

arts.append(a(p, 2, "What the Beads Kit Photo Shows",
    "what-luminous-beads-photos-show", "magic beads product photo",
    "The first photo is an open purple case with trays of colourful beads and sample figures in front.",
    ["beads kit photo", "what the beads look like", "Volas craft beads", "purple bead case", "buying visual", "default variant", "honest photo", "sample figures", "colourful beads", "product guide"],
    f"""<p>The first {L(p)} photo shows a three-tray case, many bead colours and small sample figures in front.</p>
<p>The figures are display pieces. This article will not name them. There is one default variant. A glow is not visible in this still.</p>
<p>Look at the {L(p, "Volas beads images")}.</p>"""))

arts.append(a(p, 3, "Glow-in-the-Dark Wording on the Beads",
    "luminous-beads-glow-in-the-dark", "glow in the dark craft beads",
    "Enchanting glow-in-the-dark effect is listing copy. Charge time is not published.",
    ["glow in the dark beads", "luminous bead effect", "Volas craft beads", "listed glow", "buying guide", "default variant", "honest listing", "DIY kit", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes an enchanting glow-in-the-dark effect.</p>
<p>Enchanting is listing copy. The first photo is in daylight. This article will not invent a charge time or a colour of glow.</p>
<p>Read the {L(p, "Volas beads listing")}.</p>"""))

arts.append(a(p, 4, "Educational Wording on the Beads Kit",
    "luminous-beads-educational-wording", "educational DIY beads kit",
    "Educational and creativity-boosting activity is listing copy, not a school result.",
    ["educational beads listing", "creativity craft wording", "Volas craft beads", "honest listing", "buying guide", "default variant", "DIY kit", "kid-friendly listing", "listed education", "product guide"],
    f"""<p>The {L(p)} listing says an educational and creativity-boosting activity.</p>
<p>Those words are merchant copy. This article will not claim a learning outcome. Sit with a child while they use small beads.</p>
<p>Open the {L(p, "Volas beads")}.</p>"""))

arts.append(a(p, 5, "Kid-Friendly Materials Wording on the Beads",
    "luminous-beads-kid-friendly-wording", "kid friendly craft beads",
    "Safe, non-toxic and kid-friendly materials is listing copy. An age mark is not published.",
    ["kid-friendly beads", "non-toxic beads listing", "Volas craft beads", "honest listing", "buying guide", "default variant", "DIY kit", "listed safety", "small beads", "product guide"],
    f"""<p>The {L(p)} listing says safe, non-toxic and kid-friendly materials.</p>
<p>Those words are listing copy. No age or a standard name is published. Keep small beads away from anyone who might swallow them.</p>
<p>See the {L(p, "Volas beads details")}.</p>"""))

arts.append(a(p, 6, "Colour Variety on the Beads Listing",
    "luminous-beads-colour-variety", "colourful magic beads kit",
    "The listing says a large variety of beads and bright colours. A colour count is not published.",
    ["colourful beads kit", "bead colour variety", "Volas craft beads", "listed colours", "buying guide", "default variant", "honest listing", "DIY kit", "purple case", "product guide"],
    f"""<p>The {L(p)} listing includes a large variety of beads and bright colours.</p>
<p>Large is listing copy. Count trays on the photos. This article will not invent a bead count.</p>
<p>Look at the {L(p, "Volas beads images")}.</p>"""))

arts.append(a(p, 7, "Who the Luminous Beads Kit Is For",
    "who-the-luminous-beads-kit-is-for", "who a magic beads kit is for",
    "It may suit a carer who wants the listed DIY kit and can sit with a child using small beads.",
    ["who needs a beads kit", "Volas craft beads", "buying guide", "DIY kit", "default variant", "honest listing", "glow in the dark", "kid-friendly listing", "small beads", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed craft kit and the purple case looks like the size you want.</p>
<p>It is a weaker fit if you need a published age, a bead count or named sample figures. Stay with a child around small parts.</p>
<p>Read the {L(p, "Volas beads page")}.</p>"""))

arts.append(a(p, 8, "What the Beads Listing Does Not Specify",
    "what-luminous-beads-listing-omits", "magic beads kit specifications",
    "No bead count, age mark, case size or a glow time is published.",
    ["beads kit specifications", "missing bead count", "Volas craft beads", "buying checklist", "honest listing", "default variant", "DIY kit", "glow in the dark", "kid-friendly listing", "product guide"],
    f"""<p>The {L(p)} page does not list a bead count, an age, centimetres or hours of glow.</p>
<p>It does list a DIY craft, glow-in-the-dark wording, educational wording and kid-friendly materials. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas beads details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Beads Kit",
    "how-to-use-luminous-beads-kit", "how to use magic beads",
    "Open the listed case and make figures from the beads. Ironing or water steps are not published.",
    ["how to use beads kit", "make DIY bead figures", "Volas craft beads", "how-to", "default variant", "buying guide", "DIY kit", "glow in the dark", "small beads", "product guide"],
    f"""<p>The {L(p)} is listed as a DIY craft. One default variant is listed.</p>
<p>Open the trays and follow any card in the box. This page does not say to iron, fuse or add water. Keep beads off the floor.</p>
<p>See the {L(p, "Volas beads listing")}.</p>"""))

arts.append(a(p, 10, "DIY Craft Experience on the Beads Listing",
    "luminous-beads-diy-craft-wording", "DIY luminous beads craft",
    "Fun and creative DIY craft experience is listing copy for the bead kit.",
    ["DIY beads listing", "creative craft kit", "Volas craft beads", "honest listing", "buying guide", "default variant", "listed DIY", "colourful beads", "glow in the dark", "product guide"],
    f"""<p>The {L(p)} listing says a fun and creative DIY craft experience.</p>
<p>Fun is listing copy. The first photo figures are samples. This article will not invent a finished-project list.</p>
<p>Look at the {L(p, "Volas beads images")}.</p>"""))

p = BRACE
arts.append(a(p, 1, "What the Posture Brace Listing Says",
    "what-posture-brace-listing-says", "posture corrector back support",
    "The listing says posture and alignment wording, shoulder and upper back support, adjustable fit and a lightweight everyday design.",
    ["posture brace listing", "back support brace", "Volas posture brace", "adjustable brace", "listed support", "buying guide", "default variant", "lightweight brace", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it helps improve posture and body alignment, provides shoulder and upper back support, helps reduce posture-related discomfort, and includes an adjustable comfortable fit and a lightweight design for everyday wear.</p>
<p>Improve and reduce are listing copy, not a result in this article. The first photo is a black brace with crossed straps and a wide waist band.</p>
<p>See the {L(p, "Volas brace page")}.</p>"""))

arts.append(a(p, 2, "What the Posture Brace Photo Shows",
    "what-posture-brace-photos-show", "posture brace product photo",
    "The first photo is a black brace with crossed straps, pale webbing in the middle and a wide waist band.",
    ["brace photo", "what the brace looks like", "Volas posture brace", "crossed straps", "buying visual", "default variant", "honest photo", "waist band", "black brace", "product guide"],
    f"""<p>The first {L(p)} photo shows shoulder straps that cross, a woven middle panel and a wide band at the waist.</p>
<p>That matches a back brace shape. There is one default variant. Size is not on the page.</p>
<p>Look at the {L(p, "Volas brace images")}.</p>"""))

arts.append(a(p, 3, "Adjustable Fit on the Posture Brace",
    "posture-brace-adjustable-fit", "adjustable posture brace",
    "The listing says an adjustable and comfortable fit. Strap lengths are not published.",
    ["adjustable posture brace", "comfortable brace listing", "Volas posture brace", "listed fit", "buying guide", "default variant", "honest listing", "back brace", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes an adjustable and comfortable fit.</p>
<p>Comfortable is listing copy. No centimetre range is published. Tighten straps only as any booklet shows. Stop if it feels too tight.</p>
<p>Read the {L(p, "Volas brace listing")}.</p>"""))

arts.append(a(p, 4, "Lightweight Everyday Wear on the Brace",
    "posture-brace-lightweight-everyday-wear", "lightweight posture brace",
    "Lightweight design for everyday wear is listing copy. A gram weight is not published.",
    ["lightweight brace", "everyday posture brace", "Volas posture brace", "listed weight wording", "buying guide", "default variant", "honest listing", "adjustable", "back brace", "product guide"],
    f"""<p>The {L(p)} listing says a lightweight design for everyday wear.</p>
<p>Lightweight is listing copy. No gram figure is published. Wear time is not published either.</p>
<p>Open the {L(p, "Volas brace")}.</p>"""))

arts.append(a(p, 5, "Shoulder and Back Support Wording",
    "posture-brace-support-wording", "shoulder and back support brace",
    "Shoulder and upper back support is listing copy for the crossed straps. It is not a treatment claim here.",
    ["shoulder support brace", "upper back brace listing", "Volas posture brace", "listed support", "honest listing", "buying guide", "default variant", "crossed straps", "not a result", "product guide"],
    f"""<p>The {L(p)} listing includes shoulder and upper back support.</p>
<p>Support is listing copy. This article will not claim it treats a back condition. Shop the photo straps, not an invented clinic result.</p>
<p>See the {L(p, "Volas brace details")}.</p>"""))

arts.append(a(p, 6, "Who the Posture Brace Is For",
    "who-the-posture-brace-is-for", "who a posture brace is for",
    "It may suit someone who wants the listed brace and can accept a missing size chart.",
    ["who needs a posture brace", "Volas posture brace", "buying guide", "adjustable", "default variant", "honest listing", "back brace", "lightweight", "listed support", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed brace and the photo looks like the coverage you want.</p>
<p>It is a weaker fit if you need a published size or a named fabric. This article will not say it fixes posture.</p>
<p>Read the {L(p, "Volas brace page")}.</p>"""))

arts.append(a(p, 7, "What the Brace Listing Does Not Specify",
    "what-posture-brace-listing-omits", "posture brace specifications",
    "No size chart, gram weight, wear time or a fabric name is published.",
    ["brace specifications", "missing brace size", "Volas posture brace", "buying checklist", "honest listing", "default variant", "adjustable", "lightweight", "listed support", "product guide"],
    f"""<p>The {L(p)} page does not list sizes, grams, hours of wear or a fibre name.</p>
<p>It does list adjustable fit, lightweight everyday wording and shoulder and back support wording. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas brace details")}.</p>"""))

arts.append(a(p, 8, "How to Put On the Volas Posture Brace",
    "how-to-put-on-posture-brace", "how to wear a posture brace",
    "Put the listed waist band on first, then the straps, as any booklet shows. A size is not published.",
    ["how to wear posture brace", "put on back brace", "Volas posture brace", "how-to", "default variant", "buying guide", "adjustable", "crossed straps", "waist band", "product guide"],
    f"""<p>The {L(p)} is listed as adjustable. One default variant is listed.</p>
<p>Follow any card in the box. The photo waist band sits at the midsection and the straps cross at the back. Do not overtighten.</p>
<p>See the {L(p, "Volas brace listing")}.</p>"""))

arts.append(a(p, 9, "Posture Wording on This Listing",
    "posture-brace-listing-copy-not-a-result", "posture corrector listing copy",
    "Helps improve posture and body alignment is listing copy, not a measured result.",
    ["posture listing copy", "alignment wording", "Volas posture brace", "honest listing", "buying guide", "default variant", "not a result", "listed copy", "back brace", "product guide"],
    f"""<p>The {L(p)} listing says it helps improve posture and body alignment.</p>
<p>Those words are merchant copy. This article will not claim a posture change. Use the brace only as labelled.</p>
<p>Look at the {L(p, "Volas brace page")}.</p>"""))

arts.append(a(p, 10, "Discomfort Wording on the Brace Listing",
    "posture-brace-discomfort-wording", "posture related discomfort listing",
    "Helps reduce posture-related discomfort is listing copy, not a pain result.",
    ["discomfort listing copy", "brace wording", "Volas posture brace", "honest listing", "buying guide", "default variant", "not a result", "listed support", "back brace", "product guide"],
    f"""<p>The {L(p)} listing says it helps reduce posture-related discomfort.</p>
<p>Reduce is listing copy. This article will not claim it treats pain. Stop using it if it hurts and follow any label in the box.</p>
<p>Read the {L(p, "Volas brace details")}.</p>"""))

p = SINK
arts.append(a(p, 1, "What the Hanging Sink Basket Listing Says",
    "what-hanging-sink-basket-listing-says", "hanging sink drain basket",
    "The listing says a hanging sink design, drainage and food-waste filtering, a clean organised sink, durable everyday use and easy install.",
    ["hanging sink basket", "kitchen drain cup", "Volas sink basket", "listed drainage", "buying guide", "default variant", "easy install", "space-saving sink", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says a space-saving hanging sink design, quick drainage and effective food waste filtering, a clean organised sink area, durable and lightweight everyday kitchen use, and easy install, empty and clean.</p>
<p>The first photo is an olive cup with a long hook. Holes in the base are not clear in that still.</p>
<p>See the {L(p, "Volas sink basket page")}.</p>"""))

arts.append(a(p, 2, "What the Sink Basket Photo Shows",
    "what-hanging-sink-basket-photos-show", "sink drain basket product photo",
    "The first photo is a small olive cup with a tall hook. Rim size is not published.",
    ["sink basket photo", "what the cup looks like", "Volas sink basket", "olive hanging cup", "buying visual", "default variant", "honest photo", "kitchen hook", "drain basket", "product guide"],
    f"""<p>The first {L(p)} photo shows a round olive cup and a long hook with a small orange stop.</p>
<p>That matches a hanging sink cup. There is one default variant. This article will not invent a litre size.</p>
<p>Look at the {L(p, "Volas basket images")}.</p>"""))

arts.append(a(p, 3, "Hanging Sink Design on This Basket",
    "hanging-sink-basket-design", "space saving hanging sink cup",
    "The listing says a space-saving hanging sink design. A rim width is not published.",
    ["hanging sink design", "space-saving sink cup", "Volas sink basket", "listed hang", "buying guide", "default variant", "kitchen organiser", "honest listing", "olive cup", "product guide"],
    f"""<p>The {L(p)} listing includes a space-saving hanging sink design.</p>
<p>The first photo hook looks made to sit on a rim. Measure your sink before you buy. A rim width is not published.</p>
<p>Read the {L(p, "Volas basket listing")}.</p>"""))

arts.append(a(p, 4, "Drainage Wording on the Sink Basket",
    "sink-basket-drainage-wording", "kitchen drain basket listing",
    "Quick drainage and effective food waste filtering is listing copy. Hole size is not published.",
    ["drain basket listing", "food waste filter cup", "Volas sink basket", "listed drainage", "buying guide", "default variant", "honest listing", "kitchen sink", "how-to", "product guide"],
    f"""<p>The {L(p)} listing says quick drainage and effective food waste filtering.</p>
<p>Effective is listing copy. Check later images for holes. Empty the cup often. This article will not claim it clears a blocked pipe.</p>
<p>Open the {L(p, "Volas sink basket")}.</p>"""))

arts.append(a(p, 5, "Easy Install on the Sink Basket",
    "how-easy-to-install-sink-basket", "easy install hanging sink basket",
    "The listing says easy to install, empty and clean. Tools are not listed.",
    ["easy install sink basket", "empty kitchen drain cup", "Volas sink basket", "listed install", "buying guide", "default variant", "how-to", "hanging cup", "kitchen", "product guide"],
    f"""<p>The {L(p)} listing includes easy to install, empty and clean.</p>
<p>Easy is listing copy. Hang the hook on the rim. Lift the cup to empty it. No screws are in the first photo.</p>
<p>See the {L(p, "Volas basket details")}.</p>"""))

arts.append(a(p, 6, "Durable Lightweight Wording on the Cup",
    "sink-basket-durable-lightweight", "lightweight hanging sink basket",
    "Durable and lightweight for everyday kitchen use is listing copy. A material name is not published.",
    ["lightweight sink basket", "durable kitchen cup", "Volas sink basket", "honest listing", "buying guide", "default variant", "listed durability", "olive cup", "kitchen", "product guide"],
    f"""<p>The {L(p)} listing says durable and lightweight for everyday kitchen use.</p>
<p>Those words are merchant copy. The first photo looks like a plastic cup. No polymer name is published.</p>
<p>Look at the {L(p, "Volas basket page")}.</p>"""))

arts.append(a(p, 7, "Who the Hanging Sink Basket Is For",
    "who-the-hanging-sink-basket-is-for", "who a hanging sink cup is for",
    "It may suit someone who wants the listed hanging cup and can accept a missing rim size.",
    ["who needs a sink basket", "Volas sink basket", "buying guide", "hanging cup", "default variant", "honest listing", "kitchen organiser", "easy install", "drain basket", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a listed hanging cup and the olive photo looks like it will sit on your sink.</p>
<p>It is a weaker fit if you need a published diameter or a named material.</p>
<p>Read the {L(p, "Volas basket listing")}.</p>"""))

arts.append(a(p, 8, "What the Sink Basket Listing Does Not Specify",
    "what-hanging-sink-basket-listing-omits", "hanging sink basket specifications",
    "No diameter, litre capacity, material name or a rim width is published.",
    ["sink basket specifications", "missing cup size", "Volas sink basket", "buying checklist", "honest listing", "default variant", "hanging design", "drainage listing", "kitchen", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, litres or a plastic name.</p>
<p>It does list a hanging design, drainage wording, easy install and everyday kitchen use. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas basket details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Sink Basket",
    "how-to-use-hanging-sink-basket", "how to use a hanging sink cup",
    "Hang the listed cup on the rim, catch scraps and empty it. A capacity is not published.",
    ["how to use sink basket", "hang kitchen drain cup", "Volas sink basket", "how-to", "default variant", "buying guide", "easy install", "drainage", "kitchen", "product guide"],
    f"""<p>The {L(p)} is listed as easy to install, empty and clean. One default variant is listed.</p>
<p>Hook it on the sink, scrape plates into it and lift it to empty. Rinse it. Do not force it onto a rim that is too thick.</p>
<p>See the {L(p, "Volas sink basket")}.</p>"""))

arts.append(a(p, 10, "Organised Sink Wording on the Listing",
    "sink-basket-organised-sink-wording", "organised hanging sink basket",
    "Keeps sink area clean and organised is listing copy for the hanging cup.",
    ["organised sink listing", "clean sink cup wording", "Volas sink basket", "honest listing", "buying guide", "default variant", "listed organisation", "kitchen", "hanging cup", "product guide"],
    f"""<p>The {L(p)} listing says it keeps the sink area clean and organised.</p>
<p>Organised is listing copy. Empty the cup so scraps do not sit in water. This article will not claim a spotless sink.</p>
<p>Look at the {L(p, "Volas basket images")}.</p>"""))

p = BASKET
arts.append(a(p, 1, "What the Handwoven Basket Listing Says",
    "what-handwoven-basket-listing-says", "handwoven storage basket",
    "The listing says woven cotton, removable compartments, a lightweight carry, stylish storage and use for clothes, toys and accessories.",
    ["handwoven storage basket", "cotton storage basket", "Volas storage basket", "Best sellers", "removable compartments", "buying guide", "default variant", "listed cotton", "stylish storage", "product guide"],
    f"""<p>The {L(p)} listing says handcrafted woven cotton construction, removable compartments for flexible organisation, lightweight and easy to carry, stylish storage for any room, and a versatile organiser for clothes, toys and accessories. It is in Best sellers.</p>
<p>The first photo is a two-tone basket with handles and a striped lining. A divider is visible inside.</p>
<p>See the {L(p, "Volas basket page")}.</p>"""))

arts.append(a(p, 2, "What the Storage Basket Photo Shows",
    "what-handwoven-basket-photos-show", "woven basket product photo",
    "The first photo is a grey and cream woven basket with two handles and a striped lining.",
    ["basket photo", "what the basket looks like", "Volas storage basket", "Best sellers", "two-tone basket", "buying visual", "default variant", "honest photo", "striped lining", "product guide"],
    f"""<p>The first {L(p)} photo shows a cream upper band, a grey lower band, two handles and a divider in the lining.</p>
<p>That matches the listed compartments. There is one default variant. Size is not on the page.</p>
<p>Look at the {L(p, "Volas basket images")}.</p>"""))

arts.append(a(p, 3, "Woven Cotton Construction on the Basket",
    "handwoven-basket-cotton-construction", "woven cotton storage basket",
    "The listing says handcrafted woven cotton construction. A weave weight is not published.",
    ["woven cotton basket", "handcrafted basket listing", "Volas storage basket", "Best sellers", "listed cotton", "buying guide", "default variant", "honest listing", "two-tone", "product guide"],
    f"""<p>The {L(p)} listing includes handcrafted woven cotton construction.</p>
<p>Handcrafted is listing copy. Cotton is the listed fibre. This article will not invent a gram weight or a wash icon.</p>
<p>Read the {L(p, "Volas basket listing")}.</p>"""))

arts.append(a(p, 4, "Removable Compartments on the Basket",
    "handwoven-basket-removable-compartments", "storage basket with compartments",
    "The listing says removable compartments. How they lift out is not published.",
    ["removable basket compartments", "divided storage basket", "Volas storage basket", "Best sellers", "listed dividers", "buying guide", "default variant", "how-to", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes removable compartments for flexible organisation.</p>
<p>The first photo shows at least one divider. This article will not invent how many pieces lift out. Check later images before you count.</p>
<p>Open the {L(p, "Volas basket")}.</p>"""))

arts.append(a(p, 5, "Lightweight Carry on the Storage Basket",
    "handwoven-basket-lightweight-carry", "lightweight woven storage basket",
    "Lightweight and easy to carry is listing copy. A kilogram limit is not published.",
    ["lightweight storage basket", "carry woven basket", "Volas storage basket", "Best sellers", "listed carry", "buying guide", "default variant", "honest listing", "handles", "product guide"],
    f"""<p>The {L(p)} listing says lightweight and easy to carry.</p>
<p>The first photo has two handles. No kilogram limit is published. Do not overload the handles.</p>
<p>See the {L(p, "Volas basket details")}.</p>"""))

arts.append(a(p, 6, "Clothes, Toys and Accessories Wording",
    "handwoven-basket-clothes-toys-accessories", "basket for clothes toys accessories",
    "The listing says a versatile organiser for clothes, toys and accessories. A capacity is not published.",
    ["clothes storage basket", "toy storage basket", "Volas storage basket", "Best sellers", "listed uses", "buying guide", "default variant", "accessories basket", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a versatile organiser for clothes, toys and accessories.</p>
<p>Those uses are listing copy. Judge volume from the photo next to your shelf. This article will not invent a litre figure.</p>
<p>Look at the {L(p, "Volas basket page")}.</p>"""))

arts.append(a(p, 7, "Who the Handwoven Basket Is For",
    "who-the-handwoven-basket-is-for", "who a woven storage basket is for",
    "It may suit someone who wants the listed cotton basket and can accept a missing size.",
    ["who needs a storage basket", "Volas storage basket", "Best sellers", "buying guide", "woven cotton", "default variant", "honest listing", "removable compartments", "handles", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed woven basket and the two-tone photo looks like the right footprint.</p>
<p>It is a weaker fit if you need published centimetres or a confirmed compartment count from a booklet.</p>
<p>Read the {L(p, "Volas basket listing")} in Best sellers.</p>"""))

arts.append(a(p, 8, "What the Basket Listing Does Not Specify",
    "what-handwoven-basket-listing-omits", "woven storage basket specifications",
    "No centimetre size, litre capacity or a wash mark is published.",
    ["basket specifications", "missing basket size", "Volas storage basket", "Best sellers", "buying checklist", "honest listing", "default variant", "woven cotton", "removable compartments", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, litres or a wash icon.</p>
<p>It does list woven cotton, removable compartments, a lightweight carry and use for clothes, toys and accessories. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas basket details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Storage Basket",
    "how-to-use-handwoven-storage-basket", "how to use a woven storage basket",
    "Fill the listed compartments and carry it by the handles. A weight limit is not published.",
    ["how to use storage basket", "fill woven basket", "Volas storage basket", "Best sellers", "how-to", "default variant", "buying guide", "handles", "compartments", "product guide"],
    f"""<p>The {L(p)} is listed as a lightweight organiser. One default variant is listed.</p>
<p>Set it where you want it, fill the compartments and lift both handles together. Remove a divider only if it lifts out as labelled.</p>
<p>See the {L(p, "Volas basket")}.</p>"""))

arts.append(a(p, 10, "Stylish Storage Wording on the Basket",
    "handwoven-basket-stylish-storage-wording", "stylish woven storage basket",
    "Stylish storage for any room is listing copy. Colour options are not published.",
    ["stylish storage basket", "any room basket listing", "Volas storage basket", "Best sellers", "honest listing", "buying guide", "default variant", "listed look", "two-tone", "product guide"],
    f"""<p>The {L(p)} listing includes stylish storage for any room.</p>
<p>Stylish is listing copy. There is one default variant, not a colour picker. The first photo is cream and grey.</p>
<p>Look at the {L(p, "Volas basket images")}.</p>"""))

p = HANGER
arts.append(a(p, 1, "What the Folding Pants Hanger Listing Says",
    "what-folding-pants-hanger-listing-says", "aluminum folding pants hanger",
    "The listing says space-saving closet use, an aluminium alloy build, holding multiple garments and a foldable design.",
    ["folding pants hanger", "aluminium closet hanger", "Volas pants hanger", "Best sellers", "space-saving hanger", "buying guide", "default variant", "listed alloy", "foldable hanger", "product guide"],
    f"""<p>The {L(p)} listing says space-saving closet organisation, a strong and durable aluminium alloy build, holds multiple pants and garments, a foldable design for flexible storage, and a sleek modern closet accessory. It is in Best sellers.</p>
<p>The first photo is a gold bar with two end hooks and a row of round holes. Pants are not in that still.</p>
<p>See the {L(p, "Volas hanger page")}.</p>"""))

arts.append(a(p, 2, "What the Pants Hanger Photo Shows",
    "what-folding-pants-hanger-photos-show", "folding hanger product photo",
    "The first photo is a gold bar with a hook at each end and eight round holes along the bar.",
    ["hanger photo", "what the hanger looks like", "Volas pants hanger", "Best sellers", "gold hanger bar", "buying visual", "default variant", "honest photo", "round holes", "product guide"],
    f"""<p>The first {L(p)} photo shows two hooks and a flat bar with round holes.</p>
<p>Count the holes on the image. There is one default variant. Folded shape is not in this still.</p>
<p>Look at the {L(p, "Volas hanger images")}.</p>"""))

arts.append(a(p, 3, "Who the Folding Pants Hanger Is For",
    "who-the-folding-pants-hanger-is-for", "who a folding pants hanger is for",
    "It may suit someone who wants the listed closet hanger and can accept a missing garment count.",
    ["who needs a pants hanger", "Volas pants hanger", "Best sellers", "buying guide", "foldable", "default variant", "honest listing", "aluminium alloy", "space-saving", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed folding hanger and the gold photo looks like it will fit your rail.</p>
<p>It is a weaker fit if you need a published length or a confirmed number of trousers. Multiple garments is listing copy, not a count.</p>
<p>Open the {L(p, "Volas hanger")} in Best sellers.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-solar-garden-light-listing-says",
    "what-solar-garden-light-photos-show",
    "who-the-solar-garden-light-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("walk hero", "walkhero", "truhear", "sollora", "kuromi", "hello kitty", "airpods", "grabora", "vostora", "bob sunscreen")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, (word, payload["article"]["handle"])

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next10-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-010-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-14",
    "blocked": [
        {"handle": "orthopedic-insoles-for-plantar-fasciitis-relief", "reason": "Treatment title plus third-party branded insoles on the first image."},
        {"handle": "truhear™-invisible-behind-the-ears-hearing-aids", "reason": "Hearing-aid medical product; listing also names another brand."},
        {"handle": "rotating-suction-cup-hooks-with-adhesive-backing", "reason": "Title is suction-cup hooks; first photo is decorative wall racks."},
        {"handle": "sunscreen-moisturizing-cream", "reason": "First image is third-party branded sunscreen packaging."},
        {"handle": "cartoon-silicone-airpods-case-cover", "reason": "Competitor product name in the Shopify title."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
