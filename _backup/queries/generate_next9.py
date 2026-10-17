import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "NEXT-009"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next9")
OUT.mkdir(parents=True, exist_ok=True)

JEWEL = {
    "id": "gid://shopify/Product/16492630966621",
    "title": "Volas Portable Dual Layer Jewelry Storage Box",
    "handle": "portable-dual-layer-jewelry-storage-box",
    "url": "https://www.volas.net/products/portable-dual-layer-jewelry-storage-box",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0013_Gemini_Generated_Image_7rpisl7rpisl7rpi.jpg?v=1788439103",
    "alt": "Open black jewellery case with a cream lining, earring holes and ring slots",
}
COAT = {
    "id": "gid://shopify/Product/16492631064925",
    "title": "Volas Girls Faux Fur Hooded Coat",
    "handle": "girls-faux-fur-hooded-coat",
    "url": "https://www.volas.net/products/girls-faux-fur-hooded-coat",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0064_Vostara_Girls_Faux_Fur_Hooded_Coat.jpg?v=1788439011",
    "alt": "Purple faux-fur toddler coat with a cream bunny-ear hood",
}
JELLY = {
    "id": "gid://shopify/Product/16492631392605",
    "title": "Volas Remote Control Color Changing Jellyfish USB Night Light",
    "handle": "remote-control-color-changing-jellyfish-usb-night-light",
    "url": "https://www.volas.net/products/remote-control-color-changing-jellyfish-usb-night-light",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0044_Vostara_Remote_Control_Color_Changing_Jellyfish_USB_Night_Light.jpg?v=1788438857",
    "alt": "Tall clear cylinder lamp with jellyfish figures and a black base",
}
CHARGE = {
    "id": "gid://shopify/Product/16492631949661",
    "title": "Volas Universal 4-in-1 Wireless Fast Charger",
    "handle": "universal-4-in-1-wireless-fast-charger",
    "url": "https://www.volas.net/products/universal-4-in-1-wireless-fast-charger",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0005_ca43889c-7b98-44ae-aef1-1194c3789765.jpg?v=1788438514",
    "alt": "Black charging stand with a phone, a watch and a white earbud case",
}
STORE = {
    "id": "gid://shopify/Product/16492632047965",
    "title": "Volas Foldable Fabric Storage Box with Dividers",
    "handle": "foldable-fabric-storage-box-with-dividers",
    "url": "https://www.volas.net/products/foldable-fabric-storage-box-with-dividers",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000s_0013_44357d59-c922-483e-bcb2-e573b146aac0_800x800_5415bb69-2a33-42ca-ad7b-3490d4384312.jpg?v=1788454099",
    "alt": "Two stacked grey fabric boxes with lids and handles",
}
SOLAR = {
    "id": "gid://shopify/Product/16492632244573",
    "title": "Volas Solar Powered Outdoor Garden Hanging Light",
    "handle": "solar-powered-outdoor-garden-hanging-light",
    "url": "https://www.volas.net/products/solar-powered-outdoor-garden-hanging-light",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0039_Vostara_Solar_Powered_Outdoor_Garden_Hanging_Light.jpg?v=1788438318",
    "alt": "Copper hanging lantern with cut-out flowers and a thin handle",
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

p = JEWEL
arts.append(a(p, 4, "Double-Layer Storage on the Jewellery Box",
    "double-layer-jewelry-storage-box", "dual layer jewellery box",
    "The listing says a double-layer interior for added jewellery protection. How the layers split is not published.",
    ["double layer jewellery box", "dual layer case", "Volas jewellery box", "acessories", "listed layers", "buying guide", "default variant", "travel case", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a double-layer interior for added jewellery protection.</p>
<p>The first photo is one open tray. Check later images for the second layer. Protection is listing copy, not a crush-test score.</p>
<p>See the {L(p, "Volas jewellery box details")}.</p>"""))

arts.append(a(p, 5, "Travel Use on the Volas Jewellery Box",
    "travel-jewelry-storage-box", "portable travel jewellery box",
    "The listing says a compact design for easy travel and portability. Bag size is not published.",
    ["travel jewellery box", "portable jewellery case", "Volas jewellery box", "acessories", "listed travel", "buying guide", "default variant", "compact case", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes a compact design for easy travel and portability.</p>
<p>The first photo is a zip-around case. No centimetre size is published. Close the zip before you put it in a bag. Jewellery in the photo is styling.</p>
<p>Read the {L(p, "Volas box listing")}.</p>"""))

arts.append(a(p, 6, "Dust and Tarnish Wording on the Box",
    "jewelry-box-dust-and-tarnish-wording", "dust proof jewellery box listing",
    "Helps keep jewellery free from dust and tarnishing is listing copy, not a sealed vault.",
    ["tarnish listing", "dust-free jewellery box", "Volas jewellery box", "acessories", "honest listing", "buying guide", "default variant", "zip case", "listed protection", "product guide"],
    f"""<p>The {L(p)} listing says it helps keep jewellery free from dust and tarnishing.</p>
<p>Those words are merchant copy. Close the case when you are not using it. This article will not claim silver stays bright forever.</p>
<p>Open the {L(p, "Volas jewellery box page")}.</p>"""))

arts.append(a(p, 7, "Chic Everyday Look on the Jewellery Box",
    "chic-everyday-jewelry-box", "chic jewellery storage box",
    "Chic and refined look for everyday use is listing copy. Colour options are not published.",
    ["chic jewellery box", "everyday jewellery case", "Volas jewellery box", "acessories", "listed look", "buying guide", "default variant", "black case", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes a chic and refined look for everyday use.</p>
<p>Chic is listing copy. The first photo is a black case with a cream lining. There is one default variant, not a colour picker.</p>
<p>See the {L(p, "Volas box")} in acessories.</p>"""))

arts.append(a(p, 8, "What the Jewellery Box Listing Does Not Specify",
    "what-jewelry-box-listing-omits", "jewellery box specifications",
    "No centimetre size, slot count or a lock type is published.",
    ["jewellery box specifications", "missing case size", "Volas jewellery box", "acessories", "buying checklist", "honest listing", "default variant", "dual layer", "travel case", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, how many earrings fit or a lock name.</p>
<p>It does list organised storage, travel use, a double layer and dust-and-tarnish wording. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas box details")}.</p>"""))

arts.append(a(p, 9, "How to Pack the Volas Jewellery Box",
    "how-to-pack-jewelry-storage-box", "how to pack a jewellery box",
    "Use the listed slots for earrings and rings, then zip the case. A packing map is not published.",
    ["how to pack jewellery box", "fill jewellery case", "Volas jewellery box", "acessories", "how-to", "default variant", "buying guide", "earring holes", "travel", "product guide"],
    f"""<p>The {L(p)} is listed as organised jewellery storage. One default variant is listed.</p>
<p>Put earrings in the lid holes and rings on the rolls. Close the zip before you travel. The jewellery in the first photo is not included.</p>
<p>Open the {L(p, "Volas jewellery box")}.</p>"""))

arts.append(a(p, 10, "Organised Storage on the Jewellery Listing",
    "organized-jewelry-storage-listing", "organised jewellery storage box",
    "Sophisticated and neatly organised jewellery storage is listing copy for the slotted tray.",
    ["organised jewellery storage", "neat jewellery case", "Volas jewellery box", "acessories", "listed organisation", "buying guide", "default variant", "slotted tray", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says sophisticated and neatly organised jewellery storage.</p>
<p>Organised is listing copy for the holes and rolls in the photo. Count the slots on the images, not from an invented number here.</p>
<p>See the {L(p, "Volas box listing")}.</p>"""))

p = COAT
arts.append(a(p, 1, "What the Girls Faux Fur Coat Listing Says",
    "what-girls-faux-fur-coat-listing-says", "girls faux fur hooded coat",
    "The listing says plush comfort, a rabbit-ear hood, winter warmth and use for babies and growing toddlers.",
    ["girls faux fur coat", "bunny ear hood coat", "Volas kids coat", "Best sellers", "toddler coat", "buying guide", "Color option", "listed warmth", "rabbit ear hood", "product guide"],
    f"""<p>The {L(p)} listing says plush and snuggly comfort for little ones, a cute rabbit ear hooded design, cozy warmth for chilly winter days, charming finishing details, and use for babies and growing toddlers. It is in Best sellers.</p>
<p>The first photo is a purple coat with a cream bunny-ear hood. The Color option lists Purple, Pink, Red and White.</p>
<p>See the {L(p, "Volas coat page")}.</p>"""))

arts.append(a(p, 2, "What the Faux Fur Coat Photo Shows",
    "what-girls-faux-fur-coat-photos-show", "bunny ear coat product photo",
    "The first photo is a short purple coat with a cream lining, pom-poms and a bunny-ear hood.",
    ["coat photo", "what the coat looks like", "Volas kids coat", "Best sellers", "purple coat", "buying visual", "bunny hood", "honest photo", "Color Purple", "product guide"],
    f"""<p>The first {L(p)} photo shows a purple plush coat, a tied hood with two cream ears, sleeve cuffs and small pom-poms.</p>
<p>That matches the listed rabbit-ear hood. Use that photo for shape. Size is not on the page.</p>
<p>Look at the {L(p, "Volas coat images")}.</p>"""))

arts.append(a(p, 3, "Purple, Pink, Red and White Coat Colours",
    "girls-coat-color-options", "faux fur coat colour options",
    "The Color option lists Purple, Pink, Red and White. The first photo is purple.",
    ["coat Color options", "Purple Pink Red White", "Volas kids coat", "Best sellers", "listed Color", "buying guide", "bunny hood", "faux fur", "honest photo", "product guide"],
    f"""<p>The {L(p)} Color option lists Purple, Pink, Red and White.</p>
<p>Those are the names as stored. The first photo is Purple. Check the other images before you pick Pink, Red or White.</p>
<p>Read the {L(p, "Volas coat options")}.</p>"""))

arts.append(a(p, 4, "The Rabbit-Ear Hood on This Coat",
    "girls-coat-rabbit-ear-hood", "rabbit ear hooded coat",
    "The listing says a cute rabbit ear hooded design. The first photo shows two cream ears on the hood.",
    ["rabbit ear hood", "bunny hood coat", "Volas kids coat", "Best sellers", "listed hood", "buying guide", "Color option", "faux fur", "toddler coat", "product guide"],
    f"""<p>The {L(p)} listing includes a cute rabbit ear hooded design.</p>
<p>Cute is listing copy. The first photo ears look sewn to the hood. A chin tie is visible. This article will not invent a detachable hood.</p>
<p>Open the {L(p, "Volas coat listing")}.</p>"""))

arts.append(a(p, 5, "Girls Title Versus Babies and Toddlers",
    "girls-coat-babies-and-toddlers", "toddler faux fur coat",
    "The title says girls. The listing says babies and growing toddlers. No size chart is published.",
    ["toddler coat listing", "baby coat wording", "Volas kids coat", "Best sellers", "title versus listing", "buying guide", "honest listing", "Color option", "no size chart", "product guide"],
    f"""<p>The {L(p)} title says girls. The listing says it is ideal for babies and growing toddlers.</p>
<p>Shop both lines. No chest or age size is published. Measure the child and compare later photos, not an invented centimetre chart.</p>
<p>See the {L(p, "Volas coat details")}.</p>"""))

arts.append(a(p, 6, "Faux Fur and Plush Wording on the Coat",
    "girls-coat-faux-fur-wording", "faux fur toddler coat",
    "The title says faux fur. The listing says plush and snuggly comfort. No fibre name is published.",
    ["faux fur kids coat", "plush toddler coat", "Volas kids coat", "Best sellers", "listed fabric", "buying guide", "Color option", "honest listing", "bunny hood", "product guide"],
    f"""<p>The {L(p)} title says faux fur. The listing includes plush and snuggly comfort.</p>
<p>Snuggly is listing copy. No polyester name or a wash icon is published. Follow any care label in the box.</p>
<p>Read the {L(p, "Volas coat page")}.</p>"""))

arts.append(a(p, 7, "Winter Warmth Wording on the Coat",
    "girls-coat-winter-warmth-wording", "winter faux fur kids coat",
    "Cozy warmth for chilly winter days is listing copy, not a tog or a temperature rating.",
    ["winter kids coat", "warmth listing", "Volas kids coat", "Best sellers", "honest listing", "buying guide", "Color option", "faux fur", "toddler", "product guide"],
    f"""<p>The {L(p)} listing says cozy warmth for chilly winter days.</p>
<p>Cozy is listing copy. The page does not give a temperature or a lining weight. Use it as a short outdoor coat over other layers if you need more warmth.</p>
<p>Open the {L(p, "Volas coat")} in Best sellers.</p>"""))

arts.append(a(p, 8, "Who the Faux Fur Coat Is For",
    "who-the-girls-faux-fur-coat-is-for", "who a bunny ear coat is for",
    "It may suit a carer who wants the listed rabbit-ear coat and can accept a missing size chart.",
    ["who needs a toddler coat", "Volas kids coat", "Best sellers", "buying guide", "Color option", "honest listing", "bunny hood", "babies and toddlers", "faux fur", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed bunny-ear coat and the purple photo looks like the right length.</p>
<p>It is a weaker fit if you need a published size or a named fibre. Stay with a child who can wear a tied hood safely.</p>
<p>See the {L(p, "Volas coat listing")}.</p>"""))

arts.append(a(p, 9, "What the Coat Listing Does Not Specify",
    "what-girls-coat-listing-omits", "kids faux fur coat size",
    "No size chart, fibre name or a wash mark is published.",
    ["coat specifications", "missing coat size", "Volas kids coat", "Best sellers", "buying checklist", "honest listing", "Color option", "faux fur", "toddler", "product guide"],
    f"""<p>The {L(p)} page does not list sizes, a fibre or a wash icon.</p>
<p>It does list a rabbit-ear hood, faux-fur wording, winter-warmth wording and Color as Purple, Pink, Red and White. Shop those facts plus the photo.</p>
<p>Read the {L(p, "Volas coat details")}.</p>"""))

arts.append(a(p, 10, "How to Choose a Coat Colour",
    "how-to-choose-girls-coat-colour", "choose faux fur coat colour",
    "Pick Purple, Pink, Red or White on the Color option. The first photo is purple.",
    ["choose coat colour", "Color Purple Pink", "Volas kids coat", "Best sellers", "how-to", "listed Color", "bunny hood", "buying guide", "faux fur", "product guide"],
    f"""<p>The {L(p)} Color list is Purple, Pink, Red and White.</p>
<p>Open the swatches on the page. The first photo is Purple. This article will not invent how Pink or Red look in daylight.</p>
<p>Open the {L(p, "Volas coat")}.</p>"""))

p = JELLY
arts.append(a(p, 1, "What the Jellyfish Night Light Listing Says",
    "what-jellyfish-night-light-listing-says", "jellyfish USB night light",
    "The listing says a floating jellyfish illusion, 16 colourful effects, a wireless remote, a calming glow and USB power.",
    ["jellyfish night light", "USB jellyfish lamp", "Volas jellyfish light", "Electrics", "16 colours", "remote control lamp", "buying guide", "default variant", "listed glow", "product guide"],
    f"""<p>The {L(p)} listing says a mesmerising floating jellyfish illusion, 16 colourful lighting effects, easy wireless remote control, a calming ambient glow and USB power with energy-saving performance. It is in Electrics.</p>
<p>The first photo is a tall clear cylinder with jellyfish figures and a black base. A remote is not in that still.</p>
<p>See the {L(p, "Volas jellyfish lamp page")}.</p>"""))

arts.append(a(p, 2, "What the Jellyfish Lamp Photo Shows",
    "what-jellyfish-night-light-photos-show", "jellyfish lamp product photo",
    "The first photo is a clear cylinder with several jellyfish figures and two buttons on the black base.",
    ["jellyfish lamp photo", "what the lamp looks like", "Volas jellyfish light", "Electrics", "cylinder lamp", "buying visual", "default variant", "honest photo", "USB lamp", "product guide"],
    f"""<p>The first {L(p)} photo shows a tank-like lamp with pink and blue jellyfish shapes inside.</p>
<p>Those figures are part of the lamp, not live animals. A remote is not in the frame. There is one default variant.</p>
<p>Look at the {L(p, "Volas lamp images")}.</p>"""))

arts.append(a(p, 3, "16 Colour Effects on the Jellyfish Lamp",
    "jellyfish-lamp-16-colour-effects", "16 colour jellyfish lamp",
    "The listing says 16 colourful lighting effects. Colour names are not published.",
    ["16 colour jellyfish lamp", "colour changing lamp", "Volas jellyfish light", "Electrics", "listed colours", "buying guide", "default variant", "USB lamp", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing includes 16 colourful lighting effects to choose from.</p>
<p>16 is the count on the page. The first photo is blue water with mixed jellyfish colours. This article will not name the 16 modes.</p>
<p>Read the {L(p, "Volas lamp listing")}.</p>"""))

arts.append(a(p, 4, "Remote Control on the Jellyfish Light",
    "jellyfish-lamp-remote-control", "remote control jellyfish lamp",
    "The listing says easy wireless remote control. The first photo does not show the remote.",
    ["jellyfish lamp remote", "wireless remote lamp", "Volas jellyfish light", "Electrics", "listed remote", "buying guide", "default variant", "USB lamp", "honest photo", "product guide"],
    f"""<p>The {L(p)} listing includes easy wireless remote control.</p>
<p>The first photo shows two buttons on the base, not a handset. Check later images for the remote. Battery type for a remote is not published.</p>
<p>Open the {L(p, "Volas jellyfish lamp")}.</p>"""))

arts.append(a(p, 5, "USB Power on the Jellyfish Night Light",
    "usb-jellyfish-night-light", "USB powered jellyfish lamp",
    "The listing says USB powered with energy-saving performance. Cable type is not published.",
    ["USB jellyfish lamp", "energy-saving listing", "Volas jellyfish light", "Electrics", "listed USB", "buying guide", "default variant", "night light", "honest listing", "product guide"],
    f"""<p>The {L(p)} listing says USB powered with energy-saving performance.</p>
<p>Energy-saving is listing copy. No watt figure or a cable name is published. Use the lead in the box.</p>
<p>See the {L(p, "Volas lamp details")}.</p>"""))

arts.append(a(p, 6, "Calming Glow Wording on the Jellyfish Lamp",
    "jellyfish-lamp-calming-glow-wording", "calming jellyfish night light",
    "Calming ambient glow for any space is listing copy, not a sleep result.",
    ["calming lamp listing", "ambient jellyfish light", "Volas jellyfish light", "Electrics", "honest listing", "buying guide", "default variant", "USB lamp", "not a result", "product guide"],
    f"""<p>The {L(p)} listing says a calming ambient glow for any space.</p>
<p>Calming is listing copy. This article will not claim better sleep. Place it where a child cannot pull it over.</p>
<p>Read the {L(p, "Volas lamp page")}.</p>"""))

arts.append(a(p, 7, "Who the Jellyfish Night Light Is For",
    "who-the-jellyfish-night-light-is-for", "who a jellyfish lamp is for",
    "It may suit someone who wants the listed USB lamp and can accept a missing tank size.",
    ["who needs a jellyfish lamp", "Volas jellyfish light", "Electrics", "buying guide", "USB lamp", "default variant", "honest listing", "16 colours", "remote listing", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed jellyfish lamp and the cylinder photo looks like the size you want.</p>
<p>It is a weaker fit if you need a published height, a named remote battery or a lumen figure.</p>
<p>Open the {L(p, "Volas lamp listing")}.</p>"""))

arts.append(a(p, 8, "What the Jellyfish Lamp Listing Does Not Specify",
    "what-jellyfish-lamp-listing-omits", "jellyfish lamp specifications",
    "No tank height, wattage, remote battery or a water-fill rule is published.",
    ["jellyfish lamp specifications", "missing lamp size", "Volas jellyfish light", "Electrics", "buying checklist", "honest listing", "default variant", "USB", "16 colours", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, watts, a remote cell or whether you add water.</p>
<p>It does list 16 effects, a remote, USB power and a floating-jellyfish illusion. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas lamp details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Jellyfish Night Light",
    "how-to-use-jellyfish-night-light", "how to use a jellyfish lamp",
    "Connect the listed USB power and use the remote or the base buttons. Fill rules are not published.",
    ["how to use jellyfish lamp", "start USB jellyfish light", "Volas jellyfish light", "Electrics", "how-to", "default variant", "buying guide", "remote", "USB", "product guide"],
    f"""<p>The {L(p)} is listed as USB powered with a remote. One default variant is listed.</p>
<p>Plug it in and try the base buttons. Use the remote if it is in the box. Follow any fill card; this page does not say to add water.</p>
<p>Read the {L(p, "Volas jellyfish lamp")}.</p>"""))

arts.append(a(p, 10, "Floating Illusion Wording on the Lamp",
    "jellyfish-lamp-floating-illusion", "floating jellyfish lamp listing",
    "Mesmerising floating jellyfish illusion is listing copy for the figures in the cylinder.",
    ["floating jellyfish listing", "illusion lamp wording", "Volas jellyfish light", "Electrics", "honest listing", "buying guide", "default variant", "cylinder lamp", "listed illusion", "product guide"],
    f"""<p>The {L(p)} listing says a mesmerising floating jellyfish illusion.</p>
<p>Mesmerising is listing copy. The figures in the photo are lamp parts. This article will not claim they swim like live jellyfish.</p>
<p>Look at the {L(p, "Volas lamp images")}.</p>"""))

p = CHARGE
arts.append(a(p, 1, "What the 4-in-1 Charger Listing Says",
    "what-4-in-1-charger-listing-says", "4-in-1 wireless fast charger",
    "The listing says an all-in-one wireless station, rapid power, multiple devices, safety protection and a foldable design.",
    ["4-in-1 wireless charger", "foldable charging stand", "Volas charger", "wireless station", "listed safety", "buying guide", "default variant", "fast charger listing", "multiple devices", "product guide"],
    f"""<p>The {L(p)} listing says an all-in-one wireless charging station, rapid and efficient power delivery, compatibility with multiple devices, built-in advanced safety protection and a foldable design for space-saving storage.</p>
<p>The first photo is a black stand with a phone, a watch and a white earbud case, plus a second phone on a cable. Those gadgets are styling.</p>
<p>See the {L(p, "Volas charger page")}.</p>"""))

arts.append(a(p, 2, "What the 4-in-1 Charger Photo Shows",
    "what-4-in-1-charger-photos-show", "wireless charger stand photo",
    "The first photo is a black stand holding a phone and a watch, with an earbud pad and a second phone on a cable.",
    ["charger photo", "what the stand looks like", "Volas charger", "4-in-1 stand", "buying visual", "default variant", "honest photo", "watch puck", "earbud pad", "product guide"],
    f"""<p>The first {L(p)} photo shows a vertical phone slot, a watch cone, a round pad with a white case and a phone lying on a lead.</p>
<p>That looks like more than one charging point. The extra phone on a cable may be styling. There is one default variant. This article will not name phone brands.</p>
<p>Look at the {L(p, "Volas charger images")}.</p>"""))

arts.append(a(p, 3, "What 4-in-1 Means on This Charger",
    "what-4-in-1-charger-means", "4-in-1 charging station",
    "The title says 4-in-1. The listing does not name the four pads. The photo shows several points.",
    ["4-in-1 charging station", "multi pad charger", "Volas charger", "listed kit", "buying guide", "default variant", "wireless stand", "honest listing", "foldable", "product guide"],
    f"""<p>The {L(p)} title says 4-in-1. The written listing says all-in-one and multiple devices.</p>
<p>This article will not invent the four jobs. Count pads on the photos. Foldable storage is a separate listing line.</p>
<p>Read the {L(p, "Volas charger listing")}.</p>"""))

arts.append(a(p, 4, "Foldable Storage on the Charger",
    "foldable-4-in-1-charger", "foldable wireless charger",
    "The listing says a foldable design for easy space-saving storage. A folded size is not published.",
    ["foldable charger", "space-saving charging stand", "Volas charger", "listed fold", "buying guide", "default variant", "4-in-1", "wireless", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes a foldable design for easy space-saving storage.</p>
<p>The first photo is the stand open. This article will not invent a hinge. Fold it as any booklet describes after you unplug devices.</p>
<p>Open the {L(p, "Volas charger")}.</p>"""))

arts.append(a(p, 5, "Safety Protection Wording on the Charger",
    "4-in-1-charger-safety-wording", "wireless charger safety listing",
    "Built-in advanced safety protection is listing copy. No certification name is published.",
    ["charger safety listing", "protected wireless charger", "Volas charger", "honest listing", "buying guide", "default variant", "4-in-1", "listed protection", "wireless", "product guide"],
    f"""<p>The {L(p)} listing includes built-in advanced safety protection.</p>
<p>Advanced is listing copy. No standard name is published. Use the cable in the box and keep drinks off the pads.</p>
<p>See the {L(p, "Volas charger details")}.</p>"""))

arts.append(a(p, 6, "Multiple Devices on the Charger Listing",
    "4-in-1-charger-multiple-devices", "multi device wireless charger",
    "The listing says it is compatible with multiple devices. No phone or watch list is published.",
    ["multi device charger", "compatible devices listing", "Volas charger", "honest listing", "buying guide", "default variant", "4-in-1", "wireless", "no brand list", "product guide"],
    f"""<p>The {L(p)} listing says compatible with multiple devices.</p>
<p>The page does not name models. The photo gadgets are styling. Check whether your own phone, watch or earbuds sit on the pads before you rely on it.</p>
<p>Read the {L(p, "Volas charger page")}.</p>"""))

arts.append(a(p, 7, "Who the 4-in-1 Charger Is For",
    "who-the-4-in-1-charger-is-for", "who a 4-in-1 charger is for",
    "It may suit someone who wants the listed stand and can accept a missing watt figure.",
    ["who needs a charging stand", "Volas charger", "buying guide", "4-in-1", "default variant", "honest listing", "foldable", "wireless", "multiple devices", "product guide"],
    f"""<p>The {L(p)} may suit you if you want one listed stand for more than one pad and the photo layout looks usable.</p>
<p>It is a weaker fit if you need published watts or a named device list.</p>
<p>Open the {L(p, "Volas charger listing")}.</p>"""))

arts.append(a(p, 8, "What the Charger Listing Does Not Specify",
    "what-4-in-1-charger-listing-omits", "4-in-1 charger specifications",
    "No wattage, pad map or a fold size is published.",
    ["charger specifications", "missing charger watts", "Volas charger", "buying checklist", "honest listing", "default variant", "4-in-1", "wireless", "foldable", "product guide"],
    f"""<p>The {L(p)} page does not list watts, a pad diagram or a folded size.</p>
<p>It does list an all-in-one station, rapid power wording, multiple devices, safety wording and a foldable design. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas charger details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Charging Stand",
    "how-to-use-4-in-1-charger", "how to use a 4-in-1 charger",
    "Power the listed stand, then seat each device on a pad. Charge times are not published.",
    ["how to use charging stand", "use wireless charger", "Volas charger", "how-to", "default variant", "buying guide", "4-in-1", "foldable", "wireless", "product guide"],
    f"""<p>The {L(p)} is listed as a wireless station. One default variant is listed.</p>
<p>Plug in the stand as any booklet shows. Place one device per pad. Remove cases if a pad will not start. Hours to a full charge are not published.</p>
<p>Read the {L(p, "Volas charger")}.</p>"""))

arts.append(a(p, 10, "Rapid Charging Wording on the Stand",
    "4-in-1-charger-rapid-wording", "rapid wireless charging listing",
    "Rapid and efficient power delivery is listing copy, not a published watt or a timed test.",
    ["rapid charger listing", "efficient charging wording", "Volas charger", "honest listing", "buying guide", "default variant", "4-in-1", "wireless", "fast charger", "product guide"],
    f"""<p>The {L(p)} listing says rapid and efficient power delivery.</p>
<p>Rapid is listing copy. No watt figure is published. Charge speed will depend on your own devices.</p>
<p>Open the {L(p, "Volas charger page")}.</p>"""))

p = STORE
arts.append(a(p, 1, "What the Fabric Storage Box Listing Says",
    "what-fabric-storage-box-listing-says", "foldable fabric storage box",
    "The listing says organised storage, a foldable design, large capacity, a dust-proof dual lid and durable stylish construction.",
    ["fabric storage box", "foldable storage box", "Volas storage box", "Best sellers", "dual lid", "buying guide", "default variant", "listed capacity", "dividers listing", "product guide"],
    f"""<p>The {L(p)} listing says spacious and organised storage, a foldable space-saving design, large capacity, dust-proof dual lid protection and durable stylish construction. It is in Best sellers.</p>
<p>The title also says dividers. The first photo is two closed grey boxes. Dividers are not visible in that still.</p>
<p>See the {L(p, "Volas storage box page")}.</p>"""))

arts.append(a(p, 2, "What the Storage Box Photos Show",
    "what-fabric-storage-box-photos-show", "fabric box product photo",
    "The first photo is two stacked grey fabric boxes with lids and handles. Dividers are not shown.",
    ["storage box photo", "what the box looks like", "Volas storage box", "Best sellers", "two boxes in photo", "buying visual", "default variant", "honest photo", "grey fabric", "product guide"],
    f"""<p>The first {L(p)} photo shows two closed grey boxes, one smaller on top of a larger one, each with a handle.</p>
<p>The page lists a default title only. This article will not invent a two-pack. Check later images for one box open and for dividers.</p>
<p>Look at the {L(p, "Volas box images")}.</p>"""))

arts.append(a(p, 3, "Foldable Design on the Storage Box",
    "foldable-fabric-storage-box", "foldable fabric box",
    "The listing says a foldable space-saving design. A folded size is not published.",
    ["foldable fabric box", "space-saving storage", "Volas storage box", "Best sellers", "listed fold", "buying guide", "default variant", "how-to", "grey box", "product guide"],
    f"""<p>The {L(p)} listing includes a foldable space-saving design.</p>
<p>The first photo is the boxes assembled. Collapse a box as any booklet describes when it is empty.</p>
<p>Read the {L(p, "Volas box listing")}.</p>"""))

arts.append(a(p, 4, "Dual Lid Wording on the Storage Box",
    "fabric-box-dual-lid", "dual lid storage box",
    "The listing says dust-proof dual lid protection. The first photo lids look like split tops.",
    ["dual lid storage", "dust-proof box listing", "Volas storage box", "Best sellers", "listed lid", "buying guide", "default variant", "honest listing", "fabric box", "product guide"],
    f"""<p>The {L(p)} listing includes dust-proof dual lid protection.</p>
<p>Dust-proof is listing copy. The top box in the photo has a line down the lid. This article will not invent a latch.</p>
<p>Open the {L(p, "Volas storage box")}.</p>"""))

arts.append(a(p, 5, "Large Capacity Wording on the Box",
    "fabric-box-large-capacity", "large capacity storage box",
    "Large capacity storage solution is listing copy. No litre figure is published.",
    ["large storage box", "capacity listing", "Volas storage box", "Best sellers", "honest listing", "buying guide", "default variant", "fabric box", "foldable", "product guide"],
    f"""<p>The {L(p)} listing says a large capacity storage solution.</p>
<p>Large is listing copy. No litre or a centimetre size is published. Judge size from the photos next to your shelf.</p>
<p>See the {L(p, "Volas box details")}.</p>"""))

arts.append(a(p, 6, "Dividers on the Title Versus the Photo",
    "fabric-box-dividers-versus-photo", "storage box with dividers",
    "The title says dividers. The first photo is closed and does not show them.",
    ["storage box dividers", "title versus photo", "Volas storage box", "Best sellers", "honest photo", "buying visual", "default variant", "listed dividers", "fabric box", "product guide"],
    f"""<p>The {L(p)} title includes dividers. The written listing does not describe how many.</p>
<p>The first photo lids are shut. Check later images before you buy for a divided interior.</p>
<p>Look at the {L(p, "Volas box images")}.</p>"""))

arts.append(a(p, 7, "Who the Fabric Storage Box Is For",
    "who-the-fabric-storage-box-is-for", "who a foldable storage box is for",
    "It may suit someone who wants the listed foldable box and can accept a missing size.",
    ["who needs a storage box", "Volas storage box", "Best sellers", "buying guide", "foldable", "default variant", "honest listing", "dual lid", "fabric box", "product guide"],
    f"""<p>The {L(p)} may suit you if you want a listed fabric box and the grey photo looks like the right footprint.</p>
<p>It is a weaker fit if you need published centimetres or a confirmed divider count from the first photo.</p>
<p>Open the {L(p, "Volas box")} in Best sellers.</p>"""))

arts.append(a(p, 8, "What the Storage Box Listing Does Not Specify",
    "what-fabric-storage-box-listing-omits", "fabric storage box specifications",
    "No centimetre size, litre capacity or a divider count is published.",
    ["storage box specifications", "missing box size", "Volas storage box", "Best sellers", "buying checklist", "honest listing", "default variant", "foldable", "dual lid", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres, litres or how many dividers you get.</p>
<p>It does list organised storage, a foldable design, large-capacity wording and a dual lid. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas box details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Storage Box",
    "how-to-use-fabric-storage-box", "how to use a foldable storage box",
    "Open the listed lids, fill the box and fold it when empty. A weight limit is not published.",
    ["how to use storage box", "fill fabric box", "Volas storage box", "Best sellers", "how-to", "default variant", "buying guide", "foldable", "dual lid", "product guide"],
    f"""<p>The {L(p)} is listed as a foldable fabric box. One default variant is listed.</p>
<p>Shape it open, fill it and close the lids. Do not overload it. Fold it only when it is empty if a booklet says so.</p>
<p>Read the {L(p, "Volas storage box")}.</p>"""))

arts.append(a(p, 10, "Durable and Stylish Wording on the Box",
    "fabric-box-durable-stylish-wording", "durable fabric storage box",
    "Durable and stylish construction is listing copy. No fabric name is published.",
    ["durable storage box", "stylish fabric box", "Volas storage box", "Best sellers", "honest listing", "buying guide", "default variant", "listed look", "grey box", "product guide"],
    f"""<p>The {L(p)} listing includes durable and stylish construction.</p>
<p>Those words are merchant copy. The first photo looks like a grey woven fabric. No fibre name is published.</p>
<p>Open the {L(p, "Volas box listing")}.</p>"""))

p = SOLAR
arts.append(a(p, 1, "What the Solar Garden Light Listing Says",
    "what-solar-garden-light-listing-says", "solar outdoor hanging garden light",
    "The listing says solar outdoor light, a decorative lantern, weatherproof construction and automatic night-time use.",
    ["solar garden light", "hanging solar lantern", "Volas garden light", "listed weatherproof", "automatic night light", "buying guide", "default variant", "patio light", "solar powered", "product guide"],
    f"""<p>The {L(p)} listing says solar-powered outdoor illumination, a stylish decorative lantern design, durable and weatherproof construction, automatic nighttime activation, and use for gardens, patios and outdoor spaces.</p>
<p>The first photo is a copper cylinder with flower cut-outs and a thin handle. Light is not on in that still.</p>
<p>See the {L(p, "Volas solar light page")}.</p>"""))

arts.append(a(p, 2, "What the Solar Lantern Photo Shows",
    "what-solar-garden-light-photos-show", "solar lantern product photo",
    "The first photo is a copper hanging lantern with sunflower cut-outs and a wire handle.",
    ["solar lantern photo", "what the light looks like", "Volas garden light", "copper lantern", "buying visual", "default variant", "honest photo", "flower cut-outs", "hanging light", "product guide"],
    f"""<p>The first {L(p)} photo shows a copper-coloured drum, punched flowers and a thin bail handle.</p>
<p>A solar panel may sit on the top cap; it is small in this still. There is one default variant. Glow through the holes is not shown.</p>
<p>Look at the {L(p, "Volas lantern images")}.</p>"""))

arts.append(a(p, 3, "Who the Solar Garden Light Is For",
    "who-the-solar-garden-light-is-for", "who a solar hanging lantern is for",
    "It may suit someone who wants the listed hanging lantern and can accept a missing runtime.",
    ["who needs a solar lantern", "Volas garden light", "buying guide", "solar powered", "default variant", "honest listing", "weatherproof listing", "hanging light", "garden patio", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed solar lantern and the copper photo looks like the style you want.</p>
<p>It is a weaker fit if you need a published hang height, a lumen figure or hours after sunset. Weatherproof is listing copy, not an IP score.</p>
<p>Open the {L(p, "Volas solar light")}.</p>"""))

assert len(arts) == 50, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles)), [h for h in handles if handles.count(h) > 1]
existing = {
    "what-jewelry-box-listing-says",
    "what-jewelry-box-photos-show",
    "who-the-jewelry-box-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("iphone", "airpods", "apple watch", "provitalize", "leuecher", "haisstronica", "alienenone", "pair knee")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, word

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"next9-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "NEXT-009-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-13",
    "blocked": [
        {"handle": "advanced-joint-support-formula", "reason": "First image is third-party supplement packaging."},
        {"handle": "best-natures-cosmetics-organic-soursop-oil", "reason": "Shopify title uses a third-party cosmetics brand."},
        {"handle": "cordless-turbo-jet-leaf-blower", "reason": "First image is third-party branded packaging and batteries."},
        {"handle": "haisstronica-340pcs-solder", "reason": "Third-party brand in title and on the first photo."},
        {"handle": "electric-toothbrush", "reason": "First image is third-party branded packaging."},
        {"handle": "fat-burning-machine", "reason": "Title is a fat-burning treatment claim."},
        {"handle": "knee-compression", "reason": "First image includes third-party branded packaging."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
