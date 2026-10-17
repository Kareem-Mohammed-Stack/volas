import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-007"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next7")
OUT.mkdir(parents=True, exist_ok=True)

NAIL = {
    "id": "gid://shopify/Product/16492629459293",
    "title": "Volas LED Nail Lamp with Red Light Technology",
    "handle": "sollora-led-nail-lamp-with-red-light-technology",
    "url": "https://www.volas.net/products/sollora-led-nail-lamp-with-red-light-technology",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0059_Vostara_LED_Nail_Lamp_with_Red_Light_Technology_43c303a6-2cbb-4ddb-b163-bd53c1e02f0a.jpg?v=1788443297",
    "alt": "Pink dome nail lamp with a digital display and lights under the rim",
}
BRUSH = {
    "id": "gid://shopify/Product/16492629557597",
    "title": "Volas Multifunctional Wireless Electric Cleaning Brush with Voice Prompt",
    "handle": "sollora-multifunctional-wireless-electric-cleaning-brush-with-voice-prompt",
    "url": "https://www.volas.net/products/sollora-multifunctional-wireless-electric-cleaning-brush-with-voice-prompt",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0014_4aebf55f-0ef1-4716-840d-94cbb6e8c618.jpg?v=1788443229",
    "alt": "White electric cleaning brush with pole attachments and a row of brush heads",
}
HAIR = {
    "id": "gid://shopify/Product/16492629655901",
    "title": "Volas Hair-washing brush and shampoo comb",
    "handle": "sollora-hair-washing-brush-and-shampoo-comb-1",
    "url": "https://www.volas.net/products/sollora-hair-washing-brush-and-shampoo-comb-1",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0022_watermarked_img_4800252094613985457.jpg?v=1788441078",
    "alt": "Three round silicone scalp brushes in yellow, beige and dark green",
}
TV = {
    "id": "gid://shopify/Product/16492629754205",
    "title": "Volas Cinema Immersion TV Backlight",
    "handle": "vostora-cinema-immersion-tv-backlight",
    "url": "https://www.volas.net/products/vostora-cinema-immersion-tv-backlight",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0006_Gemini_Generated_Image_jo1jgdjo1jgdjo1j.jpg?v=1788440238",
    "alt": "LED strip reel, USB cable, clip sensor and a black box labelled immersion TV backlight",
}
DOLL = {
    "id": "gid://shopify/Product/16492629852509",
    "title": "Volas  Soothing Patting Doll Pillow",
    "handle": "vostara-soothing-patting-doll-pillow",
    "url": "https://www.volas.net/products/vostara-soothing-patting-doll-pillow",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0038_Vostara_Soothing_Patting_Doll_Pillow.jpg?v=1788440168",
    "alt": "Cream seal plush with grey flippers and a wrap-around arm",
}
STOOL = {
    "id": "gid://shopify/Product/16492630212957",
    "title": "Volas Portable Adjustable Telescopic Folding Stool",
    "handle": "medieval-style-rabbit-family-figurine",
    "url": "https://www.volas.net/products/medieval-style-rabbit-family-figurine",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0014_281d1cfbc36899fdd93f70c019a10f4d.jpg?v=1788454099",
    "alt": "Cream telescopic folding stool with a black carry strap",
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

p = NAIL
arts.append(a(p, 4, "What 66 LED Beads Means on the Nail Lamp",
    "what-66-led-nail-lamp-means", "66 LED nail lamp",
    "The listing says 66 high-intensity LED light beads. It does not publish a wattage or a bead map.",
    ["66 LED nail lamp", "LED bead lamp", "Volas nail lamp", "Electrics", "listed LEDs", "buying guide", "default variant", "gel lamp", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes 66 high-intensity LED light beads.</p>
<p>66 is the count on the page. No wattage or a diagram of where the beads sit is published. The first photo shows lights under the rim of a pink dome.</p>
<p>See the {L(p, "Volas nail lamp details")}.</p>"""))

arts.append(a(p, 5, "Automatic Timer Controls on the Volas Nail Lamp",
    "automatic-timer-led-nail-lamp", "nail lamp automatic timer",
    "The listing says convenient automatic timer controls. Seconds for each timer are not published.",
    ["nail lamp timer", "automatic gel lamp", "Volas nail lamp", "Electrics", "listed timer", "buying guide", "default variant", "LED lamp", "how-to", "product guide"],
    f"""<p>The {L(p)} listing says convenient automatic timer controls.</p>
<p>The page does not name 30, 60 or 90 seconds. The first photo has a digital display; this article will not invent the numbers on it. Use the timers any booklet describes.</p>
<p>Read the {L(p, "Volas nail lamp listing")}.</p>"""))

arts.append(a(p, 6, "Red-Light Wording on the Volas Nail Lamp",
    "nail-lamp-red-light-wording", "red light nail lamp listing",
    "Gentle red-light comfort technology is listing copy, not a skin or nail result.",
    ["red light nail lamp", "comfort listing", "Volas nail lamp", "Electrics", "honest listing", "buying guide", "default variant", "LED lamp", "gel polish", "product guide"],
    f"""<p>The {L(p)} listing includes gentle red-light comfort technology.</p>
<p>Comfort is listing copy. This article will not claim a skin, pain or healing result. The first photo shows white-looking lights under the rim, not a red glow.</p>
<p>Open the {L(p, "Volas nail lamp page")}.</p>"""))

arts.append(a(p, 7, "Gel Polish Curing on the Nail Lamp Listing",
    "led-nail-lamp-gel-polish-curing", "gel polish LED nail lamp",
    "The listing says professional-grade gel polish curing. It does not name gel brands or a cure time.",
    ["gel polish lamp", "LED curing lamp", "Volas nail lamp", "Electrics", "listed curing", "buying guide", "default variant", "professional-grade listing", "66 LEDs", "product guide"],
    f"""<p>The {L(p)} listing says professional-grade gel polish curing.</p>
<p>Professional-grade is listing copy. No gel name or a seconds-to-cure figure is published. Follow the gel you already use and any in-box card.</p>
<p>See the {L(p, "Volas nail lamp")}.</p>"""))

arts.append(a(p, 8, "What the Nail Lamp Listing Does Not Specify",
    "what-led-nail-lamp-listing-omits", "LED nail lamp specifications",
    "No wattage, timer in seconds, inner width or a gel brand list is published.",
    ["nail lamp specifications", "missing lamp watts", "Volas nail lamp", "Electrics", "buying checklist", "honest listing", "default variant", "66 LEDs", "timer listing", "product guide"],
    f"""<p>The {L(p)} page does not list watts, timer seconds, the opening width or gel names.</p>
<p>It does list rapid LED drying, 66 beads, automatic timers and red-light comfort wording. Shop those facts plus the pink dome photo.</p>
<p>Read the {L(p, "Volas nail lamp details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas LED Nail Lamp",
    "how-to-use-led-nail-lamp", "how to use an LED nail lamp",
    "Place a hand in the listed dome, pick a timer and keep fingers still. Cure times are not published.",
    ["how to use nail lamp", "cure gel at home", "Volas nail lamp", "Electrics", "how-to", "default variant", "timer lamp", "buying guide", "pink dome", "product guide"],
    f"""<p>The {L(p)} is listed as an LED drying lamp with automatic timers. One default variant is listed.</p>
<p>Apply gel as that bottle directs, rest the hand in the dome and start a timer from any booklet. Do not stare into the lights. Unplug it when you finish if a card says so.</p>
<p>Open the {L(p, "Volas nail lamp")}.</p>"""))

arts.append(a(p, 10, "Rapid Drying Wording on the Nail Lamp",
    "rapid-drying-led-nail-lamp-wording", "rapid LED nail drying",
    "Rapid LED-powered nail drying is listing copy, not a timed lab result.",
    ["rapid drying listing", "LED nail drying", "Volas nail lamp", "Electrics", "honest listing", "buying guide", "default variant", "gel lamp", "66 beads", "product guide"],
    f"""<p>The {L(p)} listing says rapid LED-powered nail drying.</p>
<p>Rapid is a merchant word. The page does not publish seconds to a dry nail. Use the listed timers and the gel instructions you already have.</p>
<p>See the {L(p, "Volas nail lamp page")}.</p>"""))

p = BRUSH
arts.append(a(p, 1, "What the Electric Cleaning Brush Listing Says",
    "what-electric-cleaning-brush-listing-says", "wireless electric cleaning brush",
    "The listing says 10-in-1 cleaning, rotating scrubbing, cordless rechargeable use, an extendable handle and waterproof wet and dry use.",
    ["electric cleaning brush", "cordless scrubber", "Volas cleaning brush", "Electrics", "10-in-1 brush", "extendable handle", "buying guide", "default variant", "waterproof brush", "product guide"],
    f"""<p>The {L(p)} listing says versatile 10-in-1 cleaning for multiple surfaces, high-powered rotating scrubbing, cordless rechargeable handling, an extendable handle and a waterproof design for wet and dry use. It is in Electrics.</p>
<p>The Shopify title also says voice prompt. That phrase is not in the description. The first photo is a white handheld brush, two pole versions and a row of heads.</p>
<p>See the {L(p, "Volas cleaning brush page")}.</p>"""))

arts.append(a(p, 2, "What the Cleaning Brush Photos Show",
    "what-electric-cleaning-brush-photos-show", "electric scrubber product photo",
    "The first photo is a handheld brush, two pole versions, a display that reads 100 and a column of heads.",
    ["cleaning brush photo", "what the scrubber looks like", "Volas cleaning brush", "Electrics", "brush heads", "buying visual", "default variant", "extendable pole", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a short white handle with a round brush, two longer poles and many spare heads.</p>
<p>A callout display reads 100. This article will not invent that figure as a battery percent. There is one default variant. Count heads on the page, not from this still.</p>
<p>Look at the {L(p, "Volas brush images")}.</p>"""))

arts.append(a(p, 3, "What 10-in-1 Means on This Cleaning Brush",
    "what-10-in-1-cleaning-brush-means", "10-in-1 electric cleaning brush",
    "The listing says versatile 10-in-1 cleaning. It does not name the ten jobs or the ten heads.",
    ["10-in-1 cleaning brush", "multi-head scrubber", "Volas cleaning brush", "Electrics", "listed kit", "buying guide", "default variant", "rotating brush", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes versatile 10-in-1 cleaning for multiple surfaces.</p>
<p>10-in-1 is the line on the page. It does not list ten tasks. The photo shows several heads; this article will not count them as ten.</p>
<p>Read the {L(p, "Volas brush listing")}.</p>"""))

arts.append(a(p, 4, "Rotating Scrubbing on the Volas Brush",
    "rotating-electric-cleaning-brush", "rotating electric scrubber",
    "The listing says high-powered rotating scrubbing action. Revolutions per minute are not published.",
    ["rotating scrubber", "powered cleaning brush", "Volas cleaning brush", "Electrics", "listed rotation", "buying guide", "default variant", "cordless brush", "how-to", "product guide"],
    f"""<p>The {L(p)} listing says high-powered rotating scrubbing action.</p>
<p>High-powered is listing copy. No RPM or a torque figure is published. Keep hair and loose cloth away from a spinning head.</p>
<p>Open the {L(p, "Volas cleaning brush")}.</p>"""))

arts.append(a(p, 5, "Cordless Rechargeable Use on the Cleaning Brush",
    "cordless-rechargeable-cleaning-brush", "cordless rechargeable scrubber",
    "The listing says cordless rechargeable for easy handling. Charge time is not published.",
    ["cordless cleaning brush", "rechargeable scrubber", "Volas cleaning brush", "Electrics", "listed battery", "buying guide", "default variant", "wireless brush", "Electrics kit", "product guide"],
    f"""<p>The {L(p)} listing includes cordless rechargeable for easy handling.</p>
<p>The page does not name a charge cable or minutes to a full charge. Use the lead in the box. The photo display is not a published runtime.</p>
<p>See the {L(p, "Volas brush details")}.</p>"""))

arts.append(a(p, 6, "The Extendable Handle on the Cleaning Brush",
    "extendable-handle-cleaning-brush", "extendable electric cleaning brush",
    "The listing says an extendable handle for flexible reach. Open and closed lengths are not published.",
    ["extendable cleaning brush", "long handle scrubber", "Volas cleaning brush", "Electrics", "listed handle", "buying guide", "default variant", "floor brush", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes an extendable handle for flexible reach.</p>
<p>The first photo shows two metal poles. No centimetre length is published. Fit the pole as any booklet describes before you clean a floor or a wall.</p>
<p>Read the {L(p, "Volas brush page")}.</p>"""))

arts.append(a(p, 7, "Waterproof Wet and Dry Use on the Brush",
    "waterproof-electric-cleaning-brush", "waterproof electric scrubber",
    "The listing says a waterproof design for wet and dry use. An IP rating is not published.",
    ["waterproof cleaning brush", "wet and dry scrubber", "Volas cleaning brush", "Electrics", "listed waterproof", "buying guide", "default variant", "bathroom brush", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says a waterproof design for wet and dry use.</p>
<p>Waterproof is listing copy, not an IP score. Keep the charge port dry unless a booklet says it can sit in a shower. Do not charge it wet.</p>
<p>Open the {L(p, "Volas cleaning brush listing")}.</p>"""))

arts.append(a(p, 8, "Who the Electric Cleaning Brush Is For",
    "who-the-electric-cleaning-brush-is-for", "who an electric cleaning brush is for",
    "It may suit someone who wants the listed cordless kit and can accept a missing charge time.",
    ["who needs a scrubber", "Volas cleaning brush", "Electrics", "buying guide", "10-in-1", "default variant", "honest listing", "extendable pole", "cordless brush", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed rotating kit and the photo heads look useful.</p>
<p>It is a weaker fit if you need a published charge time, an IP rating or a voice-prompt script. Voice prompt is in the title, not the description.</p>
<p>See the {L(p, "Volas brush")} in Electrics.</p>"""))

arts.append(a(p, 9, "What the Cleaning Brush Listing Does Not Specify",
    "what-cleaning-brush-listing-omits", "electric cleaning brush specifications",
    "No charge minutes, RPM, pole length, IP rating or a named head list is published.",
    ["cleaning brush specifications", "missing scrubber details", "Volas cleaning brush", "Electrics", "buying checklist", "honest listing", "default variant", "10-in-1", "cordless", "product guide"],
    f"""<p>The {L(p)} page does not list charge minutes, RPM, centimetres, an IP mark or the ten jobs.</p>
<p>It does list 10-in-1 cleaning, rotation, cordless charging, an extendable handle and wet-and-dry wording. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas brush details")}.</p>"""))

arts.append(a(p, 10, "Voice Prompt in the Cleaning Brush Title",
    "cleaning-brush-voice-prompt-title", "electric brush voice prompt",
    "Voice prompt is in the Shopify title. The description does not mention a voice feature.",
    ["voice prompt brush", "title versus listing", "Volas cleaning brush", "Electrics", "honest listing", "buying guide", "default variant", "cordless scrubber", "listed title", "product guide"],
    f"""<p>The {L(p)} title includes voice prompt. The written description does not.</p>
<p>The first photo has a small display, not a speaker grille you can read. Do not shop a spoken guide unless a booklet or a later image shows it.</p>
<p>Open the {L(p, "Volas cleaning brush page")}.</p>"""))

p = HAIR
arts.append(a(p, 1, "What the Hair-Washing Brush Listing Says",
    "what-hair-washing-brush-listing-says", "silicone hair washing brush",
    "The listing says a relaxing scalp massage, flexible silicone bristles, shampoo-time cleansing and a non-slip handle.",
    ["hair washing brush", "silicone scalp brush", "Volas shampoo brush", "Best sellers", "non-slip handle", "buying guide", "default variant", "shampoo comb", "listed bristles", "product guide"],
    f"""<p>The {L(p)} listing says a relaxing scalp massage experience, flexible and gentle silicone bristles, thorough scalp cleansing during shampooing, a comfortable ergonomic non-slip handle and use for every hair type. It is in Best sellers.</p>
<p>Relaxing is listing copy. The first photo is three round brushes in yellow, beige and dark green.</p>
<p>See the {L(p, "Volas shampoo brush page")}.</p>"""))

arts.append(a(p, 2, "What the Hair-Washing Brush Photos Show",
    "what-hair-washing-brush-photos-show", "scalp brush product photo",
    "The first photo is three round silicone brushes. The page lists one default variant, not those colours.",
    ["shampoo brush photo", "what the brush looks like", "Volas shampoo brush", "Best sellers", "three brushes in photo", "buying visual", "default variant", "silicone bristles", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows three handheld round brushes with short pins: yellow, beige and dark green.</p>
<p>The page lists a default title only. This article will not invent a colour picker. Use the photo for shape, not a published three-pack.</p>
<p>Look at the {L(p, "Volas brush images")}.</p>"""))

arts.append(a(p, 3, "Silicone Bristles on the Volas Shampoo Brush",
    "silicone-bristles-hair-washing-brush", "silicone bristle shampoo brush",
    "The listing says flexible and gentle silicone bristles. It does not name a silicone grade.",
    ["silicone shampoo brush", "flexible bristles", "Volas shampoo brush", "Best sellers", "listed material", "buying guide", "default variant", "scalp brush", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes flexible and gentle silicone bristles.</p>
<p>Gentle is listing copy. No hardness rating is published. The photo pins look short and dense. Rinse them after each wash.</p>
<p>Read the {L(p, "Volas shampoo brush listing")}.</p>"""))

arts.append(a(p, 4, "Scalp Massage Wording on This Brush",
    "hair-washing-brush-scalp-massage-wording", "scalp massage shampoo brush",
    "Relaxing scalp massage experience is listing copy, not a treatment or hair-growth result.",
    ["scalp massage listing", "shampoo brush wording", "Volas shampoo brush", "Best sellers", "honest listing", "buying guide", "default variant", "silicone brush", "not a treatment", "product guide"],
    f"""<p>The {L(p)} listing says a relaxing scalp massage experience.</p>
<p>Those words are merchant copy. This article will not claim thicker hair or a scalp diagnosis. Use light pressure in the shower.</p>
<p>Open the {L(p, "Volas brush page")}.</p>"""))

arts.append(a(p, 5, "Using the Brush While You Shampoo",
    "hair-washing-brush-during-shampooing", "shampoo brush for scalp cleansing",
    "The listing says thorough scalp cleansing during shampooing. It does not name a shampoo.",
    ["shampoo time brush", "scalp cleansing brush", "Volas shampoo brush", "Best sellers", "listed use", "buying guide", "default variant", "how-to", "silicone", "product guide"],
    f"""<p>The {L(p)} listing includes thorough scalp cleansing during shampooing.</p>
<p>Thorough is listing copy. Wet the hair, add the shampoo you already use and move the brush in small circles. The page does not give a time per wash.</p>
<p>See the {L(p, "Volas shampoo brush")}.</p>"""))

arts.append(a(p, 6, "The Non-Slip Handle on the Shampoo Brush",
    "hair-washing-brush-non-slip-handle", "non-slip shampoo brush handle",
    "The listing says a comfortable ergonomic non-slip handle. No grip material name is published.",
    ["non-slip shampoo brush", "ergonomic scalp brush", "Volas shampoo brush", "Best sellers", "listed handle", "buying guide", "default variant", "shower brush", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a comfortable ergonomic non-slip handle.</p>
<p>The first photo shows a wide flat handle on each brush. Non-slip is listing copy. Wet hands can still drop a brush; hold it over the shower tray.</p>
<p>Read the {L(p, "Volas brush details")}.</p>"""))

arts.append(a(p, 7, "Every Hair Type Wording on the Brush",
    "hair-washing-brush-every-hair-type", "shampoo brush for every hair type",
    "Ideal for every hair type is listing copy. The page does not name curl patterns or lengths.",
    ["every hair type listing", "shampoo brush wording", "Volas shampoo brush", "Best sellers", "honest listing", "buying guide", "default variant", "silicone scalp", "Best sellers brush", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for every hair type.</p>
<p>That is merchant copy. No curl, length or density list is published. Try it on wet hair and stop if the pins feel too firm.</p>
<p>Open the {L(p, "Volas shampoo brush listing")}.</p>"""))

arts.append(a(p, 8, "Who the Hair-Washing Brush Is For",
    "who-the-hair-washing-brush-is-for", "who a shampoo scalp brush is for",
    "It may suit someone who wants a listed silicone shampoo brush and can accept a missing colour option.",
    ["who needs a shampoo brush", "Volas shampoo brush", "Best sellers", "buying guide", "silicone brush", "default variant", "honest listing", "scalp brush", "shower tool", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed silicone brush and the round photo shape looks usable.</p>
<p>It is a weaker fit if you need a published colour picker, a pin length or a hair-growth claim. The page lists a default title only.</p>
<p>See the {L(p, "Volas brush")} in Best sellers.</p>"""))

arts.append(a(p, 9, "What the Shampoo Brush Listing Does Not Specify",
    "what-hair-washing-brush-listing-omits", "shampoo brush specifications",
    "No colour option, pin length, diameter or a dishwasher mark is published.",
    ["shampoo brush specifications", "missing brush size", "Volas shampoo brush", "Best sellers", "buying checklist", "honest listing", "default variant", "silicone", "scalp brush", "product guide"],
    f"""<p>The {L(p)} page does not list a colour option, pin length, width or a dishwasher icon.</p>
<p>It does list silicone bristles, shampoo-time use, a non-slip handle and every-hair-type wording. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas brush details")}.</p>"""))

arts.append(a(p, 10, "How to Use the Volas Shampoo Brush",
    "how-to-use-hair-washing-brush", "how to use a silicone shampoo brush",
    "Wet the hair, add shampoo and move the listed silicone brush in small circles. Dry it after.",
    ["how to use shampoo brush", "wash hair with scalp brush", "Volas shampoo brush", "Best sellers", "how-to", "default variant", "silicone", "buying guide", "shower", "product guide"],
    f"""<p>The {L(p)} is listed for shampooing. One default variant is listed.</p>
<p>Wet the hair, add shampoo, hold the handle and move the pins over the scalp. Rinse the brush and leave it to dry. Keep it away from eyes.</p>
<p>Open the {L(p, "Volas shampoo brush")}.</p>"""))

p = TV
arts.append(a(p, 1, "What the Cinema TV Backlight Listing Says",
    "what-tv-backlight-listing-says", "cinema immersion TV backlight",
    "The listing says a cinematic space, ambiance without permanent changes, action beyond the screen and use for movie lovers and gamers.",
    ["TV backlight", "cinema LED strip", "Volas TV light", "New Arrivals", "Electrics", "bias lighting", "buying guide", "LED reel", "listed ambiance", "product guide"],
    f"""<p>The {L(p)} listing says it can transform a basic room into a cinematic space, create ambiance without permanent changes, bring the action to life beyond the screen, and is designed for movie lovers, gamers and entertainment enthusiasts. It is in New Arrivals and Electrics.</p>
<p>Cinematic is listing copy. The first photo is a rainbow LED reel, a USB cable, a clip sensor and a black box.</p>
<p>See the {L(p, "Volas TV backlight page")}.</p>"""))

arts.append(a(p, 2, "What the TV Backlight Photos Show",
    "what-tv-backlight-photos-show", "TV LED strip product photo",
    "The first photo is an LED reel, a USB lead, a clip-on sensor and a box labelled immersion TV backlight.",
    ["TV backlight photo", "what the strip looks like", "Volas TV light", "New Arrivals", "LED reel", "buying visual", "USB strip", "Electrics", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a coiled colour strip, a USB plug, an inline switch, a small camera on a clip and a black retail box.</p>
<p>That matches a TV edge light with a sensor. The still does not show the strip on a television. Judge length from the Size options, not this reel.</p>
<p>Look at the {L(p, "Volas backlight images")}.</p>"""))

arts.append(a(p, 3, "TV Backlight Lengths from 3 to 7 Metres",
    "tv-backlight-length-options", "TV backlight 3 to 7 metres",
    "Size options are 3 Metres, 3.8 Metres, 5 Metres, 6 Metres and 7 Metres. Measure the TV before you pick.",
    ["TV backlight length", "LED strip metres", "Volas TV light", "New Arrivals", "3 metres", "7 metres", "buying guide", "Size option", "Electrics", "product guide"],
    f"""<p>The {L(p)} Size option lists 3 Metres, 3.8 Metres, 5 Metres, 6 Metres and 7 Metres.</p>
<p>Those are the published lengths. The page does not map a length to a screen size. Measure the back edge of the TV, then pick the Size on the page.</p>
<p>Read the {L(p, "Volas backlight listing")}.</p>"""))

arts.append(a(p, 4, "UK, EU and US Plugs on the TV Backlight",
    "tv-backlight-uk-eu-us-plug", "TV backlight UK plug",
    "The Plug option lists US, UK and EU. The primary market here is the United Kingdom.",
    ["TV backlight UK plug", "LED strip plug", "Volas TV light", "New Arrivals", "UK plug", "EU plug", "buying guide", "Plug option", "Electrics", "product guide"],
    f"""<p>The {L(p)} Plug option lists US, UK and EU.</p>
<p>If you are ordering for the United Kingdom, choose UK on the page. The first photo shows a USB plug on the strip. This article will not invent a wall-adapter wattage.</p>
<p>Open the {L(p, "Volas TV backlight")}.</p>"""))

arts.append(a(p, 5, "Red, Blue and Black on the TV Backlight",
    "tv-backlight-red-blue-black", "TV backlight colour options",
    "The Color option lists Red, Blue and Black. The first photo reel is multicolour LEDs.",
    ["TV backlight Color", "Red Blue Black strip", "Volas TV light", "New Arrivals", "listed Color", "buying guide", "LED reel", "Electrics", "honest photo", "product guide"],
    f"""<p>The {L(p)} Color option lists Red, Blue and Black.</p>
<p>Those are the names as stored on the page. The first photo reel shows mixed LED colours. Check the other images for whether Color is the strip channel, the cable or the box.</p>
<p>See the {L(p, "Volas backlight options")}.</p>"""))

arts.append(a(p, 6, "No Permanent Changes on the Backlight Listing",
    "tv-backlight-no-permanent-changes", "TV backlight without drilling",
    "The listing says create ambiance without making permanent changes. Fixing method is not named.",
    ["removable TV backlight", "no permanent changes", "Volas TV light", "New Arrivals", "listed install", "buying guide", "Electrics", "LED strip", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says create ambiance without making permanent changes.</p>
<p>Ambiance is listing copy. The page does not name tape, clips or a drill-free kit beyond that line. Follow any in-box card and keep cables off heat vents.</p>
<p>Read the {L(p, "Volas backlight page")}.</p>"""))

arts.append(a(p, 7, "Movie and Gaming Wording on the TV Light",
    "tv-backlight-for-movies-and-games", "TV backlight for gamers",
    "Designed for movie lovers, gamers and entertainment enthusiasts is listing copy, not a picture-quality result.",
    ["gaming TV backlight", "movie LED strip", "Volas TV light", "New Arrivals", "listed audience", "buying guide", "Electrics", "cinema listing", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says it is designed for movie lovers, gamers and entertainment enthusiasts.</p>
<p>Those are audience words. This article will not claim a better picture or a faster game. Use the light as room lighting behind the TV.</p>
<p>Open the {L(p, "Volas TV backlight listing")}.</p>"""))

arts.append(a(p, 8, "Who the Volas TV Backlight Is For",
    "who-the-tv-backlight-is-for", "who a cinema TV backlight is for",
    "It may suit someone who can pick a listed length and plug and can accept a short description.",
    ["who needs TV backlight", "Volas TV light", "New Arrivals", "buying guide", "UK plug", "Size option", "Electrics", "honest listing", "LED strip", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a listed LED strip and the photo kit looks complete enough.</p>
<p>It is a weaker fit if you need a published screen-size chart or a named tape type. Measure first, then pick Size, Plug and Color.</p>
<p>See the {L(p, "Volas backlight")} in Electrics.</p>"""))

arts.append(a(p, 9, "What the TV Backlight Listing Does Not Specify",
    "what-tv-backlight-listing-omits", "TV backlight specifications",
    "No screen-size chart, LED count, wattage or tape type is published.",
    ["TV backlight specifications", "missing LED details", "Volas TV light", "New Arrivals", "buying checklist", "honest listing", "Electrics", "Size option", "USB strip", "product guide"],
    f"""<p>The {L(p)} page does not list a screen size, an LED count, watts or a tape name.</p>
<p>It does list Size from 3 to 7 Metres, Plug as US, UK and EU, and Color as Red, Blue and Black. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas backlight details")}.</p>"""))

arts.append(a(p, 10, "How to Choose a Volas TV Backlight Length",
    "how-to-choose-tv-backlight-length", "choose TV backlight length",
    "Measure the back edge of the TV, then pick 3, 3.8, 5, 6 or 7 Metres on the Size option.",
    ["choose TV strip length", "measure for backlight", "Volas TV light", "New Arrivals", "how-to", "3.8 metres", "Electrics", "buying guide", "Size option", "product guide"],
    f"""<p>The {L(p)} Size list is 3, 3.8, 5, 6 and 7 Metres.</p>
<p>Measure around the back of the set, leave a little slack for corners and pick the next Size that fits. The page does not say one length is for a 55-inch TV.</p>
<p>Open the {L(p, "Volas TV backlight")}.</p>"""))

p = DOLL
arts.append(a(p, 1, "What the Patting Doll Pillow Listing Says",
    "what-patting-doll-pillow-listing-says", "soothing patting doll pillow",
    "The listing says a cute cuddly companion, ultra-soft comfort, side-sleeping support, a calming design and gift or décor use.",
    ["patting doll pillow", "seal plush pillow", "Volas doll pillow", "New Arrivals", "Best sellers", "side sleeping", "buying guide", "Side option", "listed comfort", "product guide"],
    f"""<p>The {L(p)} listing says a cute and cuddly companion, ultra-soft and huggable comfort, comfortable side-sleeping support, a calming and stress-relieving design, and use as a gift and room decoration. It is in New Arrivals and Best sellers.</p>
<p>The title says patting. The description does not describe a motor or a patting action. The first photo is a cream seal plush with grey flippers.</p>
<p>See the {L(p, "Volas doll pillow page")}.</p>"""))

arts.append(a(p, 2, "What the Doll Pillow Photo Shows",
    "what-patting-doll-pillow-photos-show", "seal plush pillow photo",
    "The first photo is a cream seal plush with grey flippers and one arm wrapped around the body.",
    ["doll pillow photo", "what the plush looks like", "Volas doll pillow", "New Arrivals", "seal cushion", "buying visual", "Side option", "Best sellers", "honest photo", "product guide"],
    f"""<p>The first {L(p)} photo shows a long cream seal with small eyes, whiskers and grey flippers. One flipper wraps the midsection.</p>
<p>That looks like a hug-style plush. A patting mechanism is not visible. The Sleeping position suitability option is Side.</p>
<p>Look at the {L(p, "Volas pillow images")}.</p>"""))

arts.append(a(p, 3, "Side-Sleeping Support on the Doll Pillow",
    "doll-pillow-side-sleeping-support", "side sleeping doll pillow",
    "The listing says comfortable side-sleeping support. The only option value is Side.",
    ["side sleeping pillow", "Side option plush", "Volas doll pillow", "New Arrivals", "listed support", "buying guide", "Best sellers", "seal pillow", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes comfortable side-sleeping support. The option Sleeping position suitability is Side.</p>
<p>Comfortable is listing copy. The page does not give a pillow height or a firmness score. This is not listed as a medical sleep pillow.</p>
<p>Read the {L(p, "Volas pillow listing")}.</p>"""))

arts.append(a(p, 4, "Ultra-Soft Wording on the Volas Plush",
    "ultra-soft-patting-doll-pillow", "ultra soft doll pillow",
    "The listing says ultra-soft and huggable comfort. No fabric name is published.",
    ["ultra-soft plush", "huggable doll pillow", "Volas doll pillow", "New Arrivals", "listed fabric", "buying guide", "Best sellers", "Side option", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes ultra-soft and huggable comfort.</p>
<p>Ultra-soft is listing copy. The page does not name the pile or a filling. The first photo looks like a short-pile plush. Check any care label in the box.</p>
<p>Open the {L(p, "Volas doll pillow")}.</p>"""))

arts.append(a(p, 5, "Calming Wording on the Doll Pillow",
    "patting-doll-pillow-calming-wording", "calming plush pillow listing",
    "Calming and stress-relieving design is listing copy, not a measured stress result.",
    ["calming pillow listing", "stress-relieving wording", "Volas doll pillow", "New Arrivals", "honest listing", "buying guide", "Best sellers", "plush gift", "not a treatment", "product guide"],
    f"""<p>The {L(p)} listing says a calming and stress-relieving design.</p>
<p>Those words are merchant copy. This article will not claim better sleep or lower stress. Use it as a cuddly pillow if the size suits you.</p>
<p>See the {L(p, "Volas pillow details")}.</p>"""))

arts.append(a(p, 6, "Gift and Décor Use on the Pillow Listing",
    "patting-doll-pillow-gift-and-decor", "seal plush gift pillow",
    "The listing says it is a perfect gift and room decoration. Occasion names are not published.",
    ["plush gift pillow", "room decoration plush", "Volas doll pillow", "New Arrivals", "listed gift", "buying guide", "Best sellers", "seal cushion", "Side option", "product guide"],
    f"""<p>The {L(p)} listing says it is a perfect gift and room decoration.</p>
<p>Perfect is listing copy. The first photo is a seal-shaped plush. No wrapping size is published.</p>
<p>Read the {L(p, "Volas doll pillow page")}.</p>"""))

arts.append(a(p, 7, "Who the Doll Pillow Is For",
    "who-the-patting-doll-pillow-is-for", "who a patting doll pillow is for",
    "It may suit someone who wants the listed side-sleep plush and can accept a missing patting mechanism.",
    ["who needs a doll pillow", "Volas doll pillow", "New Arrivals", "buying guide", "Best sellers", "Side option", "honest listing", "seal plush", "side sleeping", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a listed cuddly pillow and the seal photo looks right.</p>
<p>It is a weaker fit if you need a published motorised pat or a size in centimetres. Patting is in the title, not in the description.</p>
<p>Open the {L(p, "Volas pillow")} in Best sellers.</p>"""))

arts.append(a(p, 8, "What the Doll Pillow Listing Does Not Specify",
    "what-patting-doll-pillow-listing-omits", "doll pillow specifications",
    "No length, filling, fabric name or a patting motor is published.",
    ["doll pillow specifications", "missing plush size", "Volas doll pillow", "New Arrivals", "buying checklist", "honest listing", "Best sellers", "Side option", "seal pillow", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, a filling, a fabric name or a patting motor.</p>
<p>It does list a cuddly companion, ultra-soft comfort, side-sleeping support and gift use. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas pillow details")}.</p>"""))

arts.append(a(p, 9, "Patting in the Title Versus the Listing",
    "patting-in-doll-pillow-title", "patting doll pillow title",
    "The Shopify title says patting. The description does not describe a patting action.",
    ["patting title", "title versus listing", "Volas doll pillow", "New Arrivals", "honest listing", "buying guide", "Best sellers", "seal plush", "Side option", "product guide"],
    f"""<p>The {L(p)} title includes patting. The written listing does not describe a tap, a motor or a sound.</p>
<p>The first photo is a still plush. Do not shop a moving pat unless a later image or a booklet shows it.</p>
<p>Read the {L(p, "Volas doll pillow listing")}.</p>"""))

arts.append(a(p, 10, "Using the Volas Doll Pillow Day to Day",
    "using-patting-doll-pillow-day-to-day", "how to use a doll pillow",
    "Use it as the listed side-sleeping plush. Care and fill details are not published.",
    ["how to use doll pillow", "side sleep plush", "Volas doll pillow", "New Arrivals", "how-to", "Best sellers", "Side option", "buying guide", "seal cushion", "product guide"],
    f"""<p>The {L(p)} is listed for side-sleeping support. The option value is Side.</p>
<p>Place it where you already sleep on your side. Follow any care label in the box. The page does not say it is machine washable.</p>
<p>Open the {L(p, "Volas doll pillow")}.</p>"""))

p = STOOL
arts.append(a(p, 1, "What the Folding Stool Listing Says",
    "what-folding-stool-listing-says", "portable telescopic folding stool",
    "The listing says portable and lightweight, adjustable telescopic height, sturdy construction, indoor and outdoor use and foldable storage.",
    ["folding stool", "telescopic stool", "Volas stool", "portable stool", "adjustable height", "buying guide", "default variant", "foldable seat", "listed sturdy", "product guide"],
    f"""<p>The {L(p)} listing says a portable and lightweight design, adjustable telescopic height, strong and sturdy construction, indoor and outdoor activities and space-saving foldable storage.</p>
<p>The page URL handle is medieval-style-rabbit-family-figurine. That handle does not describe this stool. Shop the title, the listing lines and the photo.</p>
<p>See the {L(p, "Volas folding stool page")}.</p>"""))

arts.append(a(p, 2, "What the Folding Stool Photo Shows",
    "what-folding-stool-photos-show", "telescopic stool product photo",
    "The first photo is a cream telescopic stool with a round seat and a black carry strap.",
    ["folding stool photo", "what the stool looks like", "Volas stool", "telescopic seat", "buying visual", "default variant", "carry strap", "honest photo", "portable stool", "product guide"],
    f"""<p>The first {L(p)} photo shows a cream round seat, a stacked lattice column and a black strap on the rim.</p>
<p>That matches a telescopic folding stool. There is one default variant. The URL handle still reads like a figurine; the picture is the stool.</p>
<p>Look at the {L(p, "Volas stool images")}.</p>"""))

arts.append(a(p, 3, "Who the Volas Folding Stool Is For",
    "who-the-folding-stool-is-for", "who a portable folding stool is for",
    "It may suit someone who wants the listed telescopic stool and can accept a missing height range.",
    ["who needs a folding stool", "Volas stool", "buying guide", "portable seat", "default variant", "honest listing", "telescopic", "indoor outdoor", "foldable", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed portable stool and the cream photo looks stable enough.</p>
<p>It is a weaker fit if you need a published height in centimetres or a weight limit. Those are not on the page. Strong and sturdy is listing copy.</p>
<p>Open the {L(p, "Volas folding stool")}.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-led-nail-lamp-listing-says",
    "what-led-nail-lamp-photos-show",
    "who-the-led-nail-lamp-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("neakasa", "sun x", "debeidei", "poseeword", "needoh", "schylling")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, word

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next7-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-007-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [
        {"handle": "clearvision™-glass-oil-film-remove", "reason": "First image is third-party branded packaging. Do not name that brand."},
        {"handle": "retinol-seruretinol-serumm", "reason": "First image is third-party branded serum packaging. Do not name that brand."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
