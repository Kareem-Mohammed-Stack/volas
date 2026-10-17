import json
from pathlib import Path

BLOG = "gid://shopify/Blog/134276481373"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "FULL-012"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\full012")
OUT.mkdir(parents=True, exist_ok=True)

NECKLACE = {
    "id": "gid://shopify/Product/16492634603869",
    "title": "Volas Solar System Pendant Necklace",
    "handle": "vostara-solar-system-pendant-necklace",
    "url": "https://www.volas.net/products/vostara-solar-system-pendant-necklace",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0010_Gemini_Generated_Image_r8rnl6r8rnl6r8rn.jpg?v=1788431670",
    "alt": "Round glass planet pendant on a silver chain",
}
ICE = {
    "id": "gid://shopify/Product/16492634767709",
    "title": "Volas Silicone Ice Cube Mold",
    "handle": "vostara-silicone-ice-cube-mold",
    "url": "https://www.volas.net/products/vostara-silicone-ice-cube-mold",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0041_Vostara_Silicone_Ice_Cube_Mold.jpg?v=1788431623",
    "alt": "Mint cylindrical silicone ice mould with inner compartments",
}
COMB = {
    "id": "gid://shopify/Product/16492634964317",
    "title": "Volas Wireless Hair Straightening Comb with Negative Ion Technology",
    "handle": "vostara-wireless-hair-straightening-comb-with-negative-ion-technology-1",
    "url": "https://www.volas.net/products/vostara-wireless-hair-straightening-comb-with-negative-ion-technology-1",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0004_d5be04db-c42c-4f96-94a9-fffb9b9214fe.jpg?v=1788431848",
    "alt": "Black cordless heated brush with a small display and a purple button",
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

p = NECKLACE
arts.append(a(p, 4, "Earth to Saturn Design Options on the Necklace",
    "solar-system-necklace-design-options", "planet pendant design options",
    "The Design option lists Earth, Moon, Sun, Jupiter, Red Planet, Orange Planet, Galaxy, Saturn and Blue Planet.",
    ["necklace Design options", "Jupiter pendant option", "Volas necklace", "acessories", "listed Design", "buying guide", "planet globe", "Earth Moon Sun", "honest listing", "product guide"],
    f"""<p>The {L(p)} Design option lists Earth, Moon, Sun, Jupiter, Red Planet, Orange Planet, Galaxy, Saturn and Blue Planet.</p>
<p>Those are the names as stored. The first photo looks closest to Jupiter. Open the picker before you buy Moon or Galaxy.</p>
<p>See the {L(p, "Volas necklace options")}.</p>"""))

arts.append(a(p, 5, "Glass Globe Wording on the Planet Pendant",
    "solar-system-necklace-glass-globe", "glass globe planet pendant",
    "The listing says a transparent glass globe with intricate details. A millimetre size is not published.",
    ["glass globe pendant", "transparent planet necklace", "Volas necklace", "acessories", "listed glass", "buying guide", "Design option", "honest listing", "silver chain", "product guide"],
    f"""<p>The {L(p)} listing includes a transparent glass globe with intricate details.</p>
<p>Intricate is listing copy. The first photo is a domed glass disc. No millimetre diameter is published.</p>
<p>Look at the {L(p, "Volas necklace images")}.</p>"""))

arts.append(a(p, 6, "Electroplated Metal Setting on the Necklace",
    "solar-system-necklace-metal-setting", "electroplated planet pendant",
    "The listing says a strong electroplated metal alloy setting. A metal name beyond that is not published.",
    ["electroplated pendant", "metal alloy necklace", "Volas necklace", "acessories", "listed metal", "buying guide", "Design option", "honest listing", "glass globe", "product guide"],
    f"""<p>The {L(p)} listing includes a strong electroplated metal alloy setting.</p>
<p>Strong is listing copy. The first photo bezel looks silver-coloured. This article will not name gold or sterling.</p>
<p>Read the {L(p, "Volas necklace listing")}.</p>"""))

arts.append(a(p, 7, "Lightweight Everyday Wear on the Necklace",
    "solar-system-necklace-everyday-wear", "lightweight planet necklace",
    "Lightweight design for comfortable everyday use is listing copy. A gram weight is not published.",
    ["lightweight necklace", "everyday planet pendant", "Volas necklace", "acessories", "listed weight wording", "buying guide", "Design option", "honest listing", "glass globe", "product guide"],
    f"""<p>The {L(p)} listing says a lightweight design for comfortable everyday use.</p>
<p>Comfortable is listing copy. No gram figure or a chain length is published. Check the clasp on later images.</p>
<p>Open the {L(p, "Volas necklace page")}.</p>"""))

arts.append(a(p, 8, "What the Necklace Listing Does Not Specify",
    "what-solar-system-necklace-listing-omits", "planet necklace specifications",
    "No chain length, pendant millimetres or a clasp name is published.",
    ["necklace specifications", "missing chain length", "Volas necklace", "acessories", "buying checklist", "honest listing", "Design option", "glass globe", "listed metal", "product guide"],
    f"""<p>The {L(p)} page does not list centimetres for the chain, millimetres for the globe or a clasp type.</p>
<p>It does list a glass globe, an electroplated alloy setting, a lightweight design and the Design names. Shop those facts plus the photo.</p>
<p>See the {L(p, "Volas necklace details")}.</p>"""))

arts.append(a(p, 9, "How to Choose a Planet Pendant Design",
    "how-to-choose-solar-system-necklace-design", "choose planet pendant design",
    "Pick one Design from Earth through Blue Planet. The first photo looks like Jupiter.",
    ["choose planet necklace", "Design Jupiter necklace", "Volas necklace", "acessories", "how-to", "listed Design", "buying guide", "glass globe", "honest photo", "product guide"],
    f"""<p>The {L(p)} Design list is Earth, Moon, Sun, Jupiter, Red Planet, Orange Planet, Galaxy, Saturn and Blue Planet.</p>
<p>Open the swatches. The first photo is a banded globe. This article will not invent how Galaxy looks in person.</p>
<p>Look at the {L(p, "Volas necklace images")}.</p>"""))

arts.append(a(p, 10, "Astronomy Gift Wording on the Necklace",
    "solar-system-necklace-gift-wording", "astronomy gift planet necklace",
    "A thoughtful gift for astronomy and space fans is listing copy, not a gift result.",
    ["astronomy necklace listing", "space fans pendant", "Volas necklace", "acessories", "honest listing", "buying guide", "Design option", "gift wording", "glass globe", "product guide"],
    f"""<p>The {L(p)} listing says a thoughtful gift for astronomy and space fans.</p>
<p>Thoughtful is listing copy. Shop the Design list and the photo. This article will not claim it is a perfect present.</p>
<p>Read the {L(p, "Volas necklace")} in acessories.</p>"""))

p = ICE
arts.append(a(p, 1, "What the Silicone Ice Mould Listing Says",
    "what-silicone-ice-mold-listing-says", "silicone ice cube mold",
    "The listing says flexible silicone, generous capacity, food-safe BPA-free construction, a compact cylinder and use for chilled drinks.",
    ["silicone ice mould", "cylindrical ice tray", "Volas ice mould", "listed silicone", "BPA-free listing", "buying guide", "default variant", "compact ice maker", "chilled drinks", "product guide"],
    f"""<p>The {L(p)} listing says flexible silicone for quick ice removal, generous capacity for multiple ice cubes, food-safe and BPA-free construction, a compact cylindrical design for easy storage, and use for chilled drinks, cocktails and more.</p>
<p>The first photo is a mint cylinder with inner walls. Cube count is not published.</p>
<p>See the {L(p, "Volas ice mould page")}.</p>"""))

arts.append(a(p, 2, "What the Ice Mould Photo Shows",
    "what-silicone-ice-mold-photos-show", "ice cube mold product photo",
    "The first photo is a mint cylinder with a ring of inner compartments. A cube count is not written on the page.",
    ["ice mould photo", "what the mould looks like", "Volas ice mould", "mint cylinder", "buying visual", "default variant", "honest photo", "inner compartments", "silicone", "product guide"],
    f"""<p>The first {L(p)} photo shows a pale green tube with walls inside, open at one end.</p>
<p>Count the pockets on the image. There is one default variant. This article will not invent a cube number.</p>
<p>Look at the {L(p, "Volas mould images")}.</p>"""))

arts.append(a(p, 3, "Flexible Silicone on the Ice Mould",
    "silicone-ice-mold-flexible-silicone", "flexible silicone ice mould",
    "Flexible silicone for quick ice removal is listing copy. A silicone grade is not published.",
    ["flexible ice mould", "quick release ice tray", "Volas ice mould", "listed silicone", "buying guide", "default variant", "honest listing", "how-to", "mint mould", "product guide"],
    f"""<p>The {L(p)} listing includes flexible silicone for quick ice removal.</p>
<p>Quick is listing copy. Twist the mould as any booklet shows after the ice is frozen. No grade name is published.</p>
<p>Read the {L(p, "Volas mould listing")}.</p>"""))

arts.append(a(p, 4, "Food-Safe BPA-Free Wording on the Mould",
    "silicone-ice-mold-bpa-free-wording", "BPA free silicone ice mould",
    "Food-safe and BPA-free construction is listing copy. A standard name is not published.",
    ["BPA-free ice mould", "food-safe silicone mould", "Volas ice mould", "honest listing", "buying guide", "default variant", "listed safety", "silicone", "kitchen", "product guide"],
    f"""<p>The {L(p)} listing includes food-safe and BPA-free construction.</p>
<p>Those words are merchant copy. No test name is published. Wash it before the first freeze.</p>
<p>Open the {L(p, "Volas ice mould")}.</p>"""))

arts.append(a(p, 5, "Compact Cylindrical Design on the Ice Mould",
    "silicone-ice-mold-cylindrical-design", "compact cylindrical ice mold",
    "The listing says a compact cylindrical design for easy storage. A height is not published.",
    ["cylindrical ice mould", "compact ice tray", "Volas ice mould", "listed shape", "buying guide", "default variant", "honest listing", "freezer storage", "silicone", "product guide"],
    f"""<p>The {L(p)} listing includes a compact cylindrical design for easy storage.</p>
<p>Compact is listing copy. The first photo is a short tube. No centimetre height is published. Judge freezer space from the photo.</p>
<p>See the {L(p, "Volas mould details")}.</p>"""))

arts.append(a(p, 6, "Drinks and Cocktails Wording on the Mould",
    "silicone-ice-mold-drinks-and-cocktails", "ice mould for drinks",
    "Ideal for chilled drinks, cocktails and more is listing copy. Cube size is not published.",
    ["drinks ice mould", "cocktail ice listing", "Volas ice mould", "listed uses", "buying guide", "default variant", "honest listing", "chilled drinks", "silicone", "product guide"],
    f"""<p>The {L(p)} listing says it is ideal for chilled drinks, cocktails and more.</p>
<p>Those uses are listing copy. This article will not invent a millilitre cube. Use the ice in drinks you already make.</p>
<p>Look at the {L(p, "Volas mould page")}.</p>"""))

arts.append(a(p, 7, "Who the Silicone Ice Mould Is For",
    "who-the-silicone-ice-mold-is-for", "who a silicone ice mould is for",
    "It may suit someone who wants the listed cylinder mould and can accept a missing cube count.",
    ["who needs an ice mould", "Volas ice mould", "buying guide", "silicone", "default variant", "honest listing", "cylindrical", "BPA-free listing", "freezer", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed silicone cylinder and the mint photo looks like it will fit your freezer.</p>
<p>It is a weaker fit if you need a published cube count or a centimetre size.</p>
<p>Read the {L(p, "Volas mould listing")}.</p>"""))

arts.append(a(p, 8, "What the Ice Mould Listing Does Not Specify",
    "what-silicone-ice-mold-listing-omits", "silicone ice mould specifications",
    "No cube count, centimetre size or a freeze time is published.",
    ["ice mould specifications", "missing cube count", "Volas ice mould", "buying checklist", "honest listing", "default variant", "silicone", "cylindrical", "BPA-free listing", "product guide"],
    f"""<p>The {L(p)} page does not list how many cubes you get, centimetres or hours to freeze.</p>
<p>It does list flexible silicone, generous-capacity wording, BPA-free wording and a compact cylinder. Shop those facts plus the photo.</p>
<p>Open the {L(p, "Volas mould details")}.</p>"""))

arts.append(a(p, 9, "How to Use the Volas Ice Mould",
    "how-to-use-silicone-ice-mold", "how to use a silicone ice mould",
    "Fill the listed pockets with water, freeze, then flex the silicone. A freeze time is not published.",
    ["how to use ice mould", "fill silicone ice tray", "Volas ice mould", "how-to", "default variant", "buying guide", "flexible silicone", "freezer", "cylindrical", "product guide"],
    f"""<p>The {L(p)} is listed as flexible silicone. One default variant is listed.</p>
<p>Stand it as any booklet shows, fill the pockets, freeze, then twist to release. Do not invent a freeze time here.</p>
<p>See the {L(p, "Volas ice mould")}.</p>"""))

arts.append(a(p, 10, "Generous Capacity Wording on the Ice Mould",
    "silicone-ice-mold-generous-capacity", "large capacity ice mould",
    "Generous capacity for making multiple ice cubes is listing copy. A litre figure is not published.",
    ["generous ice mould", "multiple ice cubes listing", "Volas ice mould", "honest listing", "buying guide", "default variant", "listed capacity", "silicone", "cylindrical", "product guide"],
    f"""<p>The {L(p)} listing says generous capacity for making multiple ice cubes.</p>
<p>Generous is listing copy. Count pockets on the photo. This article will not invent a litre volume.</p>
<p>Look at the {L(p, "Volas mould images")}.</p>"""))

p = COMB
arts.append(a(p, 1, "What the Wireless Straightening Comb Listing Says",
    "what-wireless-straightening-comb-listing-says", "wireless hair straightening comb",
    "The listing says cordless rechargeable styling, ceramic heating, negative-ion wording, three heat settings with an LCD, and use for straightening and curling.",
    ["wireless straightening comb", "cordless heated brush", "Volas hair comb", "Color option", "listed LCD", "buying guide", "ceramic heating listing", "negative ion listing", "3 heat settings", "product guide"],
    f"""<p>The {L(p)} listing says cordless and rechargeable hair styling, ceramic heating for smooth consistent results, negative ion technology that helps tame frizz, 3 heat settings with a clear LCD display, and design for both straightening and curling.</p>
<p>Smooth, consistent and tame frizz are listing copy, not a result here. The Color option lists Black and White. The first photo is a black brush with a small screen.</p>
<p>See the {L(p, "Volas comb page")}.</p>"""))

arts.append(a(p, 2, "What the Straightening Comb Photo Shows",
    "what-wireless-straightening-comb-photos-show", "heated brush product photo",
    "The first photo is a black cordless brush with bristles, a small display and a purple button.",
    ["comb photo", "what the heated brush looks like", "Volas hair comb", "black heated brush", "buying visual", "Color Black", "honest photo", "LCD display", "cordless", "product guide"],
    f"""<p>The first {L(p)} photo shows a slim black handle, a bristle head and a window that looks like the listed LCD.</p>
<p>Color as stored includes Black and White. This still is Black. Check later images before you pick White.</p>
<p>Look at the {L(p, "Volas comb images")}.</p>"""))

arts.append(a(p, 3, "Black and White Colour Options on the Comb",
    "wireless-straightening-comb-color-options", "straightening comb colour options",
    "The Color option lists Black and White. The first photo is black.",
    ["comb Color options", "Black White heated brush", "Volas hair comb", "listed Color", "buying guide", "cordless", "honest photo", "LCD", "wireless", "product guide"],
    f"""<p>The {L(p)} Color option lists Black and White.</p>
<p>Those are the names as stored. The first photo is Black. This article will not invent how White looks in daylight.</p>
<p>Read the {L(p, "Volas comb options")}.</p>"""))

arts.append(a(p, 4, "Cordless Rechargeable Use on the Comb",
    "cordless-rechargeable-straightening-comb", "cordless rechargeable hair comb",
    "The listing says cordless and rechargeable hair styling. A run time is not published.",
    ["cordless hair comb", "rechargeable heated brush", "Volas hair comb", "listed cordless", "buying guide", "Color option", "honest listing", "wireless", "LCD", "product guide"],
    f"""<p>The {L(p)} listing includes cordless and rechargeable hair styling.</p>
<p>A charge time and a run time are not published. Use the lead in the box. The first photo does not show a cable.</p>
<p>Open the {L(p, "Volas comb")}.</p>"""))

arts.append(a(p, 5, "Ceramic Heating Wording on the Comb",
    "straightening-comb-ceramic-heating-wording", "ceramic heated straightening comb",
    "Ceramic heating for smooth, consistent results is listing copy, not a salon result.",
    ["ceramic heated comb", "smooth results listing", "Volas hair comb", "honest listing", "buying guide", "Color option", "not a result", "listed ceramic", "cordless", "product guide"],
    f"""<p>The {L(p)} listing says ceramic heating for smooth, consistent results.</p>
<p>Smooth and consistent are listing copy. This article will not claim it matches a salon. Follow any heat warning in the box.</p>
<p>See the {L(p, "Volas comb details")}.</p>"""))

arts.append(a(p, 6, "Negative Ion and Frizz Wording on the Comb",
    "straightening-comb-negative-ion-wording", "negative ion straightening comb",
    "Negative ion technology helps tame frizz is listing copy, not a hair-science result.",
    ["negative ion comb listing", "tame frizz wording", "Volas hair comb", "honest listing", "buying guide", "Color option", "not a result", "listed ions", "cordless", "product guide"],
    f"""<p>The {L(p)} listing says negative ion technology helps tame frizz.</p>
<p>Helps tame is listing copy. This article will not claim frizz-free hair. Shop the listed heat settings plus the photo.</p>
<p>Look at the {L(p, "Volas comb page")}.</p>"""))

arts.append(a(p, 7, "Three Heat Settings and the LCD",
    "straightening-comb-three-heat-settings", "3 heat settings hair comb",
    "The listing says 3 heat settings with a clear LCD display. The temperature numbers are not published.",
    ["3 heat settings comb", "LCD heated brush", "Volas hair comb", "listed LCD", "buying guide", "Color option", "honest listing", "cordless", "how-to", "product guide"],
    f"""<p>The {L(p)} listing includes 3 heat settings with a clear LCD display.</p>
<p>3 is the count on the page. The first photo screen is small. This article will not invent the three temperatures.</p>
<p>Read the {L(p, "Volas comb listing")}.</p>"""))

arts.append(a(p, 8, "Straightening and Curling Wording on the Comb",
    "straightening-comb-straighten-and-curl", "straightening and curling comb",
    "Designed for both straightening and curling is listing copy. A curl size is not published.",
    ["straighten and curl comb", "heated styling brush", "Volas hair comb", "listed uses", "buying guide", "Color option", "honest listing", "cordless", "ceramic listing", "product guide"],
    f"""<p>The {L(p)} listing says it is designed for both straightening and curling.</p>
<p>Those jobs are listing copy. The first photo is a flat brush head. This article will not invent a barrel diameter.</p>
<p>Open the {L(p, "Volas comb details")}.</p>"""))

arts.append(a(p, 9, "Who the Wireless Comb Is For",
    "who-the-wireless-straightening-comb-is-for", "who a cordless heated comb is for",
    "It may suit someone who wants the listed cordless brush and can accept a missing run time.",
    ["who needs a heated comb", "Volas hair comb", "buying guide", "Color option", "cordless", "honest listing", "3 heat settings", "LCD", "rechargeable", "product guide"],
    f"""<p>The {L(p)} may suit you if you want the listed wireless comb and the black photo looks like the size you can hold.</p>
<p>It is a weaker fit if you need published temperatures or hours of use. Keep it away from water as labelled.</p>
<p>See the {L(p, "Volas comb")}.</p>"""))

arts.append(a(p, 10, "How to Use the Volas Straightening Comb",
    "how-to-use-wireless-straightening-comb", "how to use a cordless heated comb",
    "Charge the listed comb, pick a heat setting on the LCD, then brush dry hair as labelled.",
    ["how to use heated comb", "use cordless straightening brush", "Volas hair comb", "how-to", "Color option", "buying guide", "LCD", "3 heat settings", "rechargeable", "product guide"],
    f"""<p>The {L(p)} is listed as cordless with 3 heat settings and an LCD. Color lists Black and White.</p>
<p>Charge it, switch it on and wait as any booklet says. Brush dry hair. Stop if it feels too hot. Charge time is not published.</p>
<p>Look at the {L(p, "Volas comb images")}.</p>"""))

assert len(arts) == 27, len(arts)
handles = [x["article"]["handle"] for x in arts]
assert len(handles) == len(set(handles))
existing = {
    "what-solar-system-necklace-listing-says",
    "what-solar-system-necklace-photos-show",
    "who-the-solar-system-necklace-is-for",
}
assert existing.isdisjoint(handles)
live = {n["handle"] for n in json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json").read_text(encoding="utf-8"))}
assert not live.intersection(handles), live.intersection(handles)
banned = ("hele", "dyson", "ghd", "airpods", "grabora")
for payload in arts:
    blob = (payload["article"]["body"] + " " + " ".join(payload["article"]["tags"])).lower()
    assert "<h1" not in blob
    for word in banned:
        assert word not in blob, (word, payload["article"]["handle"])

manifest = []
for i, payload in enumerate(arts, start=1):
    path = OUT / f"full012-{i:02d}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    art = payload["article"]
    slot = next(m["value"] for m in art["metafields"] if m["key"] == "article_slot")
    prod = next(m["value"] for m in art["metafields"] if m["key"] == "related_product_handle")
    manifest.append({"file": path.name, "title": art["title"], "handle": art["handle"], "product": prod, "slot": slot})
    print(f"{i:02d}", art["handle"], "slot", slot)

Path(OUT / "FULL-012-manifest.json").write_text(json.dumps({
    "batch_id": BATCH,
    "country": "United Kingdom",
    "language": "English",
    "currency": "GBP",
    "research_date": "2026-09-14",
    "requested": 27,
    "blocked": [
        {"handle": "vostara-lightweight-breathable-baby-carrier", "reason": "First image shows third-party HELE branding."},
    ],
    "articles": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", len(arts))
