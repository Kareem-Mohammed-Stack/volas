import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-008"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next8")
OUT.mkdir(parents=True, exist_ok=True)

STOOL = {
    "id": "gid://shopify/Product/16492630212957",
    "title": "Volas Portable Adjustable Telescopic Folding Stool",
    "handle": "medieval-style-rabbit-family-figurine",
    "url": "https://www.volas.net/products/medieval-style-rabbit-family-figurine",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0014_281d1cfbc36899fdd93f70c019a10f4d.jpg?v=1788454099",
    "alt": "Cream telescopic folding stool with a black carry strap",
}
MALT = {
    "id": "gid://shopify/Product/16492630311261",
    "title": "Volas Piece Maltose Stress Relief Toys Set",
    "handle": "piece-maltose-stress-relief-toys-set",
    "url": "https://www.volas.net/products/piece-maltose-stress-relief-toys-set",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0049_Vostara_Piece_Maltose_Stress_Relief_Toys_Set.jpg?v=1788439743",
    "alt": "Purple gift box labelled squishy giftbox with eight food-shaped toys on the lid",
}
BOARD = {
    "id": "gid://shopify/Product/16492630442333",
    "title": "Volas Ankle Balance Board",
    "handle": "ankle-balance-board",
    "url": "https://www.volas.net/products/ankle-balance-board",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0016_92beaa5e-badb-455f-a03b-5640481461ea_1.jpg?v=1788454099",
    "alt": "Folding light-wood board with two black rectangular pads",
}
WRAP = {
    "id": "gid://shopify/Product/16492630671709",
    "title": "Volas TheraWrap",
    "handle": "therawrap™",
    "url": "https://www.volas.net/products/therawrap%E2%84%A2",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0036_Vostara_TheraWrap.jpg?v=1788439362",
    "alt": "Black fingerless wrist wrap on an open hand",
}
STAR = {
    "id": "gid://shopify/Product/16492630835549",
    "title": "Volas USB Star Projection Lamp",
    "handle": "usb-star-projection-lamp",
    "url": "https://www.volas.net/products/usb-star-projection-lamp",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0033_Vostara_USB_Star_Projection_Lamp.jpg?v=1788439221",
    "alt": "White USB lamp with a hook stem and a perforated top",
}
JEWEL = {
    "id": "gid://shopify/Product/16492630966621",
    "title": "Volas Portable Dual Layer Jewelry Storage Box",
    "handle": "portable-dual-layer-jewelry-storage-box",
    "url": "https://www.volas.net/products/portable-dual-layer-jewelry-storage-box",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0013_Gemini_Generated_Image_7rpisl7rpisl7rpi.jpg?v=1788439103",
    "alt": "Open black jewellery case with a cream lining, earring holes and ring slots",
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

p = STOOL
arts.append(a(p, 4, "Portable and Lightweight on the Folding Stool",
    "portable-lightweight-folding-stool", "portable lightweight folding stool",
    "The listing says a portable and lightweight design. No weight in grams is published.",
    ["portable folding stool", "lightweight stool", "Volas stool", "listed weight", "buying guide", "default variant", "telescopic stool", "carry strap", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a portable and lightweight design.</p>
<p>Lightweight is listing copy. No gram weight is published. The first photo shows a black strap on the cream seat. The page URL handle still reads like a figurine; the product is the stool.</p>
<p>See the {L(p, "Volas folding stool details")}.</p>"""))

arts.append(a(p, 5, "Adjustable Telescopic Height on the Stool",
    "adjustable-telescopic-folding-stool", "adjustable telescopic stool",
    "The listing says adjustable telescopic height. Open and closed heights are not published.",
    ["adjustable height stool", "telescopic folding stool", "Volas stool", "listed height", "buying guide", "default variant", "portable seat", "honest listing", "how-to", "product guide"],
    f"""<p>The {L(p)} listing says adjustable telescopic height.</p>
<p>The first photo is one open cream column. This article will not invent centimetres. Extend and lock it as any booklet describes before you sit.</p>
<p>Read the {L(p, "Volas stool listing")}.</p>"""))

arts.append(a(p, 6, "Sturdy Construction Wording on the Stool",
    "sturdy-folding-stool-listing", "sturdy telescopic stool",
    "Strong and sturdy construction is listing copy, not a published weight limit.",
    ["sturdy folding stool", "strong stool listing", "Volas stool", "honest listing", "buying guide", "default variant", "telescopic", "portable stool", "weight limit missing", "product guide"],
    f"""<p>The {L(p)} listing includes strong and sturdy construction.</p>
<p>Those words are merchant copy. No kilogram limit is published. Sit straight on the seat and do not stand on it unless a booklet says you can.</p>
<p>Open the {L(p, "Volas folding stool page")}.</p>"""))

arts.append(a(p, 7, "Indoor and Outdoor Use on the Stool Listing",
    "folding-stool-indoor-and-outdoor", "indoor outdoor folding stool",
    "The listing says it is ideal for indoor and outdoor activities. Weatherproofing is not published.",
    ["outdoor folding stool", "indoor portable stool", "Volas stool", "listed use", "buying guide", "default variant", "telescopic seat", "honest listing", "camping stool", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for indoor and outdoor activities.</p>
<p>Outdoor is listing copy, not a rain rating. Keep the lattice dry if a card does not say it can sit in wet grass. The photo is a cream plastic-looking column.</p>
<p>See the {L(p, "Volas stool")}.</p>"""))

arts.append(a(p, 8, "Foldable Storage on the Volas Stool",
    "foldable-storage-telescopic-stool", "foldable telescopic stool",
    "The listing says space-saving foldable storage. A folded height is not published.",
    ["foldable stool storage", "space-saving stool", "Volas stool", "listed fold", "buying guide", "default variant", "portable seat", "telescopic", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes space-saving foldable storage.</p>
<p>The first photo is the stool open. Collapse it as any booklet describes and use the strap to carry it. No bag size is published.</p>
<p>Read the {L(p, "Volas stool details")}.</p>"""))

arts.append(a(p, 9, "What the Folding Stool Listing Does Not Specify",
    "what-folding-stool-listing-omits", "folding stool specifications",
    "No height range, weight limit, material name or a weather rating is published.",
    ["folding stool specifications", "missing stool height", "Volas stool", "buying checklist", "honest listing", "default variant", "telescopic", "portable", "handle mismatch", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a kilogram limit, a plastic name or a weather mark.</p>
<p>It does list portable use, telescopic height, sturdy wording, indoor and outdoor use and foldable storage. Shop those facts plus the photo. The URL handle does not describe a stool.</p>
<p>Open the {L(p, "Volas folding stool listing")}.</p>"""))

arts.append(a(p, 10, "How to Use the Volas Folding Stool",
    "how-to-use-folding-stool", "how to use a telescopic folding stool",
    "Extend the listed telescopic column, check it is locked, then sit. Heights are not published.",
    ["how to use folding stool", "open telescopic stool", "Volas stool", "how-to", "default variant", "portable seat", "buying guide", "carry strap", "indoor outdoor", "product guide"],
    f"""<p>The {L(p)} is listed as an adjustable telescopic stool. One default variant is listed.</p>
<p>Pull it to the height you need, confirm the column is seated, then sit. Fold it before you carry it by the strap. Do not exceed any limit printed in the box.</p>
<p>See the {L(p, "Volas folding stool")}.</p>"""))

p = MALT
arts.append(a(p, 1, "What the Maltose Stress-Toy Set Listing Says",
    "what-maltose-stress-toy-listing-says", "maltose stress relief toys set",
    "The listing says an eight-toy sensory set for children, teens and adults, with durable safe materials.",
    ["maltose toy set", "squishy gift set", "Volas stress toys", "Pets", "8 toys", "buying guide", "default variant", "sensory set", "listed gift", "product guide"],
    f"""<p>The {L(p)} listing says a complete sensory and relaxation activity set, eight different toys in one collection, use for children, teens and adults, durable construction with safe materials, and a gift for any occasion. It is in Pets.</p>
<p>Relaxation is listing copy. The first photo is a purple box labelled squishy giftbox with eight food-shaped toys on the lid.</p>
<p>See the {L(p, "Volas toy set page")}.</p>"""))

arts.append(a(p, 2, "What the Maltose Toy Photos Show",
    "what-maltose-toy-photos-show", "squishy gift box photo",
    "The first photo is a purple box with eight food-shaped toys printed on the lid. Pieces are not shown loose.",
    ["squishy box photo", "what the set looks like", "Volas stress toys", "Pets", "8-piece box", "buying visual", "default variant", "honest photo", "food-shaped toys", "product guide"],
    f"""<p>The first {L(p)} photo shows a closed purple box. The lid art includes cheese, a cube, a bun, an apple, a paw and other small shapes.</p>
<p>Those pictures are box art. This article will not invent the exact pieces in the tray. Pets is an odd collection for a human toy set; shop the title and the photo.</p>
<p>Look at the {L(p, "Volas set images")}.</p>"""))

arts.append(a(p, 3, "Eight Toys on the Maltose Set Listing",
    "eight-toys-maltose-set", "8 piece squishy toy set",
    "The listing says eight different toys in one collection. The page does not name the eight pieces.",
    ["8 piece toy set", "eight squishy toys", "Volas stress toys", "Pets", "listed count", "buying guide", "default variant", "sensory set", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes eight different toys in one collection.</p>
<p>Eight is the count on the page. No piece list is published. The lid art shows eight shapes. Open the box when it arrives and count what you have.</p>
<p>Read the {L(p, "Volas set listing")}.</p>"""))

arts.append(a(p, 4, "Sensory Wording on the Maltose Toy Set",
    "maltose-set-sensory-wording", "sensory relaxation toy set",
    "Complete sensory and relaxation activity set is listing copy, not a measured calm result.",
    ["sensory toy set", "relaxation listing", "Volas stress toys", "Pets", "honest listing", "buying guide", "default variant", "squishy set", "not a treatment", "product guide"],
    f"""<p>The {L(p)} listing says a complete sensory and relaxation activity set.</p>
<p>Those words are merchant copy. This article will not claim lower stress. Use the toys as fidget pieces if they suit the person who will hold them.</p>
<p>Open the {L(p, "Volas toy set")}.</p>"""))

arts.append(a(p, 5, "Children, Teens and Adults on the Set",
    "maltose-set-for-children-teens-adults", "squishy set for all ages",
    "The listing says it is enjoyable for children, teens and adults. A published age is not in the description.",
    ["kids squishy set", "teen fidget set", "Volas stress toys", "Pets", "listed ages", "buying guide", "default variant", "adult fidget", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is enjoyable for children, teens and adults.</p>
<p>The description does not give a minimum age. The box art may show a small age mark; shop that print plus supervision for small pieces. These are not listed as food.</p>
<p>See the {L(p, "Volas set details")}.</p>"""))

arts.append(a(p, 6, "Safe Materials Wording on the Toy Set",
    "maltose-set-safe-materials", "safe material squishy set",
    "The listing says durable construction with safe materials. No polymer name is published.",
    ["safe material toys", "durable squishy set", "Volas stress toys", "Pets", "listed materials", "buying guide", "default variant", "honest listing", "8 toys", "product guide"],
    f"""<p>The {L(p)} listing includes durable construction with safe materials.</p>
<p>Safe is listing copy. No silicone or TPR name is published. Keep the pieces away from mouths if they can tear. They are toys, not sweets, even if the lid shows food shapes.</p>
<p>Read the {L(p, "Volas toy listing")}.</p>"""))

arts.append(a(p, 7, "Gift Wording on the Maltose Set",
    "maltose-set-gift-wording", "squishy gift box set",
    "Perfect gift choice for any occasion is listing copy. Occasion names are not published.",
    ["squishy gift box", "gift toy set", "Volas stress toys", "Pets", "listed gift", "buying guide", "default variant", "8-piece set", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is a perfect gift choice for any occasion.</p>
<p>Perfect is listing copy. The first photo is a gift-style box. No wrapping size is published.</p>
<p>Open the {L(p, "Volas set page")}.</p>"""))

arts.append(a(p, 8, "Who the Maltose Toy Set Is For",
    "who-the-maltose-toy-set-is-for", "who a squishy toy set is for",
    "It may suit someone who wants the listed eight-piece fidget set and can accept a missing piece list.",
    ["who needs a squishy set", "Volas stress toys", "Pets", "buying guide", "8 toys", "default variant", "honest listing", "sensory set", "gift box", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed eight-toy set and the box art looks like enough variety.</p>
<p>It is a weaker fit if you need named pieces, a published age in the description or a pet toy. It sits in Pets, but the listing is for people.</p>
<p>See the {L(p, "Volas toy set")}.</p>"""))

arts.append(a(p, 9, "What the Maltose Set Listing Does Not Specify",
    "what-maltose-set-listing-omits", "squishy set specifications",
    "No named piece list, material name or a description age is published.",
    ["squishy set specifications", "missing toy list", "Volas stress toys", "Pets", "buying checklist", "honest listing", "default variant", "8 toys", "sensory", "product guide"],
    f"""<p>The {L(p)} page does not name the eight pieces, a material or an age in the description.</p>
<p>It does list an eight-toy set, children-to-adults wording, safe materials and gift use. Shop those facts plus the box photo.</p>
<p>Read the {L(p, "Volas set details")}.</p>"""))

arts.append(a(p, 10, "Maltose in the Title Versus the Box",
    "maltose-title-versus-squishy-box", "maltose toy set title",
    "The Shopify title says maltose. The first photo is a squishy gift box, not sweets.",
    ["maltose title", "title versus photo", "Volas stress toys", "Pets", "honest listing", "buying guide", "default variant", "squishy box", "not food", "product guide"],
    f"""<p>The {L(p)} title includes maltose. The listing describes sensory toys, not candy.</p>
<p>The first photo is a squishy gift box. Do not eat the pieces. Treat maltose as a title word, not an ingredient list.</p>
<p>Open the {L(p, "Volas toy set listing")}.</p>"""))

p = BOARD
arts.append(a(p, 1, "What the Ankle Balance Board Listing Says",
    "what-ankle-balance-board-listing-says", "ankle balance board listing",
    "The listing talks about ankles, balance, recovery wording, stability and posture. It is not listed as a treatment you should follow from this page.",
    ["ankle balance board", "folding balance board", "Volas board", "Electrics", "listed balance", "buying guide", "default variant", "honest listing", "not a treatment", "product guide"],
    f"""<p>The {L(p)} listing says it builds stronger ankles and lower-leg muscles, enhances balance and coordination, aids recovery and rehabilitation after injury, provides added stability and joint support, and encourages better posture. It is in Electrics.</p>
<p>Those lines are listing copy, not care advice. The first photo is a folding light-wood board with two black pads, not a round wobble disc.</p>
<p>See the {L(p, "Volas board page")}.</p>"""))

arts.append(a(p, 2, "What the Balance Board Photo Shows",
    "what-ankle-balance-board-photos-show", "folding balance board photo",
    "The first photo is a hinged light-wood board with two black rectangular pads.",
    ["balance board photo", "what the board looks like", "Volas board", "Electrics", "folding board", "buying visual", "default variant", "two pads", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows two wood panels joined in the middle, each with a dark pad.</p>
<p>That is not a classic circular wobble board. There is one default variant. Use that photo for shape. A rocker edge is not clear in this still.</p>
<p>Look at the {L(p, "Volas board images")}.</p>"""))

arts.append(a(p, 3, "Balance Wording on This Board",
    "ankle-board-balance-wording", "balance board listing copy",
    "Enhances balance and overall coordination is listing copy, not a measured training result.",
    ["balance listing", "coordination wording", "Volas board", "Electrics", "honest listing", "buying guide", "default variant", "folding board", "not a result", "product guide"],
    f"""<p>The {L(p)} listing says it enhances balance and overall coordination.</p>
<p>Those words are merchant copy. This article will not claim better sport scores. Use the board only as any booklet describes, on a clear floor.</p>
<p>Read the {L(p, "Volas board listing")}.</p>"""))

arts.append(a(p, 4, "This Board Is Not Listed Care Advice",
    "ankle-balance-board-not-a-treatment", "balance board not a treatment",
    "Recovery and rehabilitation after injury is listing copy. Do not use this page as treatment advice.",
    ["not a treatment", "honest board listing", "Volas board", "Electrics", "recovery wording", "buying guide", "default variant", "folding board", "listing copy", "product guide"],
    f"""<p>The {L(p)} listing includes aids recovery and rehabilitation after injury.</p>
<p>That is merchant wording. If you have an injury, speak to a clinician. This article will not tell you to rehab on the board.</p>
<p>Open the {L(p, "Volas board")}.</p>"""))

arts.append(a(p, 5, "Stability and Posture Wording on the Board",
    "ankle-board-stability-and-posture", "stability posture balance board",
    "Added stability, joint support and better posture are listing lines, not published outcomes.",
    ["stability listing", "posture board wording", "Volas board", "Electrics", "honest listing", "buying guide", "default variant", "joint support listing", "folding board", "product guide"],
    f"""<p>The {L(p)} listing says added stability and joint support, and better posture and everyday mobility.</p>
<p>Support and posture are listing copy. The photo is a flat folding board. This article will not claim a posture change.</p>
<p>See the {L(p, "Volas board details")}.</p>"""))

arts.append(a(p, 6, "Electrics Collection on a Wood Board",
    "ankle-board-in-electrics", "balance board Electrics collection",
    "The product sits in Electrics. The first photo is a wood board with no plug visible.",
    ["Electrics board", "collection versus photo", "Volas board", "honest listing", "buying guide", "default variant", "folding board", "wood board", "listed collection", "product guide"],
    f"""<p>The {L(p)} is in Electrics. The first photo is a wood folding board with fabric-looking pads.</p>
<p>No cable or a battery is in that still. Shop the photo and the written board lines, not an invented motor.</p>
<p>Read the {L(p, "Volas board page")}.</p>"""))

arts.append(a(p, 7, "Who the Ankle Balance Board Is For",
    "who-the-ankle-balance-board-is-for", "who a folding balance board is for",
    "It may suit someone who wants the listed board and can accept a folding two-pad photo instead of a round disc.",
    ["who needs a balance board", "Volas board", "Electrics", "buying guide", "folding board", "default variant", "honest listing", "not a treatment", "wood board", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed board and the folding photo looks like the tool you expect.</p>
<p>It is a weaker fit if you need a published size, a round wobble disc or a rehab plan. Recovery lines on the page are not care advice.</p>
<p>Open the {L(p, "Volas board listing")}.</p>"""))

arts.append(a(p, 8, "What the Balance Board Listing Does Not Specify",
    "what-ankle-balance-board-listing-omits", "ankle balance board specifications",
    "No length, tilt angle, weight limit or a wobble height is published.",
    ["balance board specifications", "missing board size", "Volas board", "Electrics", "buying checklist", "honest listing", "default variant", "folding board", "wood pads", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a tilt angle or a kilogram limit.</p>
<p>It does list balance wording, recovery wording and posture wording. Shop those lines plus the folding photo, not an invented spec sheet.</p>
<p>See the {L(p, "Volas board details")}.</p>"""))

arts.append(a(p, 9, "How to Place the Volas Balance Board",
    "how-to-place-ankle-balance-board", "how to use a folding balance board",
    "Open the listed folding board on a clear, dry floor. A booklet is not published on the page.",
    ["how to use balance board", "place folding board", "Volas board", "Electrics", "how-to", "default variant", "buying guide", "clear floor", "honest listing", "product guide"],
    f"""<p>The {L(p)} is listed as a balance board. One default variant is listed.</p>
<p>Open the hinge on a clear floor. Hold a stable surface the first time if you are unsure. The page does not give a stance diagram.</p>
<p>Read the {L(p, "Volas board")}.</p>"""))

arts.append(a(p, 10, "Ankle Title Versus the Folding Photo",
    "ankle-title-versus-folding-board-photo", "ankle board versus photo",
    "The title says ankle balance board. The first photo is a folding two-pad board.",
    ["ankle title", "title versus photo", "Volas board", "Electrics", "honest photo", "buying visual", "default variant", "folding board", "two pads", "product guide"],
    f"""<p>The {L(p)} title names an ankle board. The first photo is a hinged pair of pads.</p>
<p>Shop both. This article will not invent a strap or a circular rocker that is not in that frame. Check later images for how a foot sits on it.</p>
<p>Look at the {L(p, "Volas board images")}.</p>"""))

p = WRAP
arts.append(a(p, 1, "What the TheraWrap Listing Says",
    "what-therawrap-listing-says", "TheraWrap wrist listing",
    "The listing says circulation, stiffness, recovery, red and infrared light therapy and daily comfort. It is not care advice.",
    ["TheraWrap", "wrist wrap listing", "Volas wrap", "light therapy listing", "buying guide", "default variant", "honest listing", "not a treatment", "wrist support", "product guide"],
    f"""<p>The {L(p)} listing says it encourages better wrist circulation, helps ease wrist stiffness and discomfort, supports wrist recovery and everyday wellness, uses red and infrared light therapy technology, and is comfortable for simple daily use.</p>
<p>Those lines are listing copy. The first photo is a plain black fingerless wrap on a hand. No lights are visible in that still.</p>
<p>See the {L(p, "Volas wrap page")}.</p>"""))

arts.append(a(p, 2, "What the TheraWrap Photo Shows",
    "what-therawrap-photos-show", "wrist wrap product photo",
    "The first photo is a black fingerless wrap on an open hand. Lights are not in that frame.",
    ["TheraWrap photo", "what the wrap looks like", "Volas wrap", "black wrist wrap", "buying visual", "default variant", "honest photo", "fingerless wrap", "listed wrap", "product guide"],
    f"""<p>The first {L(p)} photo shows a short black wrap with a thumb hole, worn on a right hand.</p>
<p>That matches a wrist brace shape. Red or infrared lights are not visible. There is one default variant. Check other images for any window or LED.</p>
<p>Look at the {L(p, "Volas wrap images")}.</p>"""))

arts.append(a(p, 3, "Light Therapy Wording on TheraWrap",
    "therawrap-light-therapy-wording", "red infrared wrist wrap listing",
    "Red and infrared light therapy technology is listing copy, not a published medical result.",
    ["light therapy listing", "infrared wrap wording", "Volas wrap", "TheraWrap", "honest listing", "buying guide", "default variant", "not a treatment", "red light listing", "product guide"],
    f"""<p>The {L(p)} listing includes red and infrared light therapy technology.</p>
<p>Therapy is a merchant word. The first photo does not show a glow. This article will not claim a circulation or pain result.</p>
<p>Read the {L(p, "Volas wrap listing")}.</p>"""))

arts.append(a(p, 4, "Circulation and Stiffness Wording",
    "therawrap-circulation-wording", "wrist wrap circulation listing",
    "Better circulation and ease of stiffness are listing lines, not outcomes you should expect from this page.",
    ["circulation listing", "stiffness wording", "Volas wrap", "TheraWrap", "honest listing", "buying guide", "default variant", "not a treatment", "wrist wrap", "product guide"],
    f"""<p>The {L(p)} listing says it encourages better wrist circulation and helps ease stiffness and discomfort.</p>
<p>Encourage and ease are listing copy. Do not use this page as treatment. If your wrist hurts, speak to a clinician.</p>
<p>Open the {L(p, "Volas wrap")}.</p>"""))

arts.append(a(p, 5, "Recovery Wording on TheraWrap",
    "therawrap-recovery-wording", "wrist wrap recovery listing",
    "Supports wrist recovery and everyday wellness is listing copy, not a rehab plan.",
    ["recovery listing", "wellness wrap wording", "Volas wrap", "TheraWrap", "honest listing", "buying guide", "default variant", "not a treatment", "daily use", "product guide"],
    f"""<p>The {L(p)} listing includes supports wrist recovery and everyday wellness.</p>
<p>Recovery is listing copy. Wear time and a size chart are not published. Follow any booklet and stop if the wrap feels too tight.</p>
<p>See the {L(p, "Volas wrap details")}.</p>"""))

arts.append(a(p, 6, "Comfortable Daily Use on the Wrap",
    "therawrap-daily-use", "comfortable wrist wrap daily use",
    "The listing says a comfortable design for simple daily use. No size chart is published.",
    ["daily wrist wrap", "comfortable wrap listing", "Volas wrap", "TheraWrap", "listed comfort", "buying guide", "default variant", "fingerless wrap", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says a comfortable design for simple daily use.</p>
<p>Comfortable is listing copy. The photo wrap looks short. No left-or-right option is listed; the page has a default title only.</p>
<p>Read the {L(p, "Volas wrap page")}.</p>"""))

arts.append(a(p, 7, "Who TheraWrap Is For",
    "who-therawrap-is-for", "who a TheraWrap is for",
    "It may suit someone who wants the listed wrist wrap and can accept a missing size and no lights in the first photo.",
    ["who needs TheraWrap", "Volas wrap", "buying guide", "wrist wrap", "default variant", "honest listing", "not a treatment", "black wrap", "light therapy listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed wrap and the black photo looks wearable.</p>
<p>It is a weaker fit if you need a published size, a visible LED in the first photo or a medical claim. This wrap is not listed as treatment you should follow from a blog.</p>
<p>Open the {L(p, "Volas wrap listing")}.</p>"""))

arts.append(a(p, 8, "What the TheraWrap Listing Does Not Specify",
    "what-therawrap-listing-omits", "TheraWrap specifications",
    "No size chart, wavelength, battery, charge time or a left-right option is published.",
    ["TheraWrap specifications", "missing wrap size", "Volas wrap", "buying checklist", "honest listing", "default variant", "infrared listing", "wrist wrap", "not a treatment", "product guide"],
    f"""<p>The {L(p)} page does not list a size, a nanometre figure, a battery or a charge time.</p>
<p>It does list circulation wording, stiffness wording, recovery wording and red and infrared light wording. Shop those lines plus the photo.</p>
<p>See the {L(p, "Volas wrap details")}.</p>"""))

arts.append(a(p, 9, "How to Wear the Volas Wrap",
    "how-to-wear-therawrap", "how to wear a wrist wrap",
    "Slide the listed wrap over the hand with the thumb in the hole. Wear time is not published.",
    ["how to wear TheraWrap", "put on wrist wrap", "Volas wrap", "how-to", "default variant", "buying guide", "thumb hole", "honest listing", "daily wrap", "product guide"],
    f"""<p>The {L(p)} is listed for simple daily use. One default variant is listed.</p>
<p>Slide it on so the thumb hole lines up. Do not over-tighten. The page does not say how many hours to wear it. Keep it dry unless a booklet says otherwise.</p>
<p>Read the {L(p, "Volas wrap")}.</p>"""))

arts.append(a(p, 10, "Photo Wrap Versus Listed Lights",
    "therawrap-photo-versus-listed-lights", "TheraWrap photo versus lights",
    "The listing names red and infrared light. The first photo is a black wrap with no glow.",
    ["photo versus listing", "TheraWrap lights", "Volas wrap", "honest photo", "buying visual", "default variant", "black wrap", "infrared listing", "wrist wrap", "product guide"],
    f"""<p>The {L(p)} listing names red and infrared light therapy technology.</p>
<p>The first photo does not show a window, a cable or a glow. Check later images before you buy for a lit wrap. This article will not invent hidden LEDs.</p>
<p>Look at the {L(p, "Volas wrap images")}.</p>"""))

p = STAR
arts.append(a(p, 1, "What the USB Star Projection Lamp Listing Says",
    "what-usb-star-lamp-listing-says", "USB star projection lamp",
    "The listing says a starry atmosphere, multiple themes, a gentle glow, USB power with smart controls and use for bedrooms, parties and gifts.",
    ["USB star lamp", "star projection lamp", "Volas star lamp", "USB projector", "listed themes", "buying guide", "default variant", "bedroom lamp", "smart controls", "product guide"],
    f"""<p>The {L(p)} listing says create a magical starry atmosphere anywhere, choose from multiple dreamy projection themes, a gentle ambient glow, convenient USB power with easy smart controls, and use for bedrooms, parties and special gifts.</p>
<p>Magical is listing copy. The first photo is a white hook lamp with a perforated top. Stars are not in that still.</p>
<p>See the {L(p, "Volas star lamp page")}.</p>"""))

arts.append(a(p, 2, "What the USB Star Lamp Photo Shows",
    "what-usb-star-lamp-photos-show", "USB star lamp product photo",
    "The first photo is a white hook-shaped lamp with a power button and a perforated top.",
    ["star lamp photo", "what the lamp looks like", "Volas star lamp", "hook lamp", "buying visual", "default variant", "USB lamp", "honest photo", "perforated top", "product guide"],
    f"""<p>The first {L(p)} photo shows a small white body, a hook stem, a round button and holes in the top cap.</p>
<p>That looks like a hang-or-stand projector. A ceiling sky is not in this frame. There is one default variant.</p>
<p>Look at the {L(p, "Volas lamp images")}.</p>"""))

arts.append(a(p, 3, "Projection Themes on the USB Star Lamp",
    "usb-star-lamp-projection-themes", "star lamp projection themes",
    "The listing says multiple dreamy projection themes. Theme names are not published.",
    ["star lamp themes", "dreamy projection listing", "Volas star lamp", "listed themes", "buying guide", "default variant", "USB projector", "honest listing", "bedroom lamp", "product guide"],
    f"""<p>The {L(p)} listing includes multiple dreamy projection themes.</p>
<p>Dreamy is listing copy. The page does not name the themes. Check later images for sample skies.</p>
<p>Read the {L(p, "Volas lamp listing")}.</p>"""))

arts.append(a(p, 4, "USB Power on the Star Projection Lamp",
    "usb-power-star-projection-lamp", "USB powered star lamp",
    "The listing says convenient USB power with easy smart controls. Cable type is not published.",
    ["USB star projector", "USB powered lamp", "Volas star lamp", "listed power", "buying guide", "default variant", "smart controls", "hook lamp", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says convenient USB power with easy smart controls.</p>
<p>The page does not name USB-A, USB-C or a remote. The first photo shows a button on the body. Use the cable described in the box.</p>
<p>Open the {L(p, "Volas star lamp")}.</p>"""))

arts.append(a(p, 5, "Gentle Glow Wording on the Star Lamp",
    "usb-star-lamp-gentle-glow", "gentle glow star lamp",
    "Gentle ambient glow for comfortable nights is listing copy, not a lumen figure.",
    ["gentle glow lamp", "ambient star lamp", "Volas star lamp", "listed glow", "buying guide", "default variant", "USB lamp", "honest listing", "bedroom", "product guide"],
    f"""<p>The {L(p)} listing includes a gentle ambient glow for comfortable nights.</p>
<p>Gentle and comfortable are listing words. No lumen figure is published. Darken the room to see the projection.</p>
<p>See the {L(p, "Volas lamp details")}.</p>"""))

arts.append(a(p, 6, "Bedrooms, Parties and Gifts on the Listing",
    "usb-star-lamp-for-bedrooms-and-parties", "star lamp for bedrooms",
    "The listing says it is perfect for bedrooms, parties and special gifts. Room size is not published.",
    ["bedroom star lamp", "party projector", "Volas star lamp", "listed rooms", "buying guide", "default variant", "gift lamp", "USB projector", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is perfect for bedrooms, parties and special gifts.</p>
<p>Perfect is listing copy. The first photo is a compact hook lamp. Judge whether it fits a shelf from that image.</p>
<p>Read the {L(p, "Volas lamp page")}.</p>"""))

arts.append(a(p, 7, "Who the USB Star Lamp Is For",
    "who-the-usb-star-lamp-is-for", "who a USB star lamp is for",
    "It may suit someone who wants the listed USB projector and can accept a missing theme list.",
    ["who needs a star lamp", "Volas star lamp", "buying guide", "USB lamp", "default variant", "honest listing", "hook projector", "bedroom lamp", "themes listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed USB star lamp and the hook photo looks usable.</p>
<p>It is a weaker fit if you need named themes, a lumen figure or a published throw distance.</p>
<p>Open the {L(p, "Volas star lamp listing")}.</p>"""))

arts.append(a(p, 8, "What the USB Star Lamp Listing Does Not Specify",
    "what-usb-star-lamp-listing-omits", "USB star lamp specifications",
    "No theme names, lumen figure, cable type or a projection distance is published.",
    ["star lamp specifications", "missing projector details", "Volas star lamp", "buying checklist", "honest listing", "default variant", "USB power", "themes", "hook lamp", "product guide"],
    f"""<p>The {L(p)} page does not list theme names, lumens, a cable name or a throw distance.</p>
<p>It does list USB power, smart controls, multiple themes and bedroom use. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas lamp details")}.</p>"""))

arts.append(a(p, 9, "How to Start the USB Star Lamp",
    "how-to-start-usb-star-lamp", "how to use a USB star lamp",
    "Connect the listed USB power, hang or stand the hook lamp and use the on-body control. Distance is not published.",
    ["how to use star lamp", "start USB projector", "Volas star lamp", "how-to", "default variant", "buying guide", "hook lamp", "USB power", "bedroom", "product guide"],
    f"""<p>The {L(p)} is listed as USB powered with smart controls. One default variant is listed.</p>
<p>Plug it in, point the perforated top at a ceiling or wall and use the button. The page does not give a hang height.</p>
<p>Read the {L(p, "Volas star lamp")}.</p>"""))

arts.append(a(p, 10, "Projection Versus the Still Photo",
    "usb-star-lamp-projection-versus-photo", "star lamp projection photo",
    "The listing describes a starry atmosphere. The first photo is a white lamp with no sky shown.",
    ["projection versus photo", "star lamp still", "Volas star lamp", "honest photo", "buying visual", "default variant", "USB lamp", "hook lamp", "perforated top", "product guide"],
    f"""<p>The {L(p)} listing describes a magical starry atmosphere.</p>
<p>Magical is listing copy. The first photo does not show stars on a ceiling. Check later images for a sample sky before you buy for that look.</p>
<p>Look at the {L(p, "Volas lamp images")}.</p>"""))

p = JEWEL
arts.append(a(p, 1, "What the Jewellery Box Listing Says",
    "what-jewelry-box-listing-says", "portable dual layer jewelry box",
    "The listing says organised dual-layer storage, a compact travel design, dust and tarnish wording and a chic everyday look.",
    ["jewellery storage box", "dual layer jewellery case", "Volas jewellery box", "acessories", "travel jewellery", "buying guide", "default variant", "portable case", "listed layers", "product guide"],
    f"""<p>The {L(p)} listing says sophisticated and neatly organised jewellery storage, a compact design for travel, a double-layer interior for protection, help keeping jewellery free from dust and tarnishing, and a chic look for everyday use. It is in the acessories collection as spelled on the shop.</p>
<p>The first photo is an open black case with a cream lining, earring holes and ring slots. Jewellery in the photo is styling.</p>
<p>See the {L(p, "Volas jewellery box page")}.</p>"""))

arts.append(a(p, 2, "What the Jewellery Box Photo Shows",
    "what-jewelry-box-photos-show", "jewellery case product photo",
    "The first photo is an open black case with earring holes, ring slots and necklace channels. Pieces in the tray are styling.",
    ["jewellery box photo", "what the case looks like", "Volas jewellery box", "acessories", "open case", "buying visual", "default variant", "cream lining", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a zip-around black lid, a cream insert, a row of earring holes and ring rolls.</p>
<p>Earrings and beads in the tray are display pieces, not a published jewellery set. There is one default variant.</p>
<p>Look at the {L(p, "Volas box images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas Jewellery Box Is For",
    "who-the-jewelry-box-is-for", "who a portable jewellery box is for",
    "It may suit someone who wants the listed dual-layer travel case and can accept a missing centimetre size.",
    ["who needs a jewellery box", "Volas jewellery box", "acessories", "buying guide", "travel case", "default variant", "honest listing", "dual layer", "portable box", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed travel case and the open photo looks like enough slots.</p>
<p>It is a weaker fit if you need a published size, a lock type or a second colour. Tarnish-free is listing copy, not a sealed vault.</p>
<p>Open the {L(p, "Volas jewellery box")} in acessories.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-folding-stool-listing-says",
    "what-folding-stool-photos-show",
    "who-the-folding-stool-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("cellunad", "neakasa", "needoh", "poseeword", "debeidei")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, word

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next8-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-008-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [
        {"handle": "nox™-instant-sinus-amp-pressure-relief", "reason": "Title is sinus relief; first photo is earplugs in a case. Unidentifiable plus treatment title."},
        {"handle": "vitamin", "reason": "Title is generic vitamin; first image is third-party supplement packaging. Do not name that brand."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
