import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-005"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next5")
OUT.mkdir(parents=True, exist_ok=True)

JUC = {
    "id": "gid://shopify/Product/16492628574557",
    "title": "Volas Mini USB Rechargeable Portable Juicer Cup",
    "handle": "sollora-mini-usb-rechargeable-portable-juicer-cup",
    "url": "https://www.volas.net/products/sollora-mini-usb-rechargeable-portable-juicer-cup",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0057_Vostara_Mini_USB_Rechargeable_Portable_Juicer_Cup.jpg?v=1788444160",
    "alt": "Portable bottle blender with a cream base, loop lid and orange drink",
}
FISH = {
    "id": "gid://shopify/Product/16492628672861",
    "title": "Volas Creative Fish Shaped Scale Scraper",
    "handle": "sollora-creative-fish-shaped-scale-scraper",
    "url": "https://www.volas.net/products/sollora-creative-fish-shaped-scale-scraper",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0066_Vostara_Creative_Fish_Shaped_Scale_Scraper.jpg?v=1788444109",
    "alt": "Green fish-shaped scraper with a metal blade in a slot on the body",
}
GAME = {
    "id": "gid://shopify/Product/16492628738397",
    "title": "Volas Wooden Magnetic Fishing Game for Kids",
    "handle": "sollora-wooden-magnetic-fishing-game-for-kids",
    "url": "https://www.volas.net/products/sollora-wooden-magnetic-fishing-game-for-kids",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0002_bf01b366-bd6e-45be-bafe-ed927868211f.jpg?v=1788444053",
    "alt": "Round blue tub with a white handle labelled fishing game",
}
LUM = {
    "id": "gid://shopify/Product/16492628803933",
    "title": "Volas Inflatable Lumbar Reliever, Adjustable Air Bag Waist Support Plate to Relieve Lumbar Disc and Waist Stretching Artifact Wholesale",
    "handle": "sollora-inflatable-lumbar-reliever-adjustable-air-bag-waist-support-plate-to-relieve-lumbar-disc-and-waist-stretching-artifact-wholesale",
    "url": "https://www.volas.net/products/sollora-inflatable-lumbar-reliever-adjustable-air-bag-waist-support-plate-to-relieve-lumbar-disc-and-waist-stretching-artifact-wholesale",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/115009e8-ca3b-400c-bdb9-08117c0cc9ba_e94b85d3-9842-47c6-bc49-87923c276690.jpg?v=1788354458",
    "alt": "White arched back plate with a raised centre and small nubs on the surface",
}
DRAW = {
    "id": "gid://shopify/Product/16492628836701",
    "title": "Volas Luminous Drawing Board for Kids",
    "handle": "sollora-luminous-drawing-board-for-kids",
    "url": "https://www.volas.net/products/sollora-luminous-drawing-board-for-kids",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0004_6af8fdfa-32b6-4a61-9b87-8bef2fb51a41_20a93c36-3385-4607-99e9-c5fdaada2338.jpg?v=1788454100",
    "alt": "Dark square drawing board with a mermaid scene and a fan of marker pens",
}
OIL = {
    "id": "gid://shopify/Product/16492628935005",
    "title": "Volas Glass Oil Dispenser Bottle",
    "handle": "sollora-glass-oil-dispenser-bottle",
    "url": "https://www.volas.net/products/sollora-glass-oil-dispenser-bottle",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0020_Gemini_Generated_Image_zbo9clzbo9clzbo9.jpg?v=1788443737",
    "alt": "Clear glass bottle with a cream spray cap and a small handle",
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
p = JUC
arts.append(a(p, 4, "What 18,000 RPM Means on the Volas Juicer Cup",
    "what-18000-rpm-juicer-cup-means", "18000 RPM portable juicer",
    "The listing says high-speed 6-blade blending at 18,000 RPM. It does not publish a wattage or a blend time.",
    ["18000 RPM blender", "6-blade juicer cup", "Volas juicer", "portable blender", "listed speed", "USB cup", "400ml blender", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} listing includes high-speed 6-blade blending at 18,000 RPM.</p>
<p>That figure is what the page publishes. No motor wattage or a seconds-per-blend is listed. The first photo is a bottle cup, not a countertop jug.</p>
<p>See the {L(p, "Volas juicer cup details")}.</p>"""))

arts.append(a(p, 5, "How USB Rechargeable Use Is Listed on the Juicer Cup",
    "how-usb-juicer-cup-is-listed", "USB rechargeable juicer cup",
    "The listing says USB rechargeable for cord-free convenience. Charge time and cable type are not published.",
    ["USB juicer cup", "rechargeable blender cup", "Volas juicer", "cord-free blender", "buying guide", "default variant", "portable cup", "listed USB", "400ml", "product guide"],
    f"""<p>The {L(p)} listing says USB rechargeable for cord-free convenience.</p>
<p>The page does not name USB-A, USB-C or minutes to a full charge. Use any cable described in the box. Cord-free is listing copy for after it is charged.</p>
<p>Open the {L(p, "Volas juicer cup page")}.</p>"""))

arts.append(a(p, 6, "What 400ml Means on the Volas Portable Juicer Cup",
    "what-400ml-juicer-cup-means", "400ml portable blender cup",
    "The listing says a 400ml compact personal blender cup. That is the published volume.",
    ["400ml juicer cup", "compact blender cup", "Volas juicer", "personal blender", "listed volume", "USB cup", "buying guide", "default variant", "portable juicer", "product guide"],
    f"""<p>The {L(p)} listing includes a 400ml compact personal blender cup.</p>
<p>400ml is the volume on the page. It does not give a fill line or a max-ice rule. The first photo is a tall bottle; judge the size from that image plus the 400ml line.</p>
<p>Read the {L(p, "Volas juicer listing")}.</p>"""))

arts.append(a(p, 7, "What Food-Safe Materials Means on the Juicer Cup",
    "what-food-safe-juicer-cup-means", "food-safe portable juicer",
    "The listing says food-safe materials for everyday blending. It does not name the plastic or glass.",
    ["food-safe juicer cup", "everyday blending", "Volas juicer", "listed materials", "buying guide", "default variant", "USB blender", "400ml cup", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes food-safe materials for everyday blending.</p>
<p>No polymer name, BPA line or dishwasher mark is published. The photo shows a clear bottle and a cream base. Shop the written food-safe line, not an invented material.</p>
<p>See the {L(p, "Volas juicer cup")}.</p>"""))

arts.append(a(p, 8, "Smoothies, Shakes and Juices on the Volas Juicer Listing",
    "juicer-cup-for-smoothies-shakes-juices", "portable cup for smoothies",
    "The listing says it is ideal for smoothies, shakes and fresh juices. It does not publish recipes.",
    ["smoothie cup blender", "portable juice cup", "Volas juicer", "shakes and juices", "listed uses", "buying guide", "default variant", "400ml", "USB blender", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for smoothies, shakes and fresh juices.</p>
<p>The orange drink in the first photo is styling. The page does not name fruit, ice or a recipe. Stay inside the 400ml cup and any in-box fill advice.</p>
<p>Open the {L(p, "Volas juicer details")}.</p>"""))

arts.append(a(p, 9, "What the Volas Juicer Cup Listing Does Not Specify",
    "what-juicer-cup-listing-omits", "portable juicer specifications",
    "No charge minutes, wattage, dishwasher mark or spare-cup option is published.",
    ["juicer cup specifications", "missing blender details", "Volas juicer", "buying checklist", "honest listing", "default variant", "USB cup", "400ml", "18000 RPM", "product guide"],
    f"""<p>The {L(p)} page does not list charge time, watts, a dishwasher icon or a second cup.</p>
<p>It does list 6-blade 18,000 RPM blending, USB rechargeable use, 400ml, food-safe materials and smoothies, shakes and juices. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas juicer cup page")}.</p>"""))

arts.append(a(p, 10, "Carrying the Volas Portable Juicer Cup",
    "carrying-portable-juicer-cup", "carry a portable juicer cup",
    "The listing calls it compact and USB rechargeable. The first photo includes a loop lid.",
    ["carry a juicer cup", "portable blender travel", "Volas juicer", "loop lid bottle", "how-to", "USB cup", "400ml", "default variant", "compact blender", "product guide"],
    f"""<p>The {L(p)} is listed as a compact personal cup. The first photo shows a loop on the lid.</p>
<p>The page does not say the loop is a carabiner or that the cup is leak-proof in a bag. Charge it before you go; hours are not published. Keep the base dry unless a booklet says otherwise.</p>
<p>See the {L(p, "Volas juicer cup")}.</p>"""))

p = FISH
arts.append(a(p, 1, "How to Use the Volas Fish-Shaped Scale Scraper",
    "how-to-use-fish-scale-scraper", "how to use a fish scale scraper",
    "The listing describes a stainless-steel blade, a scale container, a splash cover and a non-slip handle. One default variant is listed.",
    ["fish scale scraper", "how to scale a fish", "Volas scraper", "stainless steel blade", "New Arrivals", "Best sellers", "fish-shaped tool", "buying guide", "default variant", "kitchen tool"],
    f"""<p>The {L(p)} is listed for clean scale removal, with an integrated container, a protective cover, a stainless-steel blade and an ergonomic non-slip handle. It is in New Arrivals and Best sellers.</p>
<p>The first photo is a green fish-shaped body with a metal blade in a slot. Hold the handle, work the blade along scales, and empty any container if one is fitted. The still photo does not show a closed container of scales.</p>
<p>See the {L(p, "Volas scale scraper")}.</p>"""))

arts.append(a(p, 2, "What the Stainless-Steel Blade Means on This Scraper",
    "what-stainless-blade-scraper-means", "stainless steel fish scraper",
    "The listing says a durable stainless steel scraping blade. It does not name a grade or a sharpness rating.",
    ["stainless steel scraper", "fish scaler blade", "Volas scraper", "listed blade", "Best sellers", "New Arrivals", "buying guide", "default variant", "kitchen tool", "product guide"],
    f"""<p>The {L(p)} listing includes a durable stainless steel scraping blade.</p>
<p>No steel grade or replacement blade is published. The first photo shows a short metal edge in the green body. Treat it as a sharp kitchen tool and keep fingers clear.</p>
<p>Read the {L(p, "Volas scraper details")}.</p>"""))

arts.append(a(p, 3, "The Listed Scale Container on the Volas Scraper",
    "listed-scale-container-scraper", "fish scraper scale container",
    "The listing says an integrated container for collected scales. The first photo does not show that container open.",
    ["scale container", "fish scraper catcher", "Volas scraper", "listed container", "Best sellers", "honest photo", "buying guide", "default variant", "kitchen tool", "product guide"],
    f"""<p>The {L(p)} listing says integrated container for collected scales.</p>
<p>The first photo is the outside of a green fish-shaped tool. Check the other images for how scales are held. This article will not invent a lid latch.</p>
<p>Open the {L(p, "Volas scraper images")}.</p>"""))

arts.append(a(p, 4, "What the Protective Cover Means on the Scraper Listing",
    "what-scraper-protective-cover-means", "fish scraper protective cover",
    "The listing says a protective cover to minimise water splashes. It does not name a material for that cover.",
    ["scraper cover", "splash cover scaler", "Volas scraper", "listed cover", "Best sellers", "buying guide", "default variant", "kitchen tool", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a protective cover to minimize water splashes.</p>
<p>Minimise splashes is listing copy, not a dry-kitchen promise. The first photo does not show a separate cover fitted. Look at the remaining photos before you assume how it clips on.</p>
<p>See the {L(p, "Volas scale scraper page")}.</p>"""))

arts.append(a(p, 5, "The Non-Slip Handle on the Volas Fish Scraper",
    "fish-scraper-non-slip-handle", "ergonomic fish scraper handle",
    "The listing says an ergonomic non-slip handle. No grip material name is published.",
    ["non-slip scraper", "ergonomic handle", "Volas scraper", "listed handle", "Best sellers", "New Arrivals", "buying guide", "default variant", "kitchen tool", "product guide"],
    f"""<p>The {L(p)} listing includes an ergonomic non-slip handle for comfortable use.</p>
<p>The first photo shows a green tail-shaped handle. Comfortable and non-slip are listing words, not a rubber-grade name. Dry your hands before you scale.</p>
<p>Read the {L(p, "Volas scraper listing")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Fish-Shaped Scraper Is For",
    "who-the-fish-scraper-is-for", "who a fish scale scraper is for",
    "It may suit someone who prepares whole fish and can accept a short listing plus the green fish-shaped photo.",
    ["who needs a fish scraper", "Volas scraper", "Best sellers", "New Arrivals", "buying guide", "default variant", "stainless scaler", "kitchen tool", "honest listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a small scaler and the green fish-shaped photo looks like the tool you expect.</p>
<p>It is a weaker fit if you need a published length, a spare blade or a dishwasher mark. Those are not on the page.</p>
<p>Open the {L(p, "Volas scale scraper")}.</p>"""))

arts.append(a(p, 7, "What the Volas Scraper Photo Shows",
    "what-fish-scraper-photo-shows", "fish scraper product photo",
    "The first photo is a pale green fish-shaped body with a metal blade in a centre slot and a thin wire.",
    ["scraper photo", "what the scaler looks like", "Volas scraper", "green fish tool", "buying visual", "Best sellers", "default variant", "stainless slot", "kitchen tool", "product guide"],
    f"""<p>The first {L(p)} photo shows a pale green fish-shaped tool, a metal blade in a slot, and a thin wire at one end.</p>
<p>That is the shape to compare with the container and cover bullets. There is no colour option. Do not invent a second size from this one photo.</p>
<p>Look at the {L(p, "Volas scraper image")}.</p>"""))

arts.append(a(p, 8, "What the Volas Scraper Listing Does Not Specify",
    "what-fish-scraper-listing-omits", "fish scraper specifications",
    "No length, blade grade, dishwasher mark or spare parts are published.",
    ["scraper specifications", "missing scaler details", "Volas scraper", "buying checklist", "Best sellers", "honest listing", "default variant", "stainless blade", "kitchen tool", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a steel grade, a wash cycle or spare blades.</p>
<p>It does list clean scale removal, a container, a splash cover, a stainless blade and a non-slip handle. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas scraper details")}.</p>"""))

arts.append(a(p, 9, "Using the Volas Scraper at the Sink",
    "using-fish-scraper-at-the-sink", "scale fish at the sink",
    "Work over a sink or board. The listing mentions a splash cover but does not say the kitchen stays dry.",
    ["scale fish at sink", "use a fish scraper", "Volas scraper", "how-to", "Best sellers", "splash cover listing", "kitchen tool", "default variant", "stainless blade", "product guide"],
    f"""<p>Use the {L(p)} over a sink or a board you can rinse. Hold the fish firmly and pull the blade along the scales.</p>
<p>The splash-cover line does not mean zero water. Rinse the tool after use. The page does not print a wash temperature.</p>
<p>See the {L(p, "Volas scale scraper page")}.</p>"""))

arts.append(a(p, 10, "Effortless and Clean Is Listing Copy on This Scraper",
    "effortless-clean-scraper-listing", "clean fish scale removal",
    "Effortless and clean scale removal is on the page. It is not a guarantee of a mess-free job.",
    ["clean scale removal", "effortless scaler listing", "Volas scraper", "honest listing", "Best sellers", "buying guide", "default variant", "kitchen tool", "stainless blade", "product guide"],
    f"""<p>The {L(p)} listing opens with effortless and clean fish scale removal.</p>
<p>Those words are merchant copy. Scaling still makes debris. Use the listed container idea if the tool you receive has one, and clean the blade after.</p>
<p>Open the {L(p, "Volas scraper listing")}.</p>"""))

p = GAME
arts.append(a(p, 1, "What the Volas Magnetic Fishing Game Listing Says",
    "what-magnetic-fishing-game-listing-says", "wooden magnetic fishing game",
    "The listing says magnetic fishing, Montessori-inspired play, natural wood and an ocean-themed set. The first photo is a closed tub.",
    ["magnetic fishing game", "wooden fishing toy", "Volas fishing game", "Montessori listing", "ocean playset", "buying guide", "default variant", "honest listing", "kids game", "product guide"],
    f"""<p>The {L(p)} listing includes interactive magnetic fishing, learning through play, Montessori-inspired fine-motor practice, natural wooden construction and a colourful ocean-themed set.</p>
<p>The first photo is a round blue tub labelled fishing game, not loose wooden pieces. Shop both the bullets and the closed tub. No age in years is published.</p>
<p>See the {L(p, "Volas fishing game page")}.</p>"""))

arts.append(a(p, 2, "What the Fishing Game Photos Show",
    "what-fishing-game-photos-show", "fishing game tub photo",
    "The first photo is a round blue tub with a white handle and fishing-game wording on the lid and side.",
    ["fishing game photo", "what is in the tub", "Volas fishing game", "buying visual", "closed tub", "honest photo", "default variant", "ocean toy", "kids game", "product guide"],
    f"""<p>The first {L(p)} photo shows a round blue tub, a white handle, sea drawings and the words fishing game on the lid.</p>
<p>You cannot see rods or wooden fish in that frame. The listing still says a wooden magnetic set. Open the other images before you decide what is in the tub.</p>
<p>Look at the {L(p, "Volas fishing game images")}.</p>"""))

arts.append(a(p, 3, "What Magnetic Fishing Means on This Listing",
    "what-magnetic-fishing-game-means", "magnetic fishing toy",
    "The listing says interactive magnetic fishing fun. It does not count the rods or the fish.",
    ["magnetic fishing toy", "magnetic playset", "Volas fishing game", "listed magnets", "buying guide", "default variant", "kids game", "ocean theme", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says interactive magnetic fishing fun for children.</p>
<p>No magnet strength or piece count is published. Magnetic play still needs an adult nearby if small pieces are in the box. The page does not print a choking-size note.</p>
<p>Read the {L(p, "Volas fishing game details")}.</p>"""))

arts.append(a(p, 4, "Montessori-Inspired Wording on the Fishing Game",
    "montessori-inspired-fishing-game", "Montessori fishing game listing",
    "Montessori-inspired fine-motor practice is listing language. It is not a school curriculum.",
    ["Montessori fishing game", "fine motor listing", "Volas fishing game", "learning through play", "honest listing", "buying guide", "default variant", "kids game", "wooden listing", "product guide"],
    f"""<p>The {L(p)} listing includes Montessori-inspired fine motor skill practice and learning through play.</p>
<p>Those are product-page lines, not a certified programme. Fine-motor practice is not a measured outcome. Use the game as a listed playset.</p>
<p>Open the {L(p, "Volas fishing game listing")}.</p>"""))

arts.append(a(p, 5, "What Natural Wooden Construction Means Here",
    "what-wooden-fishing-game-means", "wooden fishing game",
    "The listing says safe and sturdy natural wooden construction. The first photo is a plastic-looking tub.",
    ["wooden fishing game", "natural wood listing", "Volas fishing game", "honest listing", "photo vs title", "buying guide", "default variant", "kids game", "sturdy listing", "product guide"],
    f"""<p>The {L(p)} listing says safe and sturdy natural wooden construction.</p>
<p>The first photo is a printed tub. Wooden pieces may be inside; this article will not invent the contents. Safe and sturdy is listing copy, not a published standard or age mark.</p>
<p>See the {L(p, "Volas fishing game")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Fishing Game Is For",
    "who-the-fishing-game-is-for", "who a magnetic fishing game is for",
    "It may suit a carer who wants a listed magnetic ocean playset and will check the photos for wood versus the tub.",
    ["who needs a fishing game", "Volas fishing game", "buying guide", "kids playset", "magnetic toy", "default variant", "honest listing", "ocean game", "Montessori wording", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed magnetic fishing play and have checked every image.</p>
<p>It is a weaker fit if you need a published age, a piece count or a guarantee the first photo shows loose wooden fish. Those are not on the page.</p>
<p>Open the {L(p, "Volas fishing game page")}.</p>"""))

arts.append(a(p, 7, "Ocean-Themed Play on the Volas Fishing Game Listing",
    "ocean-themed-fishing-game", "ocean fishing playset",
    "The listing says a colourful ocean-themed educational playset. The tub photo shows sea drawings.",
    ["ocean fishing game", "colourful playset", "Volas fishing game", "listed theme", "buying guide", "default variant", "kids game", "educational listing", "product guide", "tub photo"],
    f"""<p>The {L(p)} listing includes a colorful ocean-themed educational playset.</p>
<p>Educational is listing copy. The first photo shows sea animals printed on a blue tub. Colourful does not add a colour picker; there is one default variant.</p>
<p>Read the {L(p, "Volas fishing game details")}.</p>"""))

arts.append(a(p, 8, "What the Fishing Game Listing Does Not Specify",
    "what-fishing-game-listing-omits", "fishing game piece count",
    "No age, piece count, rod length or magnet strength is published.",
    ["fishing game specifications", "missing piece count", "Volas fishing game", "buying checklist", "honest listing", "default variant", "kids game", "magnetic toy", "wooden listing", "product guide"],
    f"""<p>The {L(p)} page does not list an age, how many fish, how many rods or a magnet grade.</p>
<p>It does list magnetic play, Montessori-inspired wording, wooden construction and an ocean theme. Shop those facts plus the photos.</p>
<p>See the {L(p, "Volas fishing game listing")}.</p>"""))

arts.append(a(p, 9, "How to Start Play With the Volas Fishing Game",
    "how-to-start-magnetic-fishing-game", "how to play a fishing game",
    "Open the tub, use the listed magnetic pieces, and stay with the child. No rule sheet is published.",
    ["how to play fishing game", "start magnetic fishing", "Volas fishing game", "how-to", "kids game", "default variant", "supervise play", "ocean toy", "buying guide", "product guide"],
    f"""<p>If you buy the {L(p)}, open the tub, set out whatever pieces are inside, and use the magnetic fishing idea from the listing.</p>
<p>The page does not print rules or a timer. An adult should stay nearby. Put small pieces away after play.</p>
<p>Open the {L(p, "Volas fishing game")}.</p>"""))

arts.append(a(p, 10, "Learning Through Play Is Listing Copy on This Game",
    "fishing-game-learning-through-play", "educational fishing game listing",
    "Learning through play is on the page. It is not a measured learning result.",
    ["learning through play", "educational playset listing", "Volas fishing game", "honest listing", "buying guide", "kids game", "default variant", "Montessori wording", "ocean toy", "product guide"],
    f"""<p>The {L(p)} listing says it makes learning engaging through play.</p>
<p>That is merchant language, not a test score. Use it as a listed playset. Fine-motor and Montessori lines sit on the same page and are treated the same way here.</p>
<p>Read the {L(p, "Volas fishing game page")}.</p>"""))

p = LUM
arts.append(a(p, 1, "What the Volas Inflatable Lumbar Support Listing Says",
    "what-inflatable-lumbar-listing-says", "inflatable lumbar support",
    "The listing describes customisable air-filled support, seated or reclined use, and acupressure points. Disc-relief wording is not a treatment.",
    ["inflatable lumbar support", "air bag waist plate", "Volas lumbar", "Best sellers", "Gray or Blue", "seated support", "buying guide", "honest listing", "adjustable air bag", "product guide"],
    f"""<p>The {L(p)} listing says customizable air-filled lumbar support, help with back discomfort and tiredness, spinal-alignment wording, acupressure massage points, and use in seated and reclined positions. Colours are Gray and Blue.</p>
<p>The Shopify title also includes wholesale and lumbar-disc wording. Those lines are not a medical treatment. The first usable photo is a white arched plate with a raised centre.</p>
<p>See the {L(p, "Volas lumbar support page")} in Best sellers.</p>"""))

arts.append(a(p, 2, "Gray or Blue: Choosing a Volas Lumbar Plate Colour",
    "how-to-choose-lumbar-plate-colour", "lumbar support colour Gray Blue",
    "Colour is Gray or Blue. The air-bag and alignment lines are written for the product, not per colour.",
    ["Gray lumbar support", "Blue lumbar plate", "Volas lumbar", "Best sellers", "choose colour", "air bag support", "buying guide", "Color option", "seated support", "product guide"],
    f"""<p>The {L(p)} comes in Gray and Blue. The option name on the page is Color.</p>
<p>Pick the colour you will actually use. The listing does not give different air bags by colour. Alignment and acupressure wording stay the same.</p>
<p>Choose a colour on the {L(p, "Volas lumbar colour options")}.</p>"""))

arts.append(a(p, 3, "What Customisable Air-Filled Support Means",
    "what-air-filled-lumbar-support-means", "adjustable air bag lumbar",
    "The listing says customisable air-filled lumbar support. It does not publish a pump type or a pressure range.",
    ["air-filled lumbar", "adjustable air bag", "Volas lumbar", "Best sellers", "customisable support", "buying guide", "Gray Blue", "listed air bag", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes customizable air-filled lumbar support.</p>
<p>The usable photo shows a raised centre under an arch. The page does not name a hand pump or a PSI. Use any in-box inflate steps. Stop if the plate feels unstable.</p>
<p>Read the {L(p, "Volas lumbar details")}.</p>"""))

arts.append(a(p, 4, "Back Discomfort Wording Is Not a Treatment Claim",
    "lumbar-support-not-a-treatment", "lumbar disc relief listing",
    "Ease back discomfort and lumbar-disc title wording are listing copy, not a diagnosis or a cure.",
    ["not a treatment", "back discomfort listing", "Volas lumbar", "Best sellers", "honest listing", "buying caution", "Gray Blue", "air bag plate", "seated support", "product guide"],
    f"""<p>The {L(p)} title mentions relieving a lumbar disc. The bullets mention back discomfort, tiredness and spinal alignment.</p>
<p>Those phrases are not used here as medical results. Do not skip a clinician. The product, if you buy it, is a listed inflatable support plate in Gray or Blue.</p>
<p>Open the {L(p, "Volas lumbar listing")} for the written bullets only.</p>"""))

arts.append(a(p, 5, "Acupressure Points on the Volas Lumbar Plate",
    "lumbar-plate-acupressure-points", "acupressure lumbar support",
    "The listing says integrated acupressure massage points. The photo shows small nubs on the arch.",
    ["acupressure lumbar", "nubbed back plate", "Volas lumbar", "Best sellers", "listed points", "buying guide", "Gray Blue", "honest listing", "air bag plate", "product guide"],
    f"""<p>The {L(p)} listing includes integrated acupressure massage points.</p>
<p>The usable photo shows small nubs on the white arch. Acupressure is listing language, not a proven therapy. No nub count is published.</p>
<p>See the {L(p, "Volas lumbar support")}.</p>"""))

arts.append(a(p, 6, "Seated and Reclined Use on This Lumbar Listing",
    "lumbar-plate-seated-and-reclined", "lumbar support for sitting",
    "The listing says it is perfect for seated and reclined positions. It does not name a chair or a bed.",
    ["seated lumbar support", "reclined back plate", "Volas lumbar", "Best sellers", "how-to", "Gray Blue", "air bag", "buying guide", "listed positions", "product guide"],
    f"""<p>The {L(p)} listing says perfect for seated and reclined positions.</p>
<p>The page does not name an office chair, a sofa or a mattress. Place the plate where it will not slide, then sit or lie as you normally would. Perfect is listing copy.</p>
<p>Read the {L(p, "Volas lumbar page")}.</p>"""))

arts.append(a(p, 7, "Who the Volas Inflatable Lumbar Plate Is For",
    "who-the-inflatable-lumbar-is-for", "who an inflatable lumbar plate is for",
    "It may suit someone who wants a Gray or Blue air-filled plate and will treat disc-relief wording as listing copy.",
    ["who needs lumbar support", "Volas lumbar", "Best sellers", "buying guide", "Gray Blue", "air bag plate", "honest listing", "seated support", "adjustable support", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed air-filled plate and Gray or Blue is enough choice.</p>
<p>It is a weaker fit if you need a published size, a medical-device mark or a treatment plan. The long title includes wholesale; this is still the consumer product page.</p>
<p>Open the {L(p, "Volas lumbar support")} in Best sellers.</p>"""))

arts.append(a(p, 8, "What the Volas Lumbar Photos Show",
    "what-lumbar-plate-photos-show", "inflatable lumbar photo",
    "The first catalog file is blank. The first usable photo is a white arched plate with a raised centre.",
    ["lumbar plate photo", "what the support looks like", "Volas lumbar", "Best sellers", "arched plate", "buying visual", "Gray Blue", "air bag photo", "honest photo", "product guide"],
    f"""<p>The first {L(p)} image file does not show a product. The next photo is a white arched plate with a raised middle and small nubs.</p>
<p>That usable photo is what this guide uses. Colour options are still Gray and Blue on the page. Do not invent a pump from this still image.</p>
<p>Look at the {L(p, "Volas lumbar images")}.</p>"""))

arts.append(a(p, 9, "What the Lumbar Listing Does Not Specify",
    "what-lumbar-listing-omits", "lumbar support size",
    "No length, inflate-to pressure, weight limit or pump type is published.",
    ["lumbar specifications", "missing support size", "Volas lumbar", "Best sellers", "buying checklist", "honest listing", "Gray Blue", "air bag", "seated plate", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a PSI, a user-weight limit or a pump name.</p>
<p>It does list air-filled support, discomfort wording, alignment wording, acupressure points, seated and reclined use, and Gray or Blue. Shop those facts plus the usable photo.</p>
<p>Read the {L(p, "Volas lumbar details")}.</p>"""))

arts.append(a(p, 10, "Using the Volas Lumbar Plate Day to Day",
    "using-inflatable-lumbar-day-to-day", "use an inflatable lumbar plate",
    "Inflate it as the booklet allows, sit or recline as listed, and stop if it slips. No daily schedule is published.",
    ["use lumbar support", "everyday lumbar plate", "Volas lumbar", "Best sellers", "how-to", "Gray Blue", "air bag", "seated use", "default care", "product guide"],
    f"""<p>If you use the {L(p)}, inflate it using any in-box steps, place the arch where you sit or recline, and get up slowly.</p>
<p>The page does not set minutes per day. Release air for storage if a booklet says to. This is still not a disc treatment.</p>
<p>See the {L(p, "Volas lumbar support page")}.</p>"""))

p = DRAW
arts.append(a(p, 1, "How to Use the Volas Luminous Drawing Board",
    "how-to-use-luminous-drawing-board", "how to use a glow drawing board",
    "The listing says a glow-in-the-dark board, a reusable double-sided surface, acrylic construction, pens and a practice book.",
    ["luminous drawing board", "how to use a drawing board", "Volas drawing board", "glow in the dark board", "acrylic board", "erasable surface", "buying guide", "default variant", "kids art", "product guide"],
    f"""<p>The {L(p)} is listed as a luminous glow-in-the-dark drawing board with a reusable double-sided erasable surface, acrylic construction, colourful pens and a practice book.</p>
<p>The first photo shows a dark square board with a mermaid drawing and a fan of pens. Draw, then wipe as the in-box steps say. Glow-in-the-dark is listed; the still photo is under studio light.</p>
<p>See the {L(p, "Volas drawing board page")}.</p>"""))

arts.append(a(p, 2, "What Glow-in-the-Dark Means on This Board Listing",
    "what-glow-drawing-board-means", "glow in the dark drawing board",
    "The listing says a luminous glow-in-the-dark board. It does not publish a charge time or a glow duration.",
    ["glow drawing board", "luminous board", "Volas drawing board", "listed glow", "buying guide", "default variant", "acrylic board", "kids art", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing opens with a luminous glow-in-the-dark drawing board.</p>
<p>No minutes under a lamp or a glow time are published. Do not invent a UV torch. Use room light or any booklet steps. The first photo does not show the glow.</p>
<p>Read the {L(p, "Volas drawing board details")}.</p>"""))

arts.append(a(p, 3, "Double-Sided and Erasable on the Volas Board",
    "double-sided-erasable-drawing-board", "erasable drawing board",
    "The listing says a reusable double-sided erasable surface. It does not name the eraser.",
    ["erasable drawing board", "double sided board", "Volas drawing board", "reusable board", "buying guide", "default variant", "acrylic", "kids art", "listed surface", "product guide"],
    f"""<p>The {L(p)} listing includes a reusable double-sided erasable surface.</p>
<p>The first photo shows one face. Flip the board if the other side is blank or printed; the page does not describe both faces. No cloth or spray is named for erasing.</p>
<p>Open the {L(p, "Volas drawing board listing")}.</p>"""))

arts.append(a(p, 4, "What Acrylic Construction Means on This Board",
    "what-acrylic-drawing-board-means", "acrylic drawing board",
    "The listing says lightweight and sturdy acrylic construction. No thickness is published.",
    ["acrylic drawing board", "lightweight board", "Volas drawing board", "sturdy listing", "buying guide", "default variant", "kids art", "listed material", "luminous board", "product guide"],
    f"""<p>The {L(p)} listing includes lightweight and sturdy acrylic construction.</p>
<p>No millimetre thickness is published. Sturdy is listing copy. Keep the board off the floor edge so it does not snap if it is dropped; the page does not give a drop test.</p>
<p>See the {L(p, "Volas drawing board")}.</p>"""))

arts.append(a(p, 5, "Pens and Practice Book on the Volas Drawing Board Listing",
    "drawing-board-pens-and-practice-book", "drawing board with pens",
    "The listing says colourful pens and a practice book. It does not count the pens or name the book.",
    ["drawing board pens", "practice book listing", "Volas drawing board", "what is included", "buying guide", "default variant", "kids art", "honest listing", "acrylic board", "product guide"],
    f"""<p>The {L(p)} listing says it comes with colorful pens and a practice book.</p>
<p>The first photo shows a fan of pens. This article will not count them. The practice book is not visible in that frame. Check the other images for the book.</p>
<p>Look at the {L(p, "Volas drawing board images")}.</p>"""))

arts.append(a(p, 6, "Who the Volas Drawing Board Is For",
    "who-the-luminous-drawing-board-is-for", "who a glow drawing board is for",
    "It may suit a carer who wants a listed glow board with pens and can accept a missing age and pen count.",
    ["who needs a drawing board", "Volas drawing board", "buying guide", "kids art", "glow board", "default variant", "acrylic", "honest listing", "erasable board", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed glow board and the photo set looks like enough art time.</p>
<p>It is a weaker fit if you need a published age, a pen count or a named ink type. Stay with a child who is using markers.</p>
<p>Open the {L(p, "Volas drawing board page")}.</p>"""))

arts.append(a(p, 7, "What the Drawing Board Photo Shows",
    "what-drawing-board-photos-show", "luminous board product photo",
    "The first photo is a dark square board with a mermaid drawing and a fan of pens. Judge the board from that image.",
    ["drawing board photo", "what the board looks like", "Volas drawing board", "mermaid scene", "buying visual", "default variant", "pens in photo", "kids art", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a dark square board with a mermaid drawing and a circular fan of pens.</p>
<p>The drawing on the board is a sample picture, not a printed character set you can order. There is one default variant. Use that photo for size and colour, not an invented light-up frame.</p>
<p>See the {L(p, "Volas drawing board image")}.</p>"""))

arts.append(a(p, 8, "What the Drawing Board Listing Does Not Specify",
    "what-drawing-board-listing-omits", "drawing board size",
    "No board size in centimetres, pen count, glow time or age is published.",
    ["drawing board specifications", "missing board size", "Volas drawing board", "buying checklist", "honest listing", "default variant", "acrylic", "glow listing", "kids art", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, how many pens, a glow timer or an age.</p>
<p>It does list glow-in-the-dark use, a double-sided erasable surface, acrylic, pens and a practice book. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas drawing board details")}.</p>"""))

arts.append(a(p, 9, "Creativity Wording on the Volas Drawing Board",
    "drawing-board-creativity-wording", "kids drawing board creativity",
    "Inspires creativity and hands-on art skills is listing copy, not a measured skill result.",
    ["creativity listing", "hands-on art board", "Volas drawing board", "honest listing", "buying guide", "kids art", "default variant", "glow board", "erasable", "product guide"],
    f"""<p>The {L(p)} listing says it inspires creativity and hands-on art skills.</p>
<p>Those lines are merchant copy. Use the board for drawing time. This article will not claim a learning outcome.</p>
<p>Open the {L(p, "Volas drawing board listing")}.</p>"""))

arts.append(a(p, 10, "Wiping and Reusing the Volas Drawing Board",
    "how-to-wipe-luminous-drawing-board", "erase a reusable drawing board",
    "The listing says reusable and erasable. It does not name a cleaner or a dry-wipe cloth.",
    ["wipe drawing board", "reuse erasable board", "Volas drawing board", "how-to", "kids art", "default variant", "acrylic", "listed reusable", "buying guide", "product guide"],
    f"""<p>The {L(p)} listing says reusable and erasable.</p>
<p>Wipe the surface as any booklet describes. The page does not name water, alcohol or a cloth. Let it dry before the next drawing. Keep markers off clothes and walls.</p>
<p>See the {L(p, "Volas drawing board")}.</p>"""))

p = OIL
arts.append(a(p, 1, "What the Volas Glass Oil Dispenser Listing Says",
    "what-glass-oil-dispenser-listing-says", "glass oil dispenser bottle",
    "The listing says spray or pour from one bottle, controlled dispensing, leak-resistant construction and one-handed use.",
    ["glass oil dispenser", "spray or pour bottle", "Volas oil bottle", "Best sellers", "leak-resistant", "one-handed oil", "buying guide", "default variant", "kitchen bottle", "product guide"],
    f"""<p>The {L(p)} listing says spray or pour from a single bottle, controlled and accurate dispensing, spill-free leak-resistant construction, convenient one-handed operation and use for healthier everyday cooking. It is in Best sellers.</p>
<p>Healthier cooking is listing copy, not a nutrition result. The first photo is a clear glass bottle with a cream spray cap and a small handle.</p>
<p>See the {L(p, "Volas oil dispenser page")}.</p>"""))

arts.append(a(p, 2, "What the Oil Dispenser Photos Show",
    "what-oil-dispenser-photos-show", "oil spray bottle photo",
    "The first photo is a clear glass bottle, a cream cap with a nozzle, a side handle and a dip tube.",
    ["oil dispenser photo", "what the bottle looks like", "Volas oil bottle", "Best sellers", "glass spray bottle", "buying visual", "default variant", "cream cap", "kitchen bottle", "product guide"],
    f"""<p>The first {L(p)} photo shows a clear cylindrical bottle, a cream top with a nozzle, a small handle and a tube inside.</p>
<p>That matches a spray-style cap. The listing also says pour. Check the other images for how pour works. There is no colour option.</p>
<p>Look at the {L(p, "Volas oil bottle images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas Glass Oil Dispenser Is For",
    "who-the-glass-oil-dispenser-is-for", "who a glass oil dispenser is for",
    "It may suit someone who wants a listed spray-or-pour glass bottle and can accept a missing volume in millilitres.",
    ["who needs an oil dispenser", "Volas oil bottle", "Best sellers", "buying guide", "spray bottle", "default variant", "glass kitchen", "honest listing", "one-handed", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed spray-or-pour bottle and the photo cap looks usable.</p>
<p>It is a weaker fit if you need a published millilitre size or a dishwasher mark. Those are not on the page. Leak-resistant is listing copy, not a drop-test score.</p>
<p>Open the {L(p, "Volas oil dispenser")} in Best sellers.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-portable-juicer-cup-listing-says",
    "what-juicer-cup-photos-show",
    "who-the-portable-juicer-cup-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next5-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-005-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [
        {"handle": "sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb", "reason": "First image is a hairbrush with unrelated card text, not a pet steam comb."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
