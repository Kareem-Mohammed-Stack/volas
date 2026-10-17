import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-006"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next6")
OUT.mkdir(parents=True, exist_ok=True)

OIL = {
    "id": "gid://shopify/Product/16492628935005",
    "title": "Volas Glass Oil Dispenser Bottle",
    "handle": "sollora-glass-oil-dispenser-bottle",
    "url": "https://www.volas.net/products/sollora-glass-oil-dispenser-bottle",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0020_Gemini_Generated_Image_zbo9clzbo9clzbo9.jpg?v=1788443737",
    "alt": "Clear glass bottle with a cream spray cap and a small handle",
}
LAMP = {
    "id": "gid://shopify/Product/16492629000541",
    "title": "Volas LED Desk Lamp",
    "handle": "sollora-led-desk-lamp",
    "url": "https://www.volas.net/products/sollora-led-desk-lamp",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0005_Gemini_Generated_Image_utwjiutwjiutwjiu.jpg?v=1788454099",
    "alt": "Dark spiral stand with a glowing blue sphere between two discs",
}
ANIMAL = {
    "id": "gid://shopify/Product/16492629131613",
    "title": "Volas Animal Shape Rechargeable Night Light",
    "handle": "sollora-animal-shape-rechargeable-night-light",
    "url": "https://www.volas.net/products/sollora-animal-shape-rechargeable-night-light",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0071_Vostara_Animal_Shape_Rechargeable_Night_Light.jpg?v=1788443557",
    "alt": "Cream dog-shaped night light lying down with closed eyes",
}
STAR = {
    "id": "gid://shopify/Product/16492629262685",
    "title": 'Volas "Rotating Starry Sky Projection Night Light "',
    "handle": "sollorarotating-starry-sky-projection-night-light",
    "url": "https://www.volas.net/products/sollorarotating-starry-sky-projection-night-light",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0027_Vostara_Rotating_Starry_Sky_Projection_Night_Light.jpg?v=1788443390",
    "alt": "Two cream round projectors with perforated tops on short legs",
}
ANKLE = {
    "id": "gid://shopify/Product/16492629360989",
    "title": "Volas Electric Heating Ankle Protector with Vibration Massage and Graphene Technology",
    "handle": "sollora-electric-heating-ankle-protector-with-vibration-massage-and-graphene-technology",
    "url": "https://www.volas.net/products/sollora-electric-heating-ankle-protector-with-vibration-massage-and-graphene-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0065_Vostara_Electric_Heating_Ankle_Protector_with_Vibration_Massage_and_Graphene_Technology.jpg?v=1788443354",
    "alt": "Dark grey wrap with a black control panel showing 38",
}
NAIL = {
    "id": "gid://shopify/Product/16492629459293",
    "title": "Volas LED Nail Lamp with Red Light Technology",
    "handle": "sollora-led-nail-lamp-with-red-light-technology",
    "url": "https://www.volas.net/products/sollora-led-nail-lamp-with-red-light-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0059_Vostara_LED_Nail_Lamp_with_Red_Light_Technology_43c303a6-2cbb-4ddb-b163-bd53c1e02f0a.jpg?v=1788443297",
    "alt": "Pink dome nail lamp with a digital display and lights under the rim",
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

p = OIL
arts.append(a(p, 4, "Spray or Pour on the Volas Glass Oil Dispenser",
    "spray-or-pour-oil-dispenser", "spray or pour oil dispenser",
    "The listing says spray or pour from a single bottle. The first photo shows a spray-style cap.",
    ["spray or pour oil", "glass oil dispenser", "Volas oil bottle", "Best sellers", "oil spray bottle", "buying guide", "default variant", "kitchen bottle", "listed functions", "product guide"],
    f"""<p>The {L(p)} listing says spray or pour from a single bottle.</p>
<p>The first photo is a cream cap with a nozzle and a tube in the glass. That looks like spray. Check the other images for how pour is meant to work. This article will not invent a second spout.</p>
<p>See the {L(p, "Volas oil dispenser details")}.</p>"""))

arts.append(a(p, 5, "What Leak-Resistant Means on This Oil Bottle",
    "leak-resistant-oil-dispenser-listing", "leak-resistant oil dispenser",
    "The listing says spill-free leak-resistant construction. It does not publish a drop test or a seal name.",
    ["leak-resistant oil bottle", "spill-free dispenser", "Volas oil bottle", "Best sellers", "listed seal", "buying guide", "default variant", "glass kitchen", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes spill-free leak-resistant construction.</p>
<p>Those words are listing copy, not a lab score. The page does not name a gasket or a dishwasher mark. Keep the cap seated and wipe the nozzle after you fill it.</p>
<p>Read the {L(p, "Volas oil bottle listing")}.</p>"""))

arts.append(a(p, 6, "One-Handed Use on the Volas Oil Dispenser",
    "one-handed-oil-dispenser", "one-handed oil dispenser",
    "The listing says convenient one-handed operation. The first photo includes a small side handle.",
    ["one-handed oil bottle", "oil dispenser handle", "Volas oil bottle", "Best sellers", "listed use", "buying guide", "default variant", "glass spray", "kitchen bottle", "product guide"],
    f"""<p>The {L(p)} listing says convenient one-handed operation.</p>
<p>The first photo shows a small handle on the cream cap. One-handed is listing copy for that grip, not a promise for every bottle size of oil. Practise the spray over a plate first.</p>
<p>Open the {L(p, "Volas oil dispenser page")}.</p>"""))

arts.append(a(p, 7, "Healthier Cooking Wording on the Oil Dispenser",
    "healthier-cooking-oil-dispenser-wording", "oil dispenser healthier cooking",
    "Ideal for healthier everyday cooking is listing copy, not a nutrition result.",
    ["healthier cooking listing", "oil spray wording", "Volas oil bottle", "Best sellers", "honest listing", "buying guide", "default variant", "glass dispenser", "kitchen bottle", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for healthier everyday cooking.</p>
<p>That line is merchant copy. A spray can change how much oil you put on a pan. This article will not claim a calorie or diet result.</p>
<p>See the {L(p, "Volas oil dispenser")} in Best sellers.</p>"""))

arts.append(a(p, 8, "What the Oil Dispenser Listing Does Not Specify",
    "what-oil-dispenser-listing-omits", "oil dispenser bottle size",
    "No millilitre volume, glass thickness or dishwasher mark is published.",
    ["oil dispenser specifications", "missing bottle size", "Volas oil bottle", "Best sellers", "buying checklist", "honest listing", "default variant", "glass spray", "kitchen bottle", "product guide"],
    f"""<p>The {L(p)} page does not list millilitres, glass thickness or a dishwasher icon.</p>
<p>It does list spray or pour, controlled dispensing, leak-resistant construction and one-handed use. Shop those facts plus the photo of the clear bottle.</p>
<p>Read the {L(p, "Volas oil bottle details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Glass Oil Dispenser",
    "how-to-use-glass-oil-dispenser", "how to use a glass oil dispenser",
    "Fill the glass bottle, fit the cream cap and use the listed spray or pour action. Volume is not published.",
    ["how to use oil dispenser", "fill oil spray bottle", "Volas oil bottle", "Best sellers", "how-to", "default variant", "glass kitchen", "listed spray", "buying guide", "product guide"],
    f"""<p>The {L(p)} is listed as a spray-or-pour bottle. One default variant is listed.</p>
<p>Fill it with the oil you already cook with, seat the cap and try a short spray over a bowl. The page does not give a fill line. Wipe the nozzle and store it upright.</p>
<p>Open the {L(p, "Volas oil dispenser")}.</p>"""))

arts.append(a(p, 10, "Controlled Dispensing on the Volas Oil Bottle",
    "glass-oil-dispenser-controlled-pour", "controlled oil dispensing bottle",
    "The listing says controlled and accurate oil dispensing. It does not publish a millilitre-per-spray figure.",
    ["controlled oil pour", "accurate oil spray", "Volas oil bottle", "Best sellers", "listed control", "buying guide", "default variant", "glass dispenser", "kitchen bottle", "product guide"],
    f"""<p>The {L(p)} listing includes controlled and accurate oil dispensing.</p>
<p>Accurate is listing copy. No millilitres per spray is published. Use short presses until you see what comes out of this cap.</p>
<p>See the {L(p, "Volas oil bottle")}.</p>"""))

p = LAMP
arts.append(a(p, 1, "What the Volas LED Desk Lamp Listing Says",
    "what-led-desk-lamp-listing-says", "LED desk lamp listing",
    "The listing says a magnetic floating design, 15W wireless phone charging, gesture operation and multi-mode RGB glow.",
    ["LED desk lamp", "magnetic floating lamp", "Volas desk lamp", "Electrics", "15W wireless charging", "RGB lamp", "buying guide", "default variant", "gesture lamp", "product guide"],
    f"""<p>The {L(p)} listing says a futuristic magnetic floating design, convenient 15W wireless phone charging, responsive hand gesture operation, colourful multi-mode RGB ambient glow, and use for home, office and desk setup. It is in Electrics.</p>
<p>The first photo is a dark spiral stand with a glowing blue sphere between two discs. Wireless charging is not visible in that still.</p>
<p>See the {L(p, "Volas desk lamp page")}.</p>"""))

arts.append(a(p, 2, "What the LED Desk Lamp Photo Shows",
    "what-led-desk-lamp-photos-show", "magnetic lamp product photo",
    "The first photo is a dark spiral stand, two discs and a glowing blue sphere. Judge the lamp from that image.",
    ["desk lamp photo", "what the lamp looks like", "Volas desk lamp", "Electrics", "floating sphere lamp", "buying visual", "default variant", "blue glow", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a dark stand that curves around a bright blue sphere, with a disc above and below.</p>
<p>That matches the listed floating design. The still does not show a phone on a charging pad or a hand gesture. There is one default variant.</p>
<p>Look at the {L(p, "Volas desk lamp images")}.</p>"""))

arts.append(a(p, 3, "What Magnetic Floating Means on This Lamp",
    "what-magnetic-floating-lamp-means", "magnetic floating desk lamp",
    "The listing says a futuristic magnetic floating design. It does not publish a magnet grade or a hover height.",
    ["magnetic floating lamp", "levitating desk lamp", "Volas desk lamp", "Electrics", "listed design", "buying guide", "default variant", "LED lamp", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a futuristic magnetic floating design.</p>
<p>The photo sphere sits in the open spiral. This article will not invent a millimetre gap or a magnet name. Keep the stand on a level desk and away from small metal objects if a booklet says so.</p>
<p>Read the {L(p, "Volas lamp details")}.</p>"""))

arts.append(a(p, 4, "15W Wireless Charging on the Volas Desk Lamp",
    "15w-wireless-charging-desk-lamp", "15W wireless charging lamp",
    "The listing says convenient 15W wireless phone charging. The first photo does not show a phone on the base.",
    ["15W wireless lamp", "desk lamp phone charging", "Volas desk lamp", "Electrics", "listed charging", "buying guide", "default variant", "LED lamp", "honest photo", "product guide"],
    f"""<p>The {L(p)} listing includes convenient 15W wireless phone charging.</p>
<p>15W is the figure on the page. It does not name phone models or a Qi mark. The first photo does not show a pad in use. Check the other images and any in-box card before you rest a phone on it.</p>
<p>Open the {L(p, "Volas desk lamp listing")}.</p>"""))

arts.append(a(p, 5, "Hand Gesture Operation on the Volas Lamp",
    "hand-gesture-led-desk-lamp", "gesture control desk lamp",
    "The listing says responsive hand gesture operation. It does not publish a sensor range.",
    ["gesture desk lamp", "hand wave lamp", "Volas desk lamp", "Electrics", "listed controls", "buying guide", "default variant", "RGB lamp", "how-to", "product guide"],
    f"""<p>The {L(p)} listing says responsive hand gesture operation.</p>
<p>No sensor distance or a list of wave commands is published. Use the gestures any booklet describes. This article will not invent an on-off wave.</p>
<p>See the {L(p, "Volas lamp page")}.</p>"""))

arts.append(a(p, 6, "RGB Ambient Glow on the Volas Desk Lamp",
    "rgb-ambient-glow-desk-lamp", "RGB desk lamp glow",
    "The listing says colourful multi-mode RGB ambient glow. Colour names and a lumen figure are not published.",
    ["RGB desk lamp", "ambient glow lamp", "Volas desk lamp", "Electrics", "listed glow", "buying guide", "default variant", "colourful lamp", "magnetic lamp", "product guide"],
    f"""<p>The {L(p)} listing includes colourful multi-mode RGB ambient glow.</p>
<p>The first photo is a single blue sphere. Other colours are listing copy, not a palette in that frame. No lumen or a mode count is published.</p>
<p>Read the {L(p, "Volas desk lamp")}.</p>"""))

arts.append(a(p, 7, "Home, Office and Desk Use on the Lamp Listing",
    "led-desk-lamp-home-office", "desk lamp for home office",
    "The listing says it is great for home, office and desk setup. Room size is not published.",
    ["home office lamp", "desk setup lamp", "Volas desk lamp", "Electrics", "listed rooms", "buying guide", "default variant", "LED lamp", "RGB glow", "product guide"],
    f"""<p>The {L(p)} listing says it is great for home, office and desk setup.</p>
<p>Those are rooms on the page, not a brightness test. The first photo is a compact stand on a podium. Judge whether it fits your desk from that image plus the other photos.</p>
<p>Open the {L(p, "Volas lamp in Electrics")}.</p>"""))

arts.append(a(p, 8, "Who the Volas LED Desk Lamp Is For",
    "who-the-led-desk-lamp-is-for", "who a magnetic desk lamp is for",
    "It may suit someone who wants the listed floating lamp and can accept a missing lumen figure.",
    ["who needs a desk lamp", "Volas desk lamp", "Electrics", "buying guide", "magnetic lamp", "default variant", "15W charging", "honest listing", "RGB lamp", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed floating lamp and the spiral photo looks like the piece you expect.</p>
<p>It is a weaker fit if you need a published lumen figure, a named phone list for the 15W pad or a measured gesture range. Those are not on the page.</p>
<p>See the {L(p, "Volas desk lamp")}.</p>"""))

arts.append(a(p, 9, "What the Desk Lamp Listing Does Not Specify",
    "what-led-desk-lamp-listing-omits", "LED desk lamp specifications",
    "No lamp wattage, lumen figure, cable type or height in centimetres is published.",
    ["desk lamp specifications", "missing lamp size", "Volas desk lamp", "Electrics", "buying checklist", "honest listing", "default variant", "15W listed", "RGB lamp", "product guide"],
    f"""<p>The {L(p)} page does not list lamp watts, lumens, a cable name or height in centimetres.</p>
<p>It does list a magnetic floating design, 15W wireless charging, gesture operation and RGB glow. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas desk lamp details")}.</p>"""))

arts.append(a(p, 10, "Using the Volas LED Desk Lamp Day to Day",
    "using-led-desk-lamp-day-to-day", "how to use a magnetic desk lamp",
    "Place the stand on a level desk and use the listed gesture and RGB modes. Charging hours are not published.",
    ["how to use desk lamp", "everyday LED lamp", "Volas desk lamp", "Electrics", "how-to", "default variant", "gesture lamp", "magnetic lamp", "buying guide", "product guide"],
    f"""<p>The {L(p)} is listed for a desk setup. One default variant is listed.</p>
<p>Set the stand on a level surface. Use the gesture and colour modes any booklet describes. The page does not say how long the 15W pad needs a wall supply. Keep drinks away from the base.</p>
<p>Open the {L(p, "Volas LED desk lamp")}.</p>"""))

p = ANIMAL
arts.append(a(p, 1, "What the Animal Night Light Listing Says",
    "what-animal-night-light-listing-says", "animal shape night light",
    "The listing says eye-safe illumination, USB rechargeable power, three brightness modes and an animal-inspired design.",
    ["animal night light", "rechargeable night light", "Volas night light", "New Arrivals", "Electrics", "USB night light", "three brightness modes", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p)} listing says gentle and comfortable eye-safe illumination, convenient USB rechargeable power, three customisable brightness modes, a cute animal-inspired design, and use for bedrooms, nurseries and kids' rooms. It is in New Arrivals and Electrics.</p>
<p>The first photo is a cream dog-shaped light lying down with closed eyes.</p>
<p>See the {L(p, "Volas animal night light page")}.</p>"""))

arts.append(a(p, 2, "What the Animal Night Light Photo Shows",
    "what-animal-night-light-photos-show", "dog night light photo",
    "The first photo is a cream dog-shaped light on a podium. Other animal shapes are not in that frame.",
    ["night light photo", "what the light looks like", "Volas night light", "New Arrivals", "dog-shaped lamp", "buying visual", "default variant", "Electrics", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a smooth cream figure with ears, a tail and a sleeping face.</p>
<p>That is a dog-like shape. The listing says animal-inspired, not a named breed. There is one default variant. Use that photo for size and colour.</p>
<p>Look at the {L(p, "Volas night light images")}.</p>"""))

arts.append(a(p, 3, "USB Rechargeable Use on the Animal Night Light",
    "usb-rechargeable-animal-night-light", "USB rechargeable night light",
    "The listing says convenient USB rechargeable power. Charge time and cable type are not published.",
    ["USB night light", "rechargeable animal lamp", "Volas night light", "New Arrivals", "listed USB", "buying guide", "default variant", "Electrics", "kids room light", "product guide"],
    f"""<p>The {L(p)} listing includes convenient USB rechargeable power.</p>
<p>The page does not name USB-A, USB-C or minutes to a full charge. Use any cable described in the box. Hours of glow are not published.</p>
<p>Read the {L(p, "Volas night light listing")}.</p>"""))

arts.append(a(p, 4, "Three Brightness Modes on the Night Light",
    "animal-night-light-brightness-modes", "three brightness night light",
    "The listing says three customisable brightness modes. It does not name the three levels.",
    ["three brightness modes", "dimmable night light", "Volas night light", "New Arrivals", "listed modes", "buying guide", "default variant", "Electrics", "USB lamp", "product guide"],
    f"""<p>The {L(p)} listing includes three customisable brightness modes.</p>
<p>Customisable is listing copy. The page does not name low, mid and high or a lumen figure. Switch modes as any booklet describes.</p>
<p>Open the {L(p, "Volas animal night light")}.</p>"""))

arts.append(a(p, 5, "Eye-Safe Wording on the Volas Night Light",
    "animal-night-light-eye-safe-wording", "eye-safe night light listing",
    "Gentle and comfortable eye-safe illumination is listing copy, not an eye-test result.",
    ["eye-safe listing", "gentle night light", "Volas night light", "New Arrivals", "honest listing", "buying guide", "default variant", "Electrics", "kids room", "product guide"],
    f"""<p>The {L(p)} listing says gentle and comfortable eye-safe illumination.</p>
<p>Those words are merchant copy, not a clinical rating. Place it where a child cannot pull a cable. This article will not claim a sleep or eye result.</p>
<p>See the {L(p, "Volas night light details")}.</p>"""))

arts.append(a(p, 6, "Bedrooms, Nurseries and Kids' Rooms on the Listing",
    "animal-night-light-for-bedrooms", "nursery animal night light",
    "The listing says it is ideal for bedrooms, nurseries and kids' rooms. No age is published.",
    ["nursery night light", "kids room lamp", "Volas night light", "New Arrivals", "listed rooms", "buying guide", "default variant", "Electrics", "animal lamp", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for bedrooms, nurseries and kids' rooms.</p>
<p>No age or a night-light distance is published. The first photo is a small cream figure. Stay with a child who cannot chew the light or the cable.</p>
<p>Read the {L(p, "Volas night light page")}.</p>"""))

arts.append(a(p, 7, "Who the Animal Night Light Is For",
    "who-the-animal-night-light-is-for", "who an animal night light is for",
    "It may suit a carer who wants the listed USB animal light and can accept a missing charge time.",
    ["who needs a night light", "Volas night light", "New Arrivals", "buying guide", "USB lamp", "default variant", "Electrics", "honest listing", "dog-shaped light", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed animal light and the cream dog-shaped photo looks right.</p>
<p>It is a weaker fit if you need a published charge time, a lumen figure or more than one animal option. The page lists a default title only.</p>
<p>Open the {L(p, "Volas animal night light")}.</p>"""))

arts.append(a(p, 8, "What the Night Light Listing Does Not Specify",
    "what-animal-night-light-listing-omits", "animal night light specifications",
    "No charge minutes, lumen figure, size in centimetres or age is published.",
    ["night light specifications", "missing lamp size", "Volas night light", "New Arrivals", "buying checklist", "honest listing", "default variant", "Electrics", "USB rechargeable", "product guide"],
    f"""<p>The {L(p)} page does not list charge minutes, lumens, centimetres or an age.</p>
<p>It does list USB rechargeable use, three brightness modes, eye-safe wording and bedroom use. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas night light details")}.</p>"""))

arts.append(a(p, 9, "Animal-Inspired Design on This Night Light",
    "animal-inspired-night-light-design", "animal inspired night light",
    "The listing says a cute and charming animal-inspired design. The first photo is a dog-like figure.",
    ["animal inspired lamp", "cute night light", "Volas night light", "New Arrivals", "listed design", "buying guide", "default variant", "Electrics", "cream lamp", "product guide"],
    f"""<p>The {L(p)} listing includes a cute and charming animal-inspired design.</p>
<p>Cute is listing copy. The first photo is one cream dog-like shape. This article will not invent other animals in the box.</p>
<p>Look at the {L(p, "Volas night light")}.</p>"""))

arts.append(a(p, 10, "How to Use the Volas Animal Night Light",
    "how-to-use-animal-night-light", "how to use a rechargeable night light",
    "Charge it with the listed USB power and switch the three brightness modes. Hours of glow are not published.",
    ["how to use night light", "charge animal lamp", "Volas night light", "New Arrivals", "how-to", "default variant", "Electrics", "USB lamp", "buying guide", "product guide"],
    f"""<p>The {L(p)} is listed as USB rechargeable with three brightness modes.</p>
<p>Charge it before bedtime. Switch modes as any booklet describes. The page does not say how long a charge lasts. Keep the light dry unless a card says otherwise.</p>
<p>Open the {L(p, "Volas animal night light")}.</p>"""))

p = STAR
arts.append(a(p, 1, "What the Starry Sky Night Light Listing Says",
    "what-starry-sky-night-light-listing-says", "starry sky projection night light",
    "The listing says a rotating starry sky projection, multiple themes, USB power with rechargeable battery options and adjustable brightness.",
    ["starry sky night light", "projection night light", "Volas projector", "New Arrivals", "Electrics", "rotating projector", "USB night light", "buying guide", "default variant", "product guide"],
    f"""<p>The {L(p, "Volas rotating starry sky projection night light")} listing says a captivating starry sky projection experience, a rotating display with multiple dreamy themes, USB powered with rechargeable battery options, adjustable brightness, and use for bedrooms and stylish home décor. It is in New Arrivals and Electrics.</p>
<p>The first photo is two cream units with perforated tops. Projection is not visible in that still.</p>
<p>See the {L(p, "Volas starry sky light page")}.</p>"""))

arts.append(a(p, 2, "What the Starry Sky Photos Show",
    "what-starry-sky-night-light-photos-show", "star projector product photo",
    "The first photo is two cream round units with perforated tops. The still does not show a ceiling projection.",
    ["star projector photo", "what the projector looks like", "Volas projector", "New Arrivals", "cream projector", "buying visual", "default variant", "Electrics", "honest photo", "product guide"],
    f"""<p>The first {L(p, "Volas starry sky night light")} photo shows two short cream units with hole-pattern lids. One has a power symbol on the front.</p>
<p>The listing does not say you receive a pair. Treat the two units as a photo, not a published pack count. Stars on a ceiling are not in this frame.</p>
<p>Look at the {L(p, "Volas projector images")}.</p>"""))

arts.append(a(p, 3, "Rotating Themes on the Starry Sky Light",
    "rotating-starry-sky-themes", "rotating star projector themes",
    "The listing says a rotating display with multiple dreamy themes. Theme names are not published.",
    ["rotating star projector", "dreamy themes listing", "Volas projector", "New Arrivals", "listed themes", "buying guide", "default variant", "Electrics", "starry sky", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} listing includes a rotating display with multiple dreamy themes.</p>
<p>Dreamy is listing copy. The page does not name the themes or a rotation speed. Check the other images for sample skies.</p>
<p>Read the {L(p, "Volas projector listing")}.</p>"""))

arts.append(a(p, 4, "USB Power on the Starry Sky Night Light",
    "usb-starry-sky-night-light", "USB star projector",
    "The listing says USB powered with rechargeable battery options. Charge time is not published.",
    ["USB star projector", "rechargeable projector", "Volas projector", "New Arrivals", "listed power", "buying guide", "default variant", "Electrics", "starry sky", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} listing says USB powered with rechargeable battery options.</p>
<p>That line can mean USB and a battery. The page does not name a capacity or minutes to charge. Use the cable described in the box.</p>
<p>Open the {L(p, "Volas projector page")}.</p>"""))

arts.append(a(p, 5, "Adjustable Brightness on the Star Projector",
    "starry-sky-adjustable-brightness", "adjustable star projector",
    "The listing says adjustable brightness for customised ambience. A lumen figure is not published.",
    ["adjustable star projector", "projector brightness", "Volas projector", "New Arrivals", "listed brightness", "buying guide", "default variant", "Electrics", "starry sky", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} listing includes adjustable brightness for customised ambience.</p>
<p>Ambience is listing copy. No lumen or a mode count is published. Dim it as any booklet describes.</p>
<p>See the {L(p, "Volas projector details")}.</p>"""))

arts.append(a(p, 6, "Bedroom and Décor Use on the Starry Listing",
    "starry-sky-light-for-bedrooms", "bedroom star projector",
    "The listing says it is ideal for bedrooms and stylish home décor. Room size is not published.",
    ["bedroom star projector", "home décor light", "Volas projector", "New Arrivals", "listed rooms", "buying guide", "default variant", "Electrics", "starry sky", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} listing says it is ideal for bedrooms and stylish home décor.</p>
<p>Stylish is listing copy. The first photo is two small cream units. Judge whether they fit a shelf from that image. This article will not claim a mood result.</p>
<p>Read the {L(p, "Volas projector")} in New Arrivals.</p>"""))

arts.append(a(p, 7, "Who the Starry Sky Night Light Is For",
    "who-the-starry-sky-night-light-is-for", "who a star projector is for",
    "It may suit someone who wants the listed rotating projector and can accept a missing theme list.",
    ["who needs a star projector", "Volas projector", "New Arrivals", "buying guide", "USB projector", "default variant", "Electrics", "honest listing", "starry sky", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} may suit you if you want the listed rotating projection and can work from the cream-unit photos.</p>
<p>It is a weaker fit if you need a published pack count, theme names or a charge time. The first photo shows two units; the page does not confirm a pair.</p>
<p>Open the {L(p, "Volas projector page")}.</p>"""))

arts.append(a(p, 8, "What the Starry Sky Listing Does Not Specify",
    "what-starry-sky-listing-omits", "star projector specifications",
    "No theme names, charge minutes, lumen figure or pack count is published.",
    ["star projector specifications", "missing projector details", "Volas projector", "New Arrivals", "buying checklist", "honest listing", "default variant", "Electrics", "USB powered", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} page does not list theme names, charge minutes, lumens or how many units you receive.</p>
<p>It does list a rotating starry projection, USB power with rechargeable battery options and adjustable brightness. Shop those facts plus the photos.</p>
<p>See the {L(p, "Volas projector details")}.</p>"""))

arts.append(a(p, 9, "How to Start the Volas Starry Sky Light",
    "how-to-start-starry-sky-night-light", "how to use a star projector",
    "Power it with the listed USB option, point the perforated top and use the brightness control. Projection distance is not published.",
    ["how to use star projector", "start starry sky light", "Volas projector", "New Arrivals", "how-to", "default variant", "Electrics", "USB projector", "buying guide", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} is listed as a rotating projector. One default variant is listed.</p>
<p>Place a unit on a stable surface, connect the listed USB power and point the perforated top toward a wall or ceiling. The page does not give a throw distance. Darken the room to see the effect.</p>
<p>Open the {L(p, "Volas projector")}.</p>"""))

arts.append(a(p, 10, "Projection Versus the Still Photo",
    "starry-sky-projection-versus-photo", "starry sky projection photo",
    "The listing describes a starry sky projection. The first photo is two cream units with no sky shown.",
    ["projection versus photo", "starry sky still", "Volas projector", "New Arrivals", "honest photo", "buying visual", "default variant", "Electrics", "cream units", "product guide"],
    f"""<p>The {L(p, "Volas starry sky night light")} listing describes a captivating starry sky projection.</p>
<p>Captivating is listing copy. The first photo does not show stars on a ceiling. Check later images for a sample sky before you buy for that look.</p>
<p>Look at the {L(p, "Volas projector images")}.</p>"""))

p = ANKLE
arts.append(a(p, 1, "What the Heating Ankle Protector Listing Says",
    "what-heating-ankle-protector-listing-says", "electric heating ankle protector",
    "The listing says graphene-based heat, gentle vibration, customisable temperature and a lightweight wrap. It is not listed as a treatment.",
    ["heating ankle wrap", "vibration ankle protector", "Volas ankle wrap", "Best sellers", "graphene heat listing", "buying guide", "default variant", "electric wrap", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says advanced graphene-based heat therapy, gentle vibration for relaxing massage, customisable temperature settings, targeted comfort for multiple body areas and a lightweight design. It is in Best sellers.</p>
<p>Therapy and relaxing massage are listing copy, not a medical result. The first photo is a dark grey wrap with a black panel that reads 38.</p>
<p>See the {L(p, "Volas ankle wrap page")}.</p>"""))

arts.append(a(p, 2, "What the Ankle Protector Photo Shows",
    "what-ankle-protector-photos-show", "heated ankle wrap photo",
    "The first photo is a dark grey wrap with a black panel, three icons and a display that reads 38.",
    ["ankle wrap photo", "what the wrap looks like", "Volas ankle wrap", "Best sellers", "heated wrap", "buying visual", "default variant", "display 38", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a short dark wrap standing upright, with a black oval control and the number 38.</p>
<p>That looks like a heated wrap. The title says ankle; the listing also says multiple body areas. The still does not show it on a leg. There is one default variant.</p>
<p>Look at the {L(p, "Volas wrap images")}.</p>"""))

arts.append(a(p, 3, "Graphene Heat Wording on This Wrap",
    "graphene-heat-ankle-wrap-listing", "graphene heating ankle wrap",
    "The listing says graphene-based heat therapy. Graphene is a listed material word, not a proven treatment.",
    ["graphene heat wrap", "listed graphene", "Volas ankle wrap", "Best sellers", "honest listing", "buying guide", "default variant", "electric heat", "not a treatment", "product guide"],
    f"""<p>The {L(p)} listing includes advanced graphene-based heat therapy.</p>
<p>Graphene is the word on the page. Therapy is listing copy. This article will not claim pain relief or a recovery result. Use the heat settings any booklet describes.</p>
<p>Read the {L(p, "Volas wrap listing")}.</p>"""))

arts.append(a(p, 4, "Vibration on the Volas Ankle Wrap",
    "vibration-massage-ankle-wrap", "vibration ankle wrap",
    "The listing says gentle vibration for relaxing massage. It does not publish a motor speed.",
    ["vibration ankle wrap", "listed massage wrap", "Volas ankle wrap", "Best sellers", "gentle vibration", "buying guide", "default variant", "honest listing", "electric wrap", "product guide"],
    f"""<p>The {L(p)} listing says gentle vibration for relaxing massage.</p>
<p>Relaxing is listing copy, not a measured result. No vibration level is published. Use the control as any booklet describes and stop if it feels too strong.</p>
<p>Open the {L(p, "Volas ankle wrap")}.</p>"""))

arts.append(a(p, 5, "Temperature Settings on the Ankle Protector",
    "ankle-wrap-temperature-settings", "adjustable heat ankle wrap",
    "The listing says customisable temperature settings. The first photo display reads 38. Units are not published.",
    ["adjustable heat wrap", "temperature ankle wrap", "Volas ankle wrap", "Best sellers", "listed settings", "buying guide", "default variant", "display 38", "electric wrap", "product guide"],
    f"""<p>The {L(p)} listing includes customisable temperature settings.</p>
<p>The first photo shows 38 on the panel. The page does not say that figure is Celsius or a locked default. Do not invent a temperature range from the photo alone.</p>
<p>See the {L(p, "Volas wrap details")}.</p>"""))

arts.append(a(p, 6, "Ankle Title Versus Multiple Body Areas",
    "ankle-wrap-multiple-body-areas", "heated wrap for more than ankles",
    "The title says ankle protector. The listing also says targeted comfort for multiple body areas.",
    ["ankle wrap listing", "multiple body areas", "Volas ankle wrap", "Best sellers", "honest listing", "buying guide", "default variant", "heated wrap", "title versus copy", "product guide"],
    f"""<p>The {L(p)} title names an ankle protector. The listing also says targeted comfort for multiple body areas.</p>
<p>Shop both lines. The first photo is a short wrap, not a full-leg sleeve. This article will not invent knee or wrist use beyond what the page writes.</p>
<p>Read the {L(p, "Volas wrap page")}.</p>"""))

arts.append(a(p, 7, "Lightweight Wear on the Volas Wrap",
    "lightweight-heating-ankle-wrap", "lightweight heated ankle wrap",
    "The listing says a lightweight design for comfortable wear. No weight in grams is published.",
    ["lightweight ankle wrap", "comfortable wear listing", "Volas ankle wrap", "Best sellers", "listed weight", "buying guide", "default variant", "electric wrap", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a lightweight design for comfortable wear.</p>
<p>Comfortable is listing copy. No gram weight or a size chart is published. Try the wrap over a thin sock first if a booklet allows that.</p>
<p>Open the {L(p, "Volas ankle wrap listing")}.</p>"""))

arts.append(a(p, 8, "Who the Heating Ankle Wrap Is For",
    "who-the-heating-ankle-wrap-is-for", "who a heated ankle wrap is for",
    "It may suit someone who wants the listed heat-and-vibration wrap and can accept missing sizes.",
    ["who needs an ankle wrap", "Volas ankle wrap", "Best sellers", "buying guide", "heated wrap", "default variant", "honest listing", "not a treatment", "electric wrap", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed heat and vibration wrap and the grey photo looks wearable.</p>
<p>It is a weaker fit if you need a published size chart, a temperature range or a medical claim. This wrap is not listed as treatment.</p>
<p>See the {L(p, "Volas wrap")} in Best sellers.</p>"""))

arts.append(a(p, 9, "What the Ankle Wrap Listing Does Not Specify",
    "what-ankle-wrap-listing-omits", "heated ankle wrap specifications",
    "No size chart, wattage, charge time or temperature range is published.",
    ["ankle wrap specifications", "missing wrap size", "Volas ankle wrap", "Best sellers", "buying checklist", "honest listing", "default variant", "graphene listing", "electric wrap", "product guide"],
    f"""<p>The {L(p)} page does not list a size, watts, charge minutes or a temperature range.</p>
<p>It does list graphene heat wording, vibration, customisable temperature and a lightweight wrap. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas wrap details")}.</p>"""))

arts.append(a(p, 10, "This Wrap Is Not Listed as Treatment",
    "heating-ankle-wrap-not-a-treatment", "heated wrap not a treatment",
    "Heat therapy and relaxing massage are listing words. The page does not offer a medical result.",
    ["not a treatment", "honest heat wrap", "Volas ankle wrap", "Best sellers", "listing copy", "buying guide", "default variant", "vibration wrap", "electric wrap", "product guide"],
    f"""<p>The {L(p)} uses heat therapy and relaxing massage in the listing.</p>
<p>Those are merchant words. Do not use this page as care advice. If you have an injury, speak to a clinician. Use the wrap only as the booklet describes.</p>
<p>Open the {L(p, "Volas ankle wrap page")}.</p>"""))

p = NAIL
arts.append(a(p, 1, "What the LED Nail Lamp Listing Says",
    "what-led-nail-lamp-listing-says", "LED nail lamp listing",
    "The listing says rapid LED drying, 66 LED beads, automatic timer controls and red-light comfort technology.",
    ["LED nail lamp", "gel polish lamp", "Volas nail lamp", "Electrics", "66 LED beads", "timer nail lamp", "buying guide", "default variant", "red light listing", "product guide"],
    f"""<p>The {L(p)} listing says rapid LED-powered nail drying, 66 high-intensity LED light beads, convenient automatic timer controls, gentle red-light comfort technology and professional-grade gel polish curing. It is in Electrics.</p>
<p>Rapid and professional-grade are listing copy. The first photo is a pink dome with a digital display and lights under the rim.</p>
<p>See the {L(p, "Volas nail lamp page")}.</p>"""))

arts.append(a(p, 2, "What the Nail Lamp Photo Shows",
    "what-led-nail-lamp-photos-show", "pink nail lamp photo",
    "The first photo is a pink dome lamp with a digital display and lights under the rim. Judge the lamp from that image.",
    ["nail lamp photo", "what the lamp looks like", "Volas nail lamp", "Electrics", "pink dome lamp", "buying visual", "default variant", "LED beads", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a glossy pink dome, a small display and a row of lights under the opening.</p>
<p>That matches a hand-in nail lamp. There is one default variant. Use that photo for colour and shape, not an invented wattage.</p>
<p>Look at the {L(p, "Volas nail lamp images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas LED Nail Lamp Is For",
    "who-the-led-nail-lamp-is-for", "who an LED nail lamp is for",
    "It may suit someone who wants the listed 66-bead lamp and can accept a missing wattage figure.",
    ["who needs a nail lamp", "Volas nail lamp", "Electrics", "buying guide", "gel lamp", "default variant", "66 LEDs", "honest listing", "timer lamp", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed LED lamp and the pink dome photo looks like the unit you expect.</p>
<p>It is a weaker fit if you need a published wattage, a timer in seconds or a named gel list. Those are not on the page. Red-light comfort is listing copy, not a skin result.</p>
<p>Open the {L(p, "Volas nail lamp")} in Electrics.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-glass-oil-dispenser-listing-says",
    "what-oil-dispenser-photos-show",
    "who-the-glass-oil-dispenser-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
for payload in arts:
    body = payload["article"]["body"].lower()
    assert "<h1" not in body
    assert "neakasa" not in body
    assert "sun x" not in body
    assert "dyson" not in body

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next6-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-006-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [
        {
            "handle": "sollora-hair-washing-brush-and-shampoo-comb",
            "title": "Volas Neakasa P1 Pro Pet Grooming Clipper",
            "reason": "Shopify title uses a third-party brand. Handle is a hair-washing brush, not a clipper. Do not name that brand in tags or body.",
        }
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
