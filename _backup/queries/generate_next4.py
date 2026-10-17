import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-004"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next4")
OUT.mkdir(parents=True, exist_ok=True)

EMS = {
    "id": "gid://shopify/Product/16492628083037",
    "title": "Volas EMS Foot Massage Pad with Pulse Technology",
    "handle": "sollora-ems-foot-massage-pad-with-pulse-technology",
    "url": "https://www.volas.net/products/sollora-ems-foot-massage-pad-with-pulse-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0068_Vostara_Ankle_Balance_Board.jpg?v=1788444448",
    "alt": "Black square foot pad with two outlined foot shapes and a top button",
}
PIL = {
    "id": "gid://shopify/Product/16492628148573",
    "title": "Volas Infant Anti-Fall Head Protection Pillow",
    "handle": "sollora-infant-anti-fall-head-protection-pillow",
    "url": "https://www.volas.net/products/sollora-infant-anti-fall-head-protection-pillow",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0061_Vostara_Infant_Anti-Fall_Head_Protection_Pillow.jpg?v=1788444230",
    "alt": "White and green turtle-shaped wearable pad with a ring head and a shell back",
}
BOWL = {
    "id": "gid://shopify/Product/16492628345181",
    "title": "Volas Three-Layer Slow-Feeding Pet Bowl",
    "handle": "sollora-three-layer-slow-feeding-pet-bowl",
    "url": "https://www.volas.net/products/sollora-three-layer-slow-feeding-pet-bowl",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0035_Vostara_Three-Layer_Slow-Feeding_Pet_Bowl.jpg?v=1788444299",
    "alt": "Round puzzle feeder with six coloured wedges and a dimpled surface",
}
POS = {
    "id": "gid://shopify/Product/16492628410717",
    "title": "Volas Posture Corrector",
    "handle": "sollora-posture-corrector",
    "url": "https://www.volas.net/products/sollora-posture-corrector",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0012_7a3a3176-14b4-4c41-a1e8-6dbe381b3ecf.jpg?v=1788444274",
    "alt": "Pink X-shaped back strap with a small round control at the crossing",
}
HAND = {
    "id": "gid://shopify/Product/16492628509021",
    "title": "Volas Hand Massager with Heating and Air Wave Technology",
    "handle": "sollora-hand-massager-with-heating-and-air-wave-technology",
    "url": "https://www.volas.net/products/sollora-hand-massager-with-heating-and-air-wave-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0063_Vostara_Hand_Massager_with_Heating_and_Air_Wave_Technology.jpg?v=1788444217",
    "alt": "Cream dome-shaped hand massager with three buttons on the top",
}
JUC = {
    "id": "gid://shopify/Product/16492628574557",
    "title": "Volas Mini USB Rechargeable Portable Juicer Cup",
    "handle": "sollora-mini-usb-rechargeable-portable-juicer-cup",
    "url": "https://www.volas.net/products/sollora-mini-usb-rechargeable-portable-juicer-cup",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0057_Vostara_Mini_USB_Rechargeable_Portable_Juicer_Cup.jpg?v=1788444160",
    "alt": "Portable bottle blender with a cream base, loop lid and orange drink",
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

p = EMS
arts.append(a(p, 4, "What One-Touch Operation Means on the Volas Foot Pad",
    "what-one-touch-foot-pad-means", "one-touch EMS foot pad",
    "The listing says easy one-touch operation. It does not name the programmes behind that button.",
    ["one-touch foot pad", "EMS foot pad", "Volas foot pad", "easy operation", "pulse pad", "buying guide", "default variant", "listed controls", "home foot pad", "product guide"],
    f"""<p>The {L(p)} listing ends with easy one-touch operation.</p>
<p>The first photo shows a small control at the top of the black pad. The page does not name modes, a timer or a remote. Use any booklet in the box for the button. One-touch is listing copy, not a published programme list.</p>
<p>See the {L(p, "Volas EMS foot pad")}.</p>"""))

arts.append(a(p, 5, "What Portable Home Therapy Means on This Foot Pad Listing",
    "what-home-therapy-foot-pad-means", "portable home therapy foot pad",
    "Home therapy is listing language. It is not a medical treatment or a clinic device statement.",
    ["home therapy listing", "portable foot pad", "Volas foot pad", "EMS pad", "honest listing", "buying guide", "not a medical device", "pulse massage", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes portable home therapy.</p>
<p>That phrase is not used here as a diagnosis, a rehab plan or a proven medical result. The pad is a consumer product with listed EMS microcurrent, pulse massage and one-touch wording. Ask a clinician if electrical foot pads are suitable for you.</p>
<p>Read the {L(p, "Volas foot pad details")}.</p>"""))

arts.append(a(p, 6, "Placing Your Feet on the Volas EMS Pad",
    "placing-feet-on-ems-pad", "how to place feet on a foot pad",
    "The first photo shows two outlined foot shapes. Sit down, place both feet, then use the listed one-touch control.",
    ["place feet on pad", "EMS foot pad use", "Volas foot pad", "foot outlines", "how-to", "one-touch pad", "home foot pad", "pulse pad", "default variant", "product guide"],
    f"""<p>The first {L(p)} photo is a black square pad with two outlined foot shapes.</p>
<p>Sit on a stable chair, put both feet on those outlines, then use the top control as the in-box steps describe. The page does not say to stand on it or to use it while walking. The image file name mentions a balance board; the picture is still a foot pad.</p>
<p>Open the {L(p, "Volas foot pad page")}.</p>"""))

arts.append(a(p, 7, "What Pulse Massage Means on the Volas Foot Pad",
    "what-pulse-massage-foot-pad-means", "pulse massage foot pad",
    "The listing says intelligent pulse massage and acupressure foot stimulation. Those are not proven clinical results.",
    ["pulse massage pad", "acupressure listing", "Volas foot pad", "EMS microcurrent", "honest listing", "buying guide", "foot stimulation wording", "default variant", "home pad", "product guide"],
    f"""<p>The {L(p)} listing includes intelligent pulse massage and acupressure foot stimulation.</p>
<p>Those are product-page lines. This article will not treat them as a medical outcome. No intensity scale is published. If a pulse feels wrong, stop and read any booklet; the listing has no extra troubleshooting.</p>
<p>See the {L(p, "Volas EMS foot pad listing")}.</p>"""))

arts.append(a(p, 8, "What the Volas EMS Foot Pad Listing Does Not Specify",
    "what-ems-foot-pad-listing-omits", "EMS foot pad specifications",
    "No size in centimetres, programme names, charge type or session time is published.",
    ["foot pad specifications", "missing EMS details", "Volas foot pad", "buying checklist", "honest listing", "default variant", "one-touch pad", "pulse listing", "home use", "product guide"],
    f"""<p>The {L(p)} page does not list a width, a battery, a USB type, named programmes or a minute timer.</p>
<p>It does list EMS microcurrent, pulse massage, acupressure wording, portable home therapy and one-touch operation. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas foot pad details")}.</p>"""))

arts.append(a(p, 9, "Using the Volas Foot Pad at Home",
    "using-ems-foot-pad-at-home", "use an EMS foot pad at home",
    "Use it seated, on a dry floor, with the listed one-touch control. The page does not set a daily schedule.",
    ["home foot pad", "use EMS pad", "Volas foot pad", "how-to", "seated use", "one-touch", "portable pad", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} is listed as portable for home use.</p>
<p>Keep the pad dry, sit down, place both feet, and use the control. The listing does not say how many minutes or how often. Do not invent a routine. Skip the pad if a clinician has told you not to use electrical foot devices.</p>
<p>Open the {L(p, "Volas EMS foot pad")}.</p>"""))

arts.append(a(p, 10, "Who Should Treat the Volas Foot Pad as a Weak Fit",
    "when-ems-foot-pad-is-a-weak-fit", "EMS foot pad buying limits",
    "It is a weaker buy if you need a published size, a medical-device mark or named programmes.",
    ["EMS pad limits", "who should skip", "Volas foot pad", "buying guide", "honest listing", "missing programmes", "default variant", "home therapy wording", "product guide", "consumer pad"],
    f"""<p>The {L(p)} may not suit you if you need centimetres, a clinician’s device, or a named mode list. Those are not on the page.</p>
<p>It may still suit someone who wants the listed one-touch foot pad and accepts consumer wellness wording rather than medical claims.</p>
<p>Compare that with the {L(p, "Volas foot pad page")}.</p>"""))

p = PIL
arts.append(a(p, 1, "What the Volas Walking Pillow Listing Actually Says",
    "what-walking-pillow-listing-says", "toddler walking head pillow",
    "The title says infant. The bullets say toddlers learning to walk, with straps and cartoon styles. Check both.",
    ["walking pillow", "toddler head pad", "Volas walking pillow", "adjustable straps", "learning to walk", "cartoon pillow", "honest listing", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} title says infant anti-fall head protection. The bullets say gentle head and back protection for toddlers, lightweight fabric, adjustable straps, cartoon styles and little ones learning to walk.</p>
<p>Infant and toddler are not the same age group. There is one default variant. This article will not invent an age in months. Anti-fall is listing language, not a proven injury result.</p>
<p>See the {L(p, "Volas walking pillow page")}.</p>"""))

arts.append(a(p, 2, "What the Volas Walking Pillow Photos Show",
    "what-walking-pillow-photos-show", "turtle walking pillow photo",
    "The first photo is a white-and-green turtle-shaped wearable: a ring at the head and a shell on the back.",
    ["walking pillow photo", "turtle head pad", "Volas walking pillow", "what it looks like", "cartoon style", "buying visual", "wearable pad", "default variant", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a turtle-shaped pad: a white ring with a hole, a small crown, and a green shell.</p>
<p>That is a wearable walking style, not a cot mattress. Cartoon styles are listed; no extra colour option is published. Use the photo, not an invented baby-sleep scene.</p>
<p>Look at the {L(p, "Volas pillow images")}.</p>"""))

arts.append(a(p, 3, "How the Adjustable Straps Are Listed on the Walking Pillow",
    "walking-pillow-adjustable-straps", "adjustable toddler walking pillow",
    "The listing says adjustable straps for a snug fit. It does not show the strap path or a chest size.",
    ["adjustable walking pillow", "snug fit straps", "Volas walking pillow", "toddler pad", "how-to", "listed straps", "buying guide", "default variant", "wearable pillow", "product guide"],
    f"""<p>The {L(p)} listing includes adjustable straps for a snug fit.</p>
<p>The first photo does not show the straps clearly. Check the other images for how it sits on a child. Snug is not a measurement. An adult should fit it and stay with the child.</p>
<p>Open the {L(p, "Volas walking pillow")}.</p>"""))

arts.append(a(p, 4, "Anti-Fall Wording Is Not a Safety Guarantee",
    "walking-pillow-not-a-safety-guarantee", "anti-fall pillow listing",
    "Anti-fall and protection are listing words. They do not mean the pad will stop a fall or an injury.",
    ["anti-fall listing", "not a guarantee", "Volas walking pillow", "honest listing", "toddler pad", "buying caution", "supervise walking", "default variant", "head pad", "product guide"],
    f"""<p>The {L(p)} title uses anti-fall and protection. The first bullet uses protection for toddlers.</p>
<p>Those words are not a test report or a promise the child will not fall. Stay with a child who is learning to walk. This pad does not replace adult supervision or medical advice after a bump.</p>
<p>Read the {L(p, "Volas pillow listing")} for the written bullets only.</p>"""))

arts.append(a(p, 5, "This Volas Pillow Is Not Listed as a Sleep Cushion",
    "walking-pillow-not-a-sleep-cushion", "not a crib pillow",
    "The listing is for little ones learning to walk. It does not say cot, Moses basket or overnight sleep.",
    ["not a sleep pillow", "walking pad not crib", "Volas walking pillow", "learning to walk", "honest listing", "toddler wearable", "buying caution", "default variant", "head and back pad", "product guide"],
    f"""<p>The {L(p)} listing points to learning to walk, straps and cartoon styles.</p>
<p>It does not say to put this in a cot or to use it for sleep. The first photo is a wearable turtle pad. Do not treat it as a baby sleep pillow.</p>
<p>See the {L(p, "Volas walking pillow details")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Walking Pillow Is For",
    "who-the-walking-pillow-is-for", "who a toddler walking pillow is for",
    "It may suit a carer of a toddler who is learning to walk and will supervise. It is a weaker fit if you need a listed age in months.",
    ["who needs a walking pillow", "toddler head pad", "Volas walking pillow", "buying guide", "learning to walk", "adjustable straps", "default variant", "honest listing", "cartoon pad", "product guide"],
    f"""<p>The {L(p)} may suit someone who wants the listed strap-on walking pad and has checked the turtle photo.</p>
<p>It is a weaker fit if you need a published age, a size chart or a documented safety standard. Infant is in the title; toddlers learning to walk is in the bullets. An adult still has to supervise.</p>
<p>Open the {L(p, "Volas walking pillow page")}.</p>"""))

arts.append(a(p, 7, "What Cartoon Styles Means on the Volas Walking Pillow",
    "walking-pillow-cartoon-styles", "cartoon toddler walking pillow",
    "The listing says adorable cartoon styles. There is one default variant. The first photo is a turtle.",
    ["cartoon walking pillow", "turtle pillow", "Volas walking pillow", "listed styles", "default variant", "buying guide", "toddler pad", "honest listing", "wearable pillow", "product guide"],
    f"""<p>The {L(p)} listing says adorable cartoon styles kids enjoy.</p>
<p>No second style is offered on the page. The first photo is a turtle. Do not assume a colour picker. If you want a different cartoon, this listing does not show one.</p>
<p>Look at the {L(p, "Volas pillow photo")}.</p>"""))

arts.append(a(p, 8, "What the Volas Walking Pillow Listing Does Not Specify",
    "what-walking-pillow-listing-omits", "walking pillow size",
    "No age in months, chest size, weight or wash method is published.",
    ["walking pillow specifications", "missing pillow size", "Volas walking pillow", "buying checklist", "honest listing", "default variant", "adjustable straps", "toddler pad", "listed fabric", "product guide"],
    f"""<p>The {L(p)} page does not list months of age, a chest measurement, a gram weight or a wash cycle.</p>
<p>It does list toddler walking use, lightweight fabric, adjustable straps and cartoon styles. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas walking pillow details")}.</p>"""))

arts.append(a(p, 9, "The Listed Fabric on the Volas Walking Pillow",
    "walking-pillow-listed-fabric", "lightweight walking pillow",
    "The listing says lightweight, airy and comfortable fabric. It does not name the fibre.",
    ["lightweight walking pillow", "airy fabric listing", "Volas walking pillow", "comfortable pad", "buying guide", "toddler wearable", "default variant", "listed material", "cartoon pillow", "product guide"],
    f"""<p>The {L(p)} listing includes lightweight, airy and comfortable fabric.</p>
<p>No fibre name, tog rating or wash temperature is published. Comfortable is listing copy. Use the photo for the knit-looking white ring and green shell.</p>
<p>See the {L(p, "Volas pillow listing")}.</p>"""))

arts.append(a(p, 10, "Putting the Volas Walking Pillow On for a Walk",
    "how-to-put-on-walking-pillow", "how to put on a walking pillow",
    "An adult should fit the listed straps, check the photo, and stay with the child. No step diagram is published.",
    ["put on walking pillow", "fit toddler pad", "Volas walking pillow", "how-to", "adjustable straps", "supervise walking", "cartoon pad", "default variant", "learning to walk", "product guide"],
    f"""<p>If you use the {L(p)}, an adult should fit the adjustable straps and check that the pad sits as the photos show.</p>
<p>Stay with the child. The page does not print a putting-on diagram or a maximum wear time. Stop if the straps rub or the pad slips. This is still not a fall-prevention guarantee.</p>
<p>Open the {L(p, "Volas walking pillow")}.</p>"""))

p = BOWL
arts.append(a(p, 1, "How to Use the Volas Slow-Feeding Pet Bowl",
    "how-to-use-three-layer-slow-feeder", "how to use a slow feeding pet bowl",
    "Put food on the listed slow-feeding surface, set it on a stable floor, and stay nearby. One default variant is listed.",
    ["slow feeder bowl", "how to use a slow feeder", "Volas pet bowl", "Pets collection", "food-grade PP", "interactive feeding", "default variant", "buying guide", "mealtime bowl", "product guide"],
    f"""<p>The {L(p)} is listed as a three-level interactive slow feeding system in food-grade PP, compact, stable and simple to clean. It sits in Pets.</p>
<p>Add dry or wet food the surface can hold. The first photo is a flat round puzzle tray with six wedges, not a stack of three dishes. Stay with your pet. Digestion and safer-eating lines are not treated as proven here.</p>
<p>See the {L(p, "Volas slow feeder")} in Pets.</p>"""))

arts.append(a(p, 2, "Three-Layer Listing vs the Volas Feeder Photo",
    "three-layer-bowl-vs-photo", "three layer slow feeder photo",
    "The title says three-layer bowl. The first photo is a single round puzzle tray with six coloured wedges.",
    ["three-layer feeder", "slow feeder photo", "Volas pet bowl", "Pets collection", "honest listing", "puzzle feeder", "buying visual", "default variant", "what you get", "product guide"],
    f"""<p>The {L(p)} title and first bullet say three-layer / three-level. The first photo is one round dimpled tray divided into six wedges, with a bone mark in the centre.</p>
<p>Shop both. This article will not invent three stacked bowls. If you need a deep dish, the photo may not match that idea.</p>
<p>Compare the {L(p, "Volas feeder images")}.</p>"""))

arts.append(a(p, 3, "What Food-Grade PP Means on the Volas Pet Bowl",
    "what-food-grade-pp-bowl-means", "food grade PP slow feeder",
    "The listing says durable food-grade PP plastic. It does not name a certificate or a dishwasher cycle.",
    ["food-grade PP", "PP pet bowl", "Volas pet bowl", "Pets collection", "plastic feeder", "material listing", "buying guide", "slow feeder", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes durable food-grade PP plastic construction.</p>
<p>PP is the named plastic. No test mark or wash temperature is published. Simple to clean is a separate bullet. Do not add a dishwasher step.</p>
<p>Read the {L(p, "Volas bowl details")}.</p>"""))

arts.append(a(p, 4, "Digestion and Safer Eating Are Listing Copy",
    "slow-feeder-digestion-listing-copy", "slow feeder digestion claim",
    "Better digestion and safer eating are on the page. They are not used here as proven results.",
    ["slow feeder digestion", "safer eating listing", "Volas pet bowl", "Pets collection", "honest listing", "buying guide", "interactive feeding", "default variant", "mealtime", "product guide"],
    f"""<p>The {L(p)} listing says it supports better digestion and safer eating, and encourages mental stimulation at mealtime.</p>
<p>Those are merchant lines, not a veterinary study. Use the feeder as a slower mealtime surface if that is what you want. Ask a veterinarian about your own pet’s diet.</p>
<p>Open the {L(p, "Volas slow feeder listing")}.</p>"""))

arts.append(a(p, 5, "How to Clean the Listed Simple-to-Clean Bowl",
    "how-to-clean-slow-feeder-bowl", "how to clean a slow feeder",
    "The listing says simple to clean. It does not publish dishwasher, soap or temperature rules.",
    ["clean a slow feeder", "wash pet bowl", "Volas pet bowl", "Pets collection", "simple to clean", "PP plastic", "how-to", "default variant", "food-grade bowl", "product guide"],
    f"""<p>The {L(p)} listing says simple to clean.</p>
<p>After a meal, empty leftover food and wash the tray. The page does not say dishwasher-safe. Dry it before the next use. Inspect the dimples; stop if the plastic cracks.</p>
<p>See the {L(p, "Volas pet bowl page")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Slow-Feeding Bowl Is For",
    "who-the-slow-feeder-bowl-is-for", "who a slow feeding bowl is for",
    "It suits someone who wants a puzzle-style feeder in Pets and can accept a three-layer title against a flat photo.",
    ["who needs a slow feeder", "Volas pet bowl", "Pets collection", "buying guide", "puzzle feeder", "default variant", "food-grade PP", "honest listing", "mealtime", "product guide"],
    f"""<p>The {L(p)} may suit a pet owner who wants a slower mealtime surface and is comfortable with the round puzzle photo.</p>
<p>It is a weaker fit if you need a listed diameter, a steel bowl or a proven digestion result. Those are not cleanly specified.</p>
<p>Open the {L(p, "Volas slow feeder")} in Pets.</p>"""))

arts.append(a(p, 7, "Volas Slow-Feeder Bowl or Lick Pad: Which Listing Matches",
    "slow-feeder-bowl-or-lick-pad", "slow feeder vs lick mat",
    "This listing is a PP puzzle feeder. The silicone lick pad is a different Pets product.",
    ["slow feeder vs lick mat", "PP bowl or silicone pad", "Volas pet bowl", "Pets collection", "buying comparison", "puzzle feeder", "mealtime", "default variant", "food-grade PP", "product guide"],
    f"""<p>The {L(p)} is listed as food-grade PP with a three-level slow feeding system.</p>
<p>A silicone lick pad with suction is a different Volas Pets product. If you want the round puzzle tray in the photo, stay with this page. If you want a suctioned silicone mat, that is not this listing.</p>
<p>See the {L(p, "Volas three-layer feeder")} when you want this tray.</p>"""))

arts.append(a(p, 8, "What the Volas Slow-Feeder Listing Does Not Specify",
    "what-slow-feeder-bowl-listing-omits", "slow feeder bowl size",
    "No diameter, dishwasher mark, pet weight or colour option is published.",
    ["slow feeder specifications", "missing bowl size", "Volas pet bowl", "Pets collection", "buying checklist", "honest listing", "default variant", "PP feeder", "three-level listing", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a dishwasher icon, a pet size or a colour picker.</p>
<p>The photo shows several wedge colours on one tray. The variants are still default title only. Shop the written PP, slow-feeding and easy-clean lines plus that photo.</p>
<p>Read the {L(p, "Volas bowl details")}.</p>"""))

arts.append(a(p, 9, "What Compact and Stable Means on the Volas Feeder",
    "what-compact-stable-feeder-means", "compact stable slow feeder",
    "The listing says compact, stable and simple to clean. It does not give a non-slip rating.",
    ["compact pet bowl", "stable slow feeder", "Volas pet bowl", "Pets collection", "listed stability", "buying guide", "default variant", "PP tray", "mealtime", "product guide"],
    f"""<p>The {L(p)} listing includes compact, stable and simple to clean.</p>
<p>Stable is listing copy, not a rubber-foot spec. Put the tray on a flat floor you can watch. If it slides, move it; the page does not name a mat.</p>
<p>Open the {L(p, "Volas slow feeder page")}.</p>"""))

arts.append(a(p, 10, "Using the Volas Feeder for Mealtime Enrichment",
    "slow-feeder-for-mealtime-enrichment", "interactive slow feeding",
    "The listing says a three-level interactive system and mental stimulation at mealtime. Spread food into the dimples you see.",
    ["interactive slow feeding", "mealtime enrichment", "Volas pet bowl", "Pets collection", "how-to", "puzzle feeder", "mental stimulation listing", "default variant", "food-grade PP", "product guide"],
    f"""<p>The {L(p)} listing calls it a three-level interactive slow feeding system that encourages mental stimulation at mealtime.</p>
<p>Spread food into the dimpled wedges in the photo so your pet works along the surface. Mental stimulation is listing language. Stay nearby and pick the tray up when the meal is done.</p>
<p>See the {L(p, "Volas pet bowl")} in Pets.</p>"""))

p = POS
arts.append(a(p, 1, "How to Wear the Volas Posture Corrector",
    "how-to-wear-volas-posture-corrector", "how to wear a posture corrector",
    "The listing says adjustable straps for daily wear. The first photo is a pink X-back strap with a small control pod.",
    ["how to wear a posture corrector", "Volas posture corrector", "adjustable straps", "X-back strap", "daily wear", "vibration reminder", "buying guide", "default variant", "how-to", "product guide"],
    f"""<p>The {L(p)} is listed with intelligent vibration reminders, support for a straighter back and spinal alignment wording, lightweight breathable daily wear, adjustable straps and a CE certified line.</p>
<p>The first photo is a pink X-shaped strap with a round pod at the crossing. Put the X on your back as that photo suggests, then adjust the straps. No size chart is published. Alignment wording is not a medical result.</p>
<p>See the {L(p, "Volas posture corrector page")}.</p>"""))

arts.append(a(p, 2, "What Vibration Reminders Mean on the Volas Posture Strap",
    "what-posture-vibration-reminders-mean", "posture corrector vibration reminder",
    "The listing says intelligent vibration reminders for improved posture. It does not name a sensitivity setting.",
    ["vibration posture strap", "posture reminder", "Volas posture corrector", "intelligent vibration", "buying guide", "default variant", "listed feature", "daily wear", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing opens with intelligent vibration reminders for improved posture.</p>
<p>Improved posture is listing copy. The page does not say when it buzzes or how to change that. Use any in-box control on the pod you see in the photo.</p>
<p>Read the {L(p, "Volas posture corrector details")}.</p>"""))

arts.append(a(p, 3, "Spinal Alignment Wording Is Not a Treatment Claim",
    "posture-corrector-not-a-treatment", "posture corrector spinal alignment",
    "Straighter back and proper spinal alignment are on the page. They are not a diagnosis or a cure.",
    ["not a treatment", "spinal alignment listing", "Volas posture corrector", "honest listing", "buying caution", "adjustable strap", "default variant", "vibration strap", "daily wear", "product guide"],
    f"""<p>The {L(p)} listing says it supports a straighter back and proper spinal alignment.</p>
<p>Those phrases are not used here as a medical result. Do not use this page instead of a clinician. The product is a consumer strap with listed vibration reminders and adjustable fit.</p>
<p>Open the {L(p, "Volas posture corrector listing")}.</p>"""))

arts.append(a(p, 4, "Adjustable Straps on the Volas Posture Corrector",
    "posture-corrector-adjustable-straps", "adjustable posture corrector",
    "The listing says adjustable straps for a personalised secure fit. No centimetre chart is published.",
    ["adjustable posture strap", "secure fit listing", "Volas posture corrector", "how-to", "X-back", "buying guide", "default variant", "daily wear", "listed straps", "product guide"],
    f"""<p>The {L(p)} listing includes adjustable straps for a personalized secure fit.</p>
<p>The first photo shows sliders on a pink strap. Personalised is listing copy, not a size name. If the strap cuts in or sits loose, do not force a day’s wear; the page has no size guide.</p>
<p>See the {L(p, "Volas posture corrector")}.</p>"""))

arts.append(a(p, 5, "What CE Certified Means on This Posture Listing",
    "what-ce-certified-posture-listing-means", "CE certified posture corrector",
    "The listing says CE certified for trusted safety and quality. It does not name a directive or a certificate number.",
    ["CE certified listing", "posture strap CE", "Volas posture corrector", "honest listing", "buying guide", "default variant", "listed safety wording", "daily wear", "adjustable strap", "product guide"],
    f"""<p>The {L(p)} listing says CE certified for trusted safety and quality.</p>
<p>That is the wording on the page. This article will not invent a directive, a notified body or a test report. Trusted safety is marketing around that CE line.</p>
<p>Read the {L(p, "Volas posture corrector details")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Posture Corrector Is For",
    "who-the-posture-corrector-is-for", "who a posture corrector is for",
    "It may suit someone who wants a listed vibration strap and can accept missing size and colour options.",
    ["who needs a posture strap", "Volas posture corrector", "buying guide", "vibration reminder", "adjustable straps", "default variant", "daily wear", "honest listing", "X-back strap", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed vibration reminders and adjustable X-back, and the pink photo is acceptable.</p>
<p>It is a weaker fit if you need a published size, a second colour or a medical-device claim. Those are not on the page.</p>
<p>Open the {L(p, "Volas posture corrector page")}.</p>"""))

arts.append(a(p, 7, "What the Volas Posture Corrector Photo Shows",
    "what-posture-corrector-photo-shows", "posture corrector photo",
    "The first photo is a pink X-back strap with a small screen-like pod at the centre.",
    ["posture strap photo", "pink posture corrector", "Volas posture corrector", "X-back photo", "buying visual", "default variant", "vibration pod", "what it looks like", "daily wear", "product guide"],
    f"""<p>The first {L(p)} photo shows a pink X-shaped strap and a round pod with a small display at the crossing.</p>
<p>There is no colour option on the page. The photo is the colour you can see. The pod matches the listed vibration-reminder idea; the page does not name the screen functions.</p>
<p>Look at the {L(p, "Volas posture corrector image")}.</p>"""))

arts.append(a(p, 8, "What the Volas Posture Corrector Listing Omits",
    "what-posture-corrector-listing-omits", "posture corrector size",
    "No chest size, wear-time limit, battery type or colour picker is published.",
    ["posture corrector specifications", "missing strap size", "Volas posture corrector", "buying checklist", "honest listing", "default variant", "adjustable straps", "CE listing", "vibration strap", "product guide"],
    f"""<p>The {L(p)} page does not list a size name, a battery, a charge port or a maximum wear time.</p>
<p>It does list vibration reminders, alignment wording, lightweight breathable daily wear, adjustable straps and a CE line. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas posture corrector details")}.</p>"""))

arts.append(a(p, 9, "Daily Wear Language on the Volas Posture Strap",
    "posture-corrector-daily-wear", "daily wear posture corrector",
    "The listing says lightweight and breathable for comfortable daily wear. It does not set hours per day.",
    ["daily wear posture strap", "breathable corrector", "Volas posture corrector", "lightweight strap", "buying guide", "how-to", "default variant", "adjustable fit", "listed comfort", "product guide"],
    f"""<p>The {L(p)} listing includes lightweight and breathable for comfortable daily wear.</p>
<p>Daily wear is lifestyle language, not an eight-hour instruction. Start with a short try-on if the strap is new to you; the page does not print a schedule. Stop if it rubs.</p>
<p>See the {L(p, "Volas posture corrector")}.</p>"""))

arts.append(a(p, 10, "Lightweight and Breathable on This Posture Listing",
    "posture-corrector-lightweight-breathable", "lightweight breathable posture corrector",
    "Lightweight and breathable are listed. No fabric name or gram weight is published.",
    ["lightweight posture strap", "breathable listing", "Volas posture corrector", "material wording", "buying guide", "default variant", "daily wear", "X-back", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says lightweight and breathable.</p>
<p>The page does not name a mesh, an elastane or a weight. Use the pink strap in the photo to judge the look. Breathable is not a lab score.</p>
<p>Open the {L(p, "Volas posture corrector listing")}.</p>"""))

p = HAND
arts.append(a(p, 1, "How to Use the Volas Hand Massager",
    "how-to-use-volas-hand-massager", "how to use a hand massager",
    "The listing names warmth, air-pressure massage, various settings and a portable design. No button map is published.",
    ["how to use a hand massager", "Volas hand massager", "heated hand massager", "air wave massager", "Electrics", "portable massager", "buying guide", "default variant", "how-to", "product guide"],
    f"""<p>The {L(p)} is listed to help ease hand tension and everyday fatigue, with soothing warmth, air-pressure massage, various settings and a compact portable design. It sits in Electrics. There is one default variant.</p>
<p>The first photo is a cream dome with three buttons. Use any in-box steps for those buttons. Tension and fatigue lines are not treated as proven medical results.</p>
<p>See the {L(p, "Volas hand massager")} in Electrics.</p>"""))

arts.append(a(p, 2, "What Soothing Warmth Means on the Volas Hand Massager",
    "what-hand-massager-warmth-means", "heated hand massager",
    "The listing says soothing warmth for enhanced comfort. It does not publish a temperature.",
    ["heated hand massager", "soothing warmth", "Volas hand massager", "Electrics", "listed heat", "buying guide", "default variant", "air wave", "portable massager", "product guide"],
    f"""<p>The {L(p)} listing includes soothing warmth for enhanced comfort.</p>
<p>No °C figure is published. Do not invent a heat setting. If warmth feels too much, stop; the page has no extra caution list.</p>
<p>Read the {L(p, "Volas hand massager details")}.</p>"""))

arts.append(a(p, 3, "What Air-Pressure Massage Means on This Listing",
    "what-air-pressure-hand-massager-means", "air pressure hand massager",
    "The listing says air-pressure massage for relaxing relief. It does not name a pressure range.",
    ["air pressure massager", "air wave hand massager", "Volas hand massager", "Electrics", "listed massage", "buying guide", "default variant", "relaxing relief wording", "portable", "product guide"],
    f"""<p>The {L(p)} listing includes air-pressure massage for relaxing relief.</p>
<p>Air wave is also in the product title. No kPa or chamber count is published. Relaxing relief is listing copy, not a clinical outcome.</p>
<p>Open the {L(p, "Volas hand massager page")}.</p>"""))

arts.append(a(p, 4, "What Various Settings Means on the Volas Hand Massager",
    "hand-massager-various-settings", "hand massager settings",
    "The listing says various massage settings for personalised use. Those settings are not named.",
    ["hand massager settings", "personalised massage", "Volas hand massager", "Electrics", "listed modes", "buying guide", "default variant", "three buttons photo", "portable massager", "product guide"],
    f"""<p>The {L(p)} listing says various massage settings for personalized use.</p>
<p>The settings are not named. The first photo shows three buttons; this article will not invent their functions. Use the booklet if one is in the box.</p>
<p>See the {L(p, "Volas hand massager listing")}.</p>"""))

arts.append(a(p, 5, "Using the Volas Hand Massager as a Portable Device",
    "portable-hand-massager-travel", "portable hand massager",
    "The listing says compact and portable for travel. Charge details are not published.",
    ["portable hand massager", "travel massager", "Volas hand massager", "Electrics", "compact design", "buying guide", "default variant", "how-to", "listed travel", "product guide"],
    f"""<p>The {L(p)} listing includes a compact and portable design for travel.</p>
<p>The first photo is a small cream dome. No bag, battery hour or charger type is listed. Charge it using any in-box cable before you pack it.</p>
<p>Open the {L(p, "Volas hand massager")} in Electrics.</p>"""))

arts.append(a(p, 6, "Who the Volas Hand Massager Is For",
    "who-the-hand-massager-is-for", "who a hand massager is for",
    "It may suit someone who wants listed warmth and air-pressure in a compact shell, and can accept missing setting names.",
    ["who needs a hand massager", "Volas hand massager", "Electrics", "buying guide", "heated massager", "air wave", "default variant", "portable", "honest listing", "product guide"],
    f"""<p>The {L(p)} may suit you if the listed warmth, air-pressure and portable lines are enough.</p>
<p>It is a weaker fit if you need a published temperature, named programmes or a medical-device statement. Tension and fatigue wording is not a treatment claim.</p>
<p>See the {L(p, "Volas hand massager page")}.</p>"""))

arts.append(a(p, 7, "What the Volas Hand Massager Photo Shows",
    "what-hand-massager-photo-shows", "hand massager photo",
    "The first photo is a cream dome with three round buttons and a small switch mark.",
    ["hand massager photo", "what it looks like", "Volas hand massager", "Electrics", "cream massager", "three buttons", "buying visual", "default variant", "portable shell", "product guide"],
    f"""<p>The first {L(p)} photo shows a cream dome-shaped unit with three buttons and a tiny switch below them.</p>
<p>The hand opening is not visible in this frame. Check other images for how a hand goes in. There is no colour option.</p>
<p>Look at the {L(p, "Volas hand massager images")}.</p>"""))

arts.append(a(p, 8, "What the Volas Hand Massager Listing Omits",
    "what-hand-massager-listing-omits", "hand massager specifications",
    "No temperature, pressure figure, timer, battery hour or charger type is published.",
    ["hand massager specifications", "missing massager details", "Volas hand massager", "Electrics", "buying checklist", "honest listing", "default variant", "air wave", "portable", "product guide"],
    f"""<p>The {L(p)} page does not list a heat number, an air-pressure figure, a session time or a USB type.</p>
<p>It does list tension and fatigue wording, warmth, air-pressure massage, various settings and a portable design. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas hand massager details")}.</p>"""))

arts.append(a(p, 9, "Tension and Fatigue Wording on the Hand Massager Page",
    "hand-massager-tension-wording", "hand massager everyday fatigue",
    "Ease hand tension and everyday fatigue is listing copy, not a proven medical result.",
    ["hand tension listing", "everyday fatigue wording", "Volas hand massager", "Electrics", "honest listing", "buying guide", "not a treatment", "default variant", "heated massager", "product guide"],
    f"""<p>The {L(p)} listing says it helps ease hand tension and everyday fatigue.</p>
<p>Those lines are not used here as a clinical outcome. If your hands hurt, speak to a clinician. The device, if you buy it, is still the listed warmth and air-pressure consumer product.</p>
<p>Open the {L(p, "Volas hand massager listing")}.</p>"""))

arts.append(a(p, 10, "Using the Volas Hand Massager Day to Day",
    "using-hand-massager-day-to-day", "everyday hand massager",
    "Use it as a compact Electrics product with the listed warmth and air-pressure lines. No daily schedule is published.",
    ["everyday hand massager", "use a hand massager", "Volas hand massager", "Electrics", "how-to", "portable", "warmth listing", "air pressure", "default variant", "product guide"],
    f"""<p>The {L(p)} is framed for everyday comfort and travel.</p>
<p>Sit down, use the in-box steps for the three buttons, and stop if heat or pressure feels wrong. The page does not set minutes per day. Keep it dry unless a booklet says otherwise.</p>
<p>See the {L(p, "Volas hand massager")} in Electrics.</p>"""))

p = JUC
arts.append(a(p, 1, "What the Volas Portable Juicer Cup Listing Says",
    "what-portable-juicer-cup-listing-says", "USB portable juicer cup",
    "The listing names a 6-blade 18,000 RPM blend, USB rechargeable use, a 400ml cup, food-safe materials and smoothies, shakes and juices.",
    ["portable juicer cup", "USB blender cup", "Volas juicer", "400ml blender", "18000 RPM", "food-safe cup", "buying guide", "default variant", "personal blender", "product guide"],
    f"""<p>The {L(p)} listing says high-speed 6-blade blending at 18,000 RPM, USB rechargeable use, a 400ml compact cup, food-safe materials and use for smoothies, shakes and fresh juices. There is one default variant.</p>
<p>Those figures are what the page publishes. Charge time and a blade-steel grade are not listed. The first photo is a bottle with a cream base and a loop lid.</p>
<p>See the {L(p, "Volas juicer cup page")}.</p>"""))

arts.append(a(p, 2, "What the Volas Juicer Cup Photos Show",
    "what-juicer-cup-photos-show", "portable blender cup photo",
    "The first photo is a clear bottle with a cream base, a loop lid and an orange drink with a citrus slice.",
    ["juicer cup photo", "portable blender photo", "Volas juicer", "what it looks like", "loop lid bottle", "buying visual", "default variant", "400ml listing", "USB cup", "product guide"],
    f"""<p>The first {L(p)} photo shows a tall bottle, a cream textured base, a silver-and-cream loop lid, and an orange drink with a slice inside.</p>
<p>The drink in the photo is styling. The listing names smoothies, shakes and juices; it does not name a recipe. No colour option is listed.</p>
<p>Look at the {L(p, "Volas juicer images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas Portable Juicer Cup Is For",
    "who-the-portable-juicer-cup-is-for", "who a portable juicer cup is for",
    "It may suit someone who wants a listed 400ml USB cup with a 6-blade 18,000 RPM line, and can accept missing charge time.",
    ["who needs a juicer cup", "portable blender cup", "Volas juicer", "USB rechargeable", "400ml cup", "buying guide", "default variant", "personal blender", "listed RPM", "product guide"],
    f"""<p>The {L(p)} may suit you if a 400ml USB cup and the listed 6-blade 18,000 RPM line are enough.</p>
<p>It is a weaker fit if you need a published charge minute, a dishwasher mark or a spare cup. Those are not on the page. Food-safe materials are listed without a named plastic.</p>
<p>Open the {L(p, "Volas juicer cup")} if that profile is you.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]

existing = {
    "what-ems-foot-pad-listing-says",
    "what-ems-foot-pad-photos-show",
    "who-the-ems-foot-pad-is-for",
}
assert existing.isdisjoint(handles)

live = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))
overlap = {n["handle"] for n in live}.intersection(handles)
assert not overlap, overlap

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next4-{i:02d}.json"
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
        "tags": art["tags"],
    })
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-004-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [{"handle": "sollora-rainbow-teenie-stress-relief-ball", "reason": "First image is third-party branded packaging; not used to fill the 50."}],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
