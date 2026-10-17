import json
from pathlib import Path

OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\updates")
OUT.mkdir(parents=True, exist_ok=True)

TOPPER = {
    "id": "gid://shopify/Product/16426739499357",
    "title": "Volas Mattress Topper",
    "handle": "bamboo-mattress-topper",
    "url": "https://www.volas.net/products/bamboo-mattress-topper",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/ChatGPT_Image_May_14_2026_04_38_14_PM.png?v=1786969586",
    "alt": "White quilted mattress topper on a light wood bed with two mint pillows",
}
SHOE = {
    "id": "gid://shopify/Product/16492626477405",
    "title": "Volas Waterproof Non-Slip PVC Shoe Covers",
    "handle": "waterproof-non-slip-pvc-shoe-covers",
    "url": "https://www.volas.net/products/waterproof-non-slip-pvc-shoe-covers",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0030_Vostara_Waterproof_Non-Slip_PVC_Shoe_Covers.jpg?v=1788446936",
    "alt": "Pair of waterproof PVC shoe covers shown on a studio stand",
}
NURSE = {
    "id": "gid://shopify/Product/16492626641245",
    "title": "Volas Breastfeeding",
    "handle": "grabora-breastfeeding",
    "url": "https://www.volas.net/products/grabora-breastfeeding",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/2.jpg?v=1788454100",
    "alt": "Beige poncho-style nursing cover on a stand and worn over a top",
}
VITAL = {
    "id": "gid://shopify/Product/16492626772317",
    "title": "Volas Vitality™ MagicPro 2.0",
    "handle": "sollora-vitality™-magicpro-2-0",
    "url": "https://www.volas.net/products/sollora-vitality%E2%84%A2-magicpro-2-0",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0003_Gemini_Generated_Image_swqmcfswqmcfswqm.jpg?v=1788446879",
    "alt": "White U-shaped wearable neck device with padded contacts and side buttons",
}
FAN = {
    "id": "gid://shopify/Product/16492626968925",
    "title": "Volas Portable USB Rechargeable Bladeless Mini Fan",
    "handle": "sollora-portable-usb-rechargeable-bladeless-mini-fan",
    "url": "https://www.volas.net/products/sollora-portable-usb-rechargeable-bladeless-mini-fan",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0070_Vostara_Portable_USB_Rechargeable_Bladeless_Mini_Fan.jpg?v=1788446993",
    "alt": "Compact round bladeless mini fan with a carry clip on a studio stand",
}
CHEW = {
    "id": "gid://shopify/Product/16492627034461",
    "title": "Volas Pet Chew Toy with Food Dispenser",
    "handle": "pet-chew-toy-with-food-dispenser",
    "url": "https://www.volas.net/products/pet-chew-toy-with-food-dispenser",
    "image": "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0053_Vostara_Pet_Chew_Toy_with_Food_Dispenser.jpg?v=1788446308",
    "alt": "Treat-dispensing pet chew toy shown in the product studio photo",
}

A = "gid://shopify/Article/"


def link(p, text=None):
    return f'<a href="{p["url"]}">{text or p["title"]}</a>'


def payload(article_id, handle, title, summary, tags, keyword, product, body):
    assert len(tags) == 10, (handle, len(tags), tags)
    return {
        "id": article_id,
        "handle": handle,
        "product": product["handle"],
        "product_url": product["url"],
        "keyword": keyword,
        "old_needed": True,
        "article": {
            "title": title,
            "handle": handle,
            "author": {"name": "Volas Editorial Team"},
            "isPublished": True,
            "summary": summary,
            "tags": tags,
            "image": {"url": product["image"], "altText": product["alt"]},
            "body": "\n".join(s.strip() for s in body.strip().splitlines() if s.strip()),
        },
    }


repairs = []

# ---- Mattress topper ----
p = TOPPER
repairs.append(payload(A + "1010505351517", "how-to-choose-mattress-topper-size",
    "How to Choose a Size for the Volas Mattress Topper",
    "Match Twin, Twin XL, Full, Queen, King or California King to the mattress you already have. The listing uses US size names, not UK Single or Double.",
    ["mattress topper size", "Volas Mattress Topper", "Twin mattress topper", "Queen mattress topper", "King mattress topper", "California King topper", "US bed sizes", "keep existing mattress", "bedroom bedding", "size guide"],
    "mattress topper size", p, f"""
<p>The {link(p)} is an extra layer you put on the mattress you already own. This page explains the six listed sizes so you can match the bed you have.</p>
<p>The product options are Twin, Twin XL, Full, Queen, King and California King, each in White or Black. Those are US size names. They are not the same labels as UK Single, Double, King or Super King. The listing does not give centimetre measurements, so do not guess a UK size from the name alone.</p>
<h2>How to match the size</h2>
<ol>
<li>Read the size on your mattress or fitted sheet, or measure the mattress itself.</li>
<li>Choose the listed name that matches that mattress. A smaller topper leaves edges uncovered.</li>
<li>Then choose White or Black.</li>
</ol>
<p>If your mattress uses a UK name only, compare it to the US name on the label before you order. If no listed name matches, this topper does not include that size.</p>
<p>Review the {link(p, "Volas Mattress Topper size options")} before checkout.</p>
"""))

repairs.append(payload(A + "1010505515357", "how-to-put-on-a-mattress-topper",
    "How to Put the Volas Mattress Topper on Your Bed",
    "Place the topper on the bare mattress, centre it, then put the fitted sheet over both layers.",
    ["how to put on a mattress topper", "Volas Mattress Topper", "fitted sheet", "bed setup", "quilted topper", "keep existing mattress", "Twin to California King", "bedroom how-to", "White or Black topper", "make the bed"],
    "how to put on a mattress topper", p, f"""
<p>Putting on the {link(p)} is a placement job, not a mattress replacement. Use the size you ordered.</p>
<ol>
<li>Strip the duvet, pillows and fitted sheet.</li>
<li>Lay the topper on the bare mattress so the quilted surface faces up.</li>
<li>Centre the edges with the mattress. Do not stretch a smaller size to cover a larger bed.</li>
<li>Put the fitted sheet over the topper and mattress together.</li>
</ol>
<p>If it arrived folded, leave it flat until the surface looks even. The listing does not state an unpack time or a wash method.</p>
<p>See the {link(p, "Volas Mattress Topper product page")} if you still need to check size or colour.</p>
"""))

repairs.append(payload(A + "1010505580893", "what-a-mattress-topper-changes",
    "What the Volas Mattress Topper Changes on Your Current Mattress",
    "It adds a quilted sleep surface so you can keep the mattress underneath. It does not replace the mattress.",
    ["mattress topper vs mattress", "Volas Mattress Topper", "keep your mattress", "quilted sleep surface", "bedroom layer", "White Black topper", "US mattress sizes", "bedding change", "add a topper", "sleep surface"],
    "what a mattress topper changes", p, f"""
<p>The {link(p)} listing presents one practical change: you keep the mattress and add a quilted layer on top.</p>
<p>That is different from buying a new mattress. Colour and size change the look and the fit. They do not turn the topper into a mattress.</p>
<p>The written listing mentions sleep comfort without replacing the mattress. It also includes health-style marketing lines. Those lines are not used here as proven results.</p>
<p>Photos show a quilted surface. Thickness, fill and fabric content are not specified in the written listing.</p>
<p>If you want an add-on layer in a listed size, open the {link(p, "Volas Mattress Topper details")}.</p>
"""))

repairs.append(payload(A + "1010506596701", "how-to-choose-mattress-topper-color",
    "White or Black: Choosing a Colour for the Volas Mattress Topper",
    "Colour is White or Black on every listed size. It changes the look, not the size fit.",
    ["mattress topper colour", "white mattress topper", "black mattress topper", "Volas Mattress Topper", "bedding colour", "White or Black", "choose topper colour", "quilted topper", "bedroom colour", "US size topper"],
    "mattress topper colour", p, f"""
<p>After size, the {link(p)} has one other option: Color, listed as White or Black. Both colours are sold with Twin through California King.</p>
<p>Colour changes how the bed looks. It does not change the listed size, and it does not add a care method. The page does not rank one colour as thicker or cooler.</p>
<p>Choose the colour that suits the bedding you already use, then confirm the size name still matches your mattress.</p>
<p>Select White or Black on the {link(p, "Volas Mattress Topper colour options")}.</p>
"""))

repairs.append(payload(A + "1010506695005", "mattress-topper-with-existing-bedding",
    "Using the Volas Mattress Topper With the Bedding You Already Have",
    "Keep your mattress and sheets. The topper sits on the mattress, under the fitted sheet.",
    ["mattress topper with sheets", "Volas Mattress Topper", "existing bedding", "fitted sheet over topper", "keep current mattress", "bedroom layers", "quilted topper", "make the bed", "White Black options", "bedding setup"],
    "mattress topper with existing bedding", p, f"""
<p>The {link(p)} is meant to sit on the mattress you already have, so you can keep using the bedding you already own.</p>
<p>Place the topper on the bare mattress. Put the same fitted sheet over both layers. The duvet and pillows go back on as usual.</p>
<p>The listing does not give sheet-pocket depth or topper thickness. If your current sheet is already tight, smooth the quilted surface first so the sheet can settle.</p>
<p>Check the {link(p, "listed Volas Mattress Topper sizes")} if the sheet and mattress names do not match.</p>
"""))

repairs.append(payload(A + "1010506760541", "how-to-unpack-and-store-mattress-topper",
    "How to Unpack and Store the Volas Mattress Topper",
    "Open it on the matching mattress, smooth the quilted surface, and fold it only when you need the mattress bare. No wash method is listed.",
    ["unpack mattress topper", "store mattress topper", "Volas Mattress Topper", "folded topper", "quilted surface", "bedroom storage", "no wash instructions", "keep existing mattress", "topper care", "bed setup"],
    "how to unpack and store a mattress topper", p, f"""
<p>The {link(p)} listing does not include wash or dryer steps. This guide stays with unpacking, flattening and storage.</p>
<p>Open the topper on the mattress size you ordered. Unfold it quilted-side up and smooth from the centre to the edges. If it still shows fold lines, leave it flat rather than stretching it.</p>
<p>To store it, fold it loosely and keep it dry and away from sharp bed-frame edges. Do not add a machine-wash routine that is not on the page.</p>
<p>Use the {link(p, "Volas Mattress Topper page")} only if you need another listed size or colour.</p>
"""))

repairs.append(payload(A + "1010506826077", "mattress-topper-size-comparison",
    "Volas Mattress Topper Sizes Compared: Twin to California King",
    "The six listed names are separate options. Twin is not Twin XL, and King is not California King.",
    ["mattress topper size comparison", "Twin vs Twin XL", "King vs California King", "Full vs Queen", "Volas Mattress Topper", "US mattress names", "size list", "bedroom buying guide", "White Black sizes", "topper variants"],
    "mattress topper size comparison", p, f"""
<p>The {link(p)} lists six separate sizes. Compare the names; do not treat nearby names as the same size.</p>
<ul>
<li>Twin and Twin XL are different options.</li>
<li>Full and Queen are different options.</li>
<li>King and California King are different options.</li>
</ul>
<p>Each size is sold in White and Black, which makes 12 variants. The page does not publish a centimetre chart. UK shoppers should match the mattress label, not assume King means a UK king.</p>
<p>Open the {link(p, "Volas Mattress Topper variants")} and pick the exact name on your mattress.</p>
"""))

repairs.append(payload(A + "1010506924381", "who-a-mattress-topper-is-for",
    "Who the Volas Mattress Topper Is For",
    "It suits someone who wants a new sleep surface, already has a listed US mattress size, and does not want to replace the mattress.",
    ["who needs a mattress topper", "Volas Mattress Topper", "keep mattress", "US bed size shopper", "quilted topper", "bedroom buyers", "White or Black", "add a sleep layer", "not a new mattress", "buying guide"],
    "who a mattress topper is for", p, f"""
<p>The {link(p)} is for someone who wants an extra layer and plans to keep the current mattress.</p>
<p>It may suit you if your mattress already uses one of the listed names and you accept White or Black. It is a weaker fit if you need a UK-only size name, a published thickness, or a wash method. Those details are not on the page.</p>
<p>It is a mattress topper, not a treatment plan. Marketing lines about pain or insomnia are not treated as verified results here.</p>
<p>If the add-on setup matches your bed, see the {link(p, "Volas Mattress Topper options")}.</p>
"""))

repairs.append(payload(A + "1010506989917", "mattress-topper-vs-replacing-mattress",
    "Mattress Topper or New Mattress: What the Volas Listing Offers",
    "The Volas Mattress Topper is an add-on layer. Replacing a mattress is a different purchase.",
    ["mattress topper or new mattress", "Volas Mattress Topper", "replace mattress", "keep current mattress", "add-on layer", "bedroom decision", "quilted topper", "US sizes only", "buying comparison", "sleep surface"],
    "mattress topper vs replacing a mattress", p, f"""
<p>The {link(p)} is sold as a way to change the sleep surface without buying a new mattress.</p>
<p>A replacement mattress removes the old core. A topper sits on top. You still choose a listed size and White or Black. Those choices do not create mattress-level specifications such as thickness or a mattress warranty. Those are not on this listing.</p>
<p>If you want to keep the mattress, stay with the topper. If you want to remove the mattress, you are shopping for a different product.</p>
<p>Match the mattress you plan to keep on the {link(p, "Volas Mattress Topper page")}.</p>
"""))

repairs.append(payload(A + "1010507022685", "how-to-keep-mattress-topper-in-place",
    "How to Stop the Volas Mattress Topper From Shifting",
    "Use the matching size, centre the topper, and hold it with the fitted sheet. The listing does not mention straps.",
    ["mattress topper slipping", "keep topper in place", "Volas Mattress Topper", "fitted sheet grip", "centre the topper", "bed making", "no straps listed", "quilted layer", "US mattress size", "bedroom how-to"],
    "how to keep a mattress topper in place", p, f"""
<p>The {link(p)} listing does not mention straps or grippers. The method that matches a normal bed is correct size, centred placement and a fitted sheet over both layers.</p>
<p>A topper that is smaller than the mattress will drift. A larger one will hang. Use the exact listed size, then pull the sheet corners fully on.</p>
<p>If it still moves, remake the bed and check Twin versus Twin XL, or King versus California King. Do not stretch the fabric to invent a fit.</p>
<p>Choose the matching variant on the {link(p, "Volas Mattress Topper listing")}.</p>
"""))

# ---- Shoe covers ----
p = SHOE
repairs.append(payload(A + "1010507055453", "how-to-use-waterproof-pvc-shoe-covers",
    "How to Use Volas Waterproof PVC Shoe Covers",
    "Pull the covers over shoes you already wear when you need a listed waterproof, anti-slip outdoor layer.",
    ["waterproof shoe covers", "PVC shoe covers", "how to use shoe covers", "anti-slip shoe covers", "Volas shoe covers", "outdoor shoe protection", "Blue or White covers", "reusable shoe covers", "travel shoe covers", "over shoes"],
    "how to use waterproof shoe covers", p, f"""
<p>The {link(p)} are a PVC layer over shoes you already own, not a replacement pair of shoes.</p>
<p>The listing describes waterproof protection, an enhanced anti-slip grip, reinforced construction, a lightweight travel-friendly build and outdoor use. Colour is the only option: Blue or White. No shoe-size chart is published.</p>
<ol>
<li>Choose Blue or White.</li>
<li>Slide each cover over the shoe.</li>
<li>Keep the anti-slip sole facing the ground.</li>
<li>Take them off before a clean indoor floor if you want that floor to stay cleaner.</li>
</ol>
<p>See the {link(p, "Volas waterproof shoe cover options")}.</p>
"""))

repairs.append(payload(A + "1010507088221", "when-to-wear-anti-slip-shoe-covers",
    "When to Wear Volas Anti-Slip Shoe Covers",
    "Wear them on outdoor ground where you want the listed waterproof layer and extra grip.",
    ["anti-slip shoe covers", "when to wear shoe covers", "waterproof outdoor shoes", "PVC overshoes", "wet ground protection", "Volas shoe covers", "travel footwear", "grip sole", "Blue White covers", "outdoor walking"],
    "when to wear anti-slip shoe covers", p, f"""
<p>Wear the {link(p)} on outdoor ground that is wet or slick, over the shoes you already have.</p>
<p>The page pairs waterproof protection with anti-slip grip and outdoor use. It does not name workplaces, sports or a certified safety rating. Do not treat them as listed safety footwear.</p>
<p>They are less useful indoors, or if the cover cannot fit the shoe, because no size selector is listed.</p>
<p>Pick Blue or White on the {link(p, "Volas shoe cover page")}.</p>
"""))

repairs.append(payload(A + "1010507120989", "how-to-choose-shoe-cover-color",
    "Blue or White Volas PVC Shoe Covers: How to Choose",
    "Colour is the only variant. Both colours share the same waterproof and anti-slip listing.",
    ["shoe cover colour", "blue shoe covers", "white shoe covers", "Volas PVC covers", "waterproof colour options", "choose shoe covers", "outdoor gear colour", "travel shoe covers", "anti-slip covers", "Blue or White"],
    "how to choose shoe cover colour", p, f"""
<p>The {link(p)} come in Blue and White only. The waterproof, anti-slip, reinforced and travel bullets are written for the product, not as separate specs per colour.</p>
<p>Choose the colour you will actually pack. The listing does not say one colour grips better or weighs less.</p>
<p>Select Blue or White on the {link(p, "Volas shoe cover colour options")}.</p>
"""))

repairs.append(payload(A + "1010507153757", "how-to-pack-travel-shoe-covers",
    "How to Pack Volas Travel-Friendly PVC Shoe Covers",
    "Fold the lightweight covers into a bag so you can add a waterproof outdoor layer without a second pair of shoes.",
    ["pack shoe covers", "travel shoe covers", "lightweight PVC covers", "waterproof travel gear", "Volas shoe covers", "packing list", "outdoor travel", "Blue White pair", "reusable covers", "compact footwear"],
    "how to pack travel shoe covers", p, f"""
<p>The {link(p)} listing calls the product lightweight and travel-friendly. Pack them as a cover for shoes you already brought.</p>
<p>No pouch or packed size is listed. Fold the pair so they lie flat. Keep them away from sharp objects that can stress PVC.</p>
<p>Put them on for the outdoor stretch, then pack them again so the rest of the bag stays cleaner.</p>
<p>Choose a colour on the {link(p, "Volas waterproof shoe covers page")}.</p>
"""))

repairs.append(payload(A + "1010507186525", "what-waterproof-shoe-covers-protect",
    "What Volas Waterproof Shoe Covers Protect",
    "They are listed as 100% waterproof protection over the shoes you already wear outdoors. No depth rating is published.",
    ["waterproof shoe protection", "PVC shoe covers", "protect shoes from rain", "outdoor shoe covers", "Volas waterproof covers", "anti-slip layer", "wet ground", "reinforced PVC", "Blue White covers", "shoe cover use"],
    "what waterproof shoe covers protect", p, f"""
<p>The {link(p)} page leads with 100% waterproof protection. The cover is the layer between outdoor wet ground and the shoe underneath.</p>
<p>No water-depth, temperature or chemical rating is listed. Stay with ordinary outdoor use as written. They cover the shoe; sock height is not specified.</p>
<p>Review the {link(p, "Volas waterproof shoe covers")} if a cover layer is what you want.</p>
"""))

repairs.append(payload(A + "1010507219293", "how-to-put-on-pvc-shoe-covers",
    "How to Put On and Take Off Volas PVC Shoe Covers",
    "Slide each cover over the shoe, settle the sole, then pull them off as a pair.",
    ["put on shoe covers", "take off shoe covers", "PVC overshoes", "Volas shoe covers", "how to wear shoe covers", "anti-slip sole", "Blue or White", "outdoor how-to", "waterproof covers", "pull-on covers"],
    "how to put on PVC shoe covers", p, f"""
<p>The {link(p)} have no listed zip or snap. Put them on over shoes you are already wearing.</p>
<ol>
<li>Hold the opening and slide the cover over the toe, then the rest of the shoe.</li>
<li>Straighten the cover so the anti-slip bottom faces down.</li>
<li>To remove, pull from the heel and keep dirt on the outside.</li>
</ol>
<p>If a shoe is too bulky, do not tear the cover. No size option is listed.</p>
<p>See the {link(p, "Volas PVC shoe covers")} to choose Blue or White.</p>
"""))

repairs.append(payload(A + "1010507252061", "pvc-shoe-covers-for-outdoor-use",
    "Using Volas PVC Shoe Covers Outdoors",
    "The listing says they are designed for outdoor adventures. Wear them for that stretch, then take them off.",
    ["outdoor shoe covers", "PVC shoe covers outdoor", "waterproof walking", "Volas outdoor covers", "anti-slip outdoor", "travel adventures", "reinforced covers", "Blue White outdoor", "wet path protection", "reusable overshoes"],
    "PVC shoe covers for outdoor use", p, f"""
<p>The {link(p)} listing ends with outdoor adventures. The rest of the page tells you what the layer is: waterproof, anti-slip, reinforced and light enough to carry.</p>
<p>Put them on at the start of the wet or messy stretch and take them off before a clean indoor floor or car. The page does not grade trails or certify workplace use.</p>
<p>Read the {link(p, "Volas shoe cover details")} and choose a colour.</p>
"""))

repairs.append(payload(A + "1010507284829", "what-reinforced-shoe-covers-add",
    "What “Reinforced” Means on Volas PVC Shoe Covers",
    "The listing says durable reinforced construction. It does not publish a thickness or lab score.",
    ["reinforced shoe covers", "durable PVC covers", "Volas shoe covers", "waterproof reinforced", "anti-slip construction", "outdoor durability", "travel PVC", "Blue White covers", "shoe cover materials", "buying guide"],
    "what reinforced shoe covers add", p, f"""
<p>The {link(p)} listing includes durable reinforced construction alongside waterproof and anti-slip language.</p>
<p>That is a construction claim, not a puncture-proof or industrial rating. No thickness or wear-cycle number is published. Blue and White share the same wording.</p>
<p>If you want that listed combination, open the {link(p, "Volas reinforced PVC shoe covers")}.</p>
"""))

repairs.append(payload(A + "1010507317597", "who-waterproof-shoe-covers-are-for",
    "Who Volas Waterproof Shoe Covers Are For",
    "They suit someone who wants a packable waterproof outdoor layer over existing shoes, and can accept colour-only options.",
    ["who needs shoe covers", "waterproof shoe covers UK", "Volas PVC covers", "reusable shoe covers", "outdoor walkers", "travel shoppers", "anti-slip covers", "Blue or White", "no size chart", "buying guide"],
    "who waterproof shoe covers are for", p, f"""
<p>The {link(p)} are for someone who already has shoes and wants a listed outdoor cover.</p>
<p>A good match: wet or slick outdoor ground, waterproof and anti-slip language in one product, and Blue or White is acceptable. A weaker match: you need a published size system or certified protective footwear. Those are not listed.</p>
<p>The page does not say disposable. Reinforced construction and travel use read as a cover you keep. No reuse count is given.</p>
<p>Open the {link(p, "Volas shoe cover page")} if that profile is you.</p>
"""))

repairs.append(payload(A + "1010507350365", "how-to-store-pvc-shoe-covers",
    "How to Store Volas PVC Shoe Covers After Outdoor Use",
    "Let them dry, keep dirt on the outside, and store Blue or White as a pair. No wash cycle is listed.",
    ["store shoe covers", "dry PVC covers", "Volas shoe covers", "after outdoor use", "shoe cover care", "waterproof gear storage", "Blue White pair", "travel packing", "PVC care", "reusable covers"],
    "how to store PVC shoe covers", p, f"""
<p>The {link(p)} listing does not include a wash cycle. After use, pull them off, keep dirt on the outside, and let the PVC dry before you bag them.</p>
<p>Store them as a pair, away from sharp items. Do not add bleach or high-heat steps that are not written.</p>
<p>Return to the {link(p, "Volas shoe cover options")} if you want the other colour.</p>
"""))

# ---- Nursing cover ----
p = NURSE
repairs.append(payload(A + "1010507383133", "how-to-wear-a-breastfeeding-cover",
    "How to Wear the Volas Breastfeeding Cover",
    "Put the poncho-style cover on over your head so the listed generous size can sit as full coverage while you nurse.",
    ["nursing cover", "breastfeeding cover", "how to wear a nursing cover", "Volas Breastfeeding", "full coverage", "muslin cover", "poncho nursing cover", "Beige Black Grey", "best sellers", "feeding cover"],
    "how to wear a breastfeeding cover", p, f"""
<p>The {link(p)} listing describes a generous size for full coverage, breathable muslin and a lightweight cover you can carry. Photos show a loose poncho with a round neckline.</p>
<ol>
<li>Choose Beige, Black or Gray.</li>
<li>Slip the neckline over your head.</li>
<li>Let the fabric fall over the shoulders and bring the front where you need coverage.</li>
</ol>
<p>Colour is the only listed option. The five uses behind the 5-in-1 line are not named on the page.</p>
<p>See the {link(p, "Volas Breastfeeding cover options")}.</p>
"""))

repairs.append(payload(A + "1010507415901", "what-5-in-1-breastfeeding-cover-means",
    "What the Volas 5-in-1 Breastfeeding Cover Listing Tells You",
    "The page calls it a versatile 5-in-1 design but does not name the five uses. Shop the features that are written down.",
    ["5-in-1 nursing cover", "breastfeeding cover features", "Volas Breastfeeding", "muslin nursing cover", "machine washable cover", "full coverage", "lightweight nursing cover", "product listing", "Beige Black Gray", "nursing cape"],
    "what a 5-in-1 breastfeeding cover means", p, f"""
<p>The first bullet on the {link(p)} page says versatile 5-in-1 multi-use design. The same page does not list those five uses.</p>
<p>What you can verify: poncho-style photos, breathable muslin wording, generous full coverage, lightweight carry, machine-wash care, and Beige, Black or Gray. Nursing coverage is the use implied by the title.</p>
<p>Do not treat 5-in-1 as a hidden instruction manual.</p>
<p>View the {link(p, "Volas Breastfeeding details")} if those written features are enough.</p>
"""))

repairs.append(payload(A + "1010507448669", "how-to-choose-breastfeeding-cover-color",
    "Beige, Black or Gray: Choosing a Volas Nursing Cover Colour",
    "The three colours share the same muslin, coverage and machine-wash listing.",
    ["nursing cover colour", "beige nursing cover", "black nursing cover", "grey nursing cover", "Volas Breastfeeding", "choose cover colour", "muslin colours", "full coverage cover", "best sellers", "feeding cover"],
    "how to choose breastfeeding cover colour", p, f"""
<p>The {link(p)} product offers Beige, Black and Gray. That is the only option name.</p>
<p>Colour changes how the cover looks with clothes you already wear. Coverage, muslin and machine-wash language stay the same. The main lifestyle photo shows beige; the other two colours are still listed variants.</p>
<p>Choose a colour on the {link(p, "Volas Breastfeeding product page")}.</p>
"""))

repairs.append(payload(A + "1010507481437", "how-muslin-breastfeeding-covers-feel",
    "How the Volas Muslin Breastfeeding Cover Is Described",
    "The listing says ultra-soft, breathable muslin in a generous, lightweight poncho shape. No fabric weight is published.",
    ["muslin nursing cover", "breathable breastfeeding cover", "soft muslin", "Volas Breastfeeding", "lightweight cover", "poncho feel", "full coverage", "nursing fabric", "Beige Black Gray", "feeding cover"],
    "how muslin breastfeeding covers feel", p, f"""
<p>The {link(p)} listing calls the fabric ultra-soft and breathable muslin. Photos show a loose, textured poncho.</p>
<p>No thread count, lining note or season rating is listed. Soft and breathable language is about wearing a layer, not a medical result. The photos look like an opaque garment on the model; sheerness is not discussed.</p>
<p>Read the {link(p, "Volas Breastfeeding cover listing")} and look at the shape before you choose a colour.</p>
"""))

repairs.append(payload(A + "1010507514205", "how-to-wash-breastfeeding-cover",
    "How to Wash the Volas Breastfeeding Cover",
    "The listing says machine washable. It does not publish temperature, cycle or dryer settings.",
    ["wash nursing cover", "machine washable nursing cover", "muslin cover care", "Volas Breastfeeding", "breastfeeding cover wash", "easy care cover", "Beige Black Gray", "lightweight muslin", "nursing cover UK", "care guide"],
    "how to wash a breastfeeding cover", p, f"""
<p>The {link(p)} listing says machine washable for effortless care. That is the only care claim.</p>
<p>Wash it in a machine when it needs it. Do not add bleach, iron or tumble-dry rules that are not written. Colour does not change the care line.</p>
<p>Open the {link(p, "Volas Breastfeeding page")} to pick a colour.</p>
"""))

repairs.append(payload(A + "1010507546973", "how-to-get-full-coverage-nursing-cover",
    "How to Get Full Coverage From the Volas Nursing Cover",
    "Use the listed generous poncho shape. Spread the fabric evenly; no clips or measurements are listed.",
    ["full coverage nursing cover", "generous nursing cover", "breastfeeding privacy", "Volas Breastfeeding", "poncho coverage", "how to cover while nursing", "muslin cover", "Beige Black Gray", "feeding in public", "nursing cape"],
    "how to get full coverage from a nursing cover", p, f"""
<p>The {link(p)} page says generous size for full coverage. Photos show a wide poncho over the torso.</p>
<p>Put the neckline on, spread both sides evenly and bring the front panel where you need it. There is no listed length, clip or weighted hem. If coverage feels short, smooth the fabric rather than pulling one corner only.</p>
<p>Check the {link(p, "Volas Breastfeeding cover")} and choose a colour.</p>
"""))

repairs.append(payload(A + "1010507579741", "how-to-pack-a-nursing-cover",
    "How to Pack the Volas Lightweight Nursing Cover",
    "Fold the unstructured poncho into the bag you already carry. No case is listed.",
    ["pack nursing cover", "lightweight breastfeeding cover", "travel nursing cover", "Volas Breastfeeding", "changing bag", "easy to carry", "muslin fold", "full coverage", "machine washable", "everyday carry"],
    "how to pack a nursing cover", p, f"""
<p>The {link(p)} listing says lightweight and easy to carry anywhere. Fold the poncho after it is dry and keep it in the bag you already use.</p>
<p>No packed size or pouch is listed. One cover in Beige, Black or Gray is a complete product.</p>
<p>Choose a colour on the {link(p, "Volas Breastfeeding product page")}.</p>
"""))

repairs.append(payload(A + "1010507645277", "who-a-breastfeeding-cover-is-for",
    "Who the Volas Breastfeeding Cover Is For",
    "It suits someone who wants listed full coverage, muslin, machine-wash care and a lightweight layer in three colours.",
    ["who needs a nursing cover", "breastfeeding cover UK", "Volas Breastfeeding", "new parents", "muslin cover", "full coverage", "best sellers", "lightweight nursing cover", "Beige Black Gray", "buying guide"],
    "who a breastfeeding cover is for", p, f"""
<p>The {link(p)} product is a cover, based on the title, the coverage bullet and the poncho photos.</p>
<p>It may suit you if you want loose full-coverage fabric, muslin and machine-wash care, and three colours are enough. It is a weaker fit if you need a named five-use list, numeric measurements, or listed clips.</p>
<p>It is also in Best sellers. That is store placement, not a proof of a result.</p>
<p>View the {link(p, "Volas Breastfeeding cover")} if that is the product you need.</p>
"""))

repairs.append(payload(A + "1010507710813", "how-to-put-on-nursing-poncho-cover",
    "How to Put On the Volas Poncho-Style Nursing Cover",
    "The photos show a closed poncho. Hold the neckline open and lower it over your head.",
    ["nursing poncho", "put on nursing cover", "breastfeeding poncho", "Volas Breastfeeding", "round neckline", "full coverage", "muslin poncho", "how to put on", "Beige Black Gray", "feeding cover"],
    "how to put on a nursing poncho cover", p, f"""
<p>Photos for {link(p)} show a poncho: round neck, wide body, no listed buttons.</p>
<ol>
<li>Hold the neckline open.</li>
<li>Lower it over your head.</li>
<li>Let the fabric drop over both shoulders.</li>
<li>Check the front panel for the listed full coverage.</li>
</ol>
<p>Snaps, a waist tie and a neck measurement are not listed.</p>
<p>Choose a colour on the {link(p, "Volas Breastfeeding page")}.</p>
"""))

repairs.append(payload(A + "1010507743581", "breastfeeding-cover-for-everyday-carry",
    "Carrying the Volas Breastfeeding Cover on Everyday Outings",
    "Keep the lightweight cover in your usual bag so listed coverage is available when you need it.",
    ["everyday nursing cover", "breastfeeding cover bag", "Volas Breastfeeding", "lightweight muslin", "out and about", "changing bag cover", "machine washable", "full coverage", "Beige Black Gray", "nursing cover UK"],
    "breastfeeding cover for everyday carry", p, f"""
<p>The {link(p)} listing says the cover is lightweight and easy to carry anywhere. Everyday carry means it lives in the bag you already take out, then comes out when you need coverage.</p>
<p>Wash it when needed, fold it dry, and put it on as a poncho-style layer. You do not need an unlisted travel case.</p>
<p>Open the {link(p, "Volas Breastfeeding page")} when you want to add it to that bag.</p>
"""))

# ---- Vitality ----
p = VITAL
repairs.append(payload(A + "1010507776349", "how-to-wear-vitality-magicpro-2-0",
    "How to Wear the Volas Vitality MagicPro 2.0",
    "Place the U-shaped device around the neck with the padded contacts inward and the buttons reachable. This is a home comfort product, not a treatment plan.",
    ["wearable neck massager", "how to wear a neck massager", "Volas Vitality MagicPro 2.0", "U-shaped neck device", "home neck massager", "neck comfort device", "padded contacts", "side buttons", "wearable massager", "home use"],
    "how to wear Vitality MagicPro 2.0", p, f"""
<p>The {link(p)} photos show a U-shaped wearable that sits around the neck. The listing calls it small and convenient for everyday home comfort.</p>
<p>Hold the open side forward, lower the curve onto your shoulders, and keep the padded contacts inward. Leave the three side buttons where you can reach them. There is no listed buckle or size option.</p>
<p>Marketing lines about discomfort, recovery and neck movement are not used here as medical results.</p>
<p>Review the {link(p, "Volas Vitality MagicPro 2.0 details")} before the first use.</p>
"""))

repairs.append(payload(A + "1010507841885", "how-to-use-magicpro-2-0-controls",
    "How to Use the Vitality MagicPro 2.0 Controls",
    "The photos show three side buttons. The listing does not name each button or a mode list.",
    ["neck massager controls", "MagicPro 2.0 buttons", "Volas Vitality", "how to use neck massager", "wearable controls", "home comfort device", "U-shaped massager", "device buttons", "neck wearable", "product guide"],
    "how to use MagicPro 2.0 controls", p, f"""
<p>The {link(p)} image shows three circular buttons on one arm of the frame. The written listing does not name them.</p>
<p>Seat the device first, then use those buttons. Do not invent mode, timer or charging labels that are not on the page. If a booklet in the box names the buttons, follow that booklet.</p>
<p>Open the {link(p, "Volas Vitality MagicPro 2.0 listing")} for the product photos.</p>
"""))

repairs.append(payload(A + "1010507940189", "what-a-neck-comfort-device-is-for",
    "What the Volas Vitality Neck Device Is For",
    "It is listed as a small home comfort wearable for the neck. This guide does not treat it as medical treatment.",
    ["neck comfort device", "home neck massager", "Volas Vitality MagicPro 2.0", "wearable neck device", "everyday home comfort", "relaxation at home", "U-shaped massager", "not a medical device", "buying guide", "neck wearable"],
    "what a wearable neck comfort device is for", p, f"""
<p>The {link(p)} is a wearable neck device. The clearest non-medical line on the page is everyday home comfort.</p>
<p>Use it at home as a compact wearable. Do not use the discomfort or recovery bullets as proven clinical results. If you have a neck injury, ask a clinician.</p>
<p>There is one default variant. Battery, charger and mode specs are not published.</p>
<p>See the {link(p, "Volas Vitality MagicPro 2.0")} if that home-comfort setup is what you want.</p>
"""))

repairs.append(payload(A + "1010507972957", "how-to-place-magicpro-neck-device",
    "How to Place the Vitality MagicPro 2.0 on Your Neck",
    "Centre the U so both sides sit evenly, with inner pads inward. No neck-size range is listed.",
    ["place neck massager", "neck massager position", "Volas Vitality", "MagicPro contacts", "U-shaped fit", "padded nodes", "wearable placement", "home neck device", "even fit", "setup guide"],
    "how to place the MagicPro neck device", p, f"""
<p>Photos of the {link(p)} show inner padded contacts and rounded contacts on the upper arms.</p>
<p>Keep the open U even, pads inward, and the button panel reachable. The listing does not give a neck-circumference range. Do not bend the arms to invent a custom fit.</p>
<p>Look at the {link(p, "Volas Vitality MagicPro 2.0 images")} to see the contact layout.</p>
"""))

repairs.append(payload(A + "1010508005725", "when-to-use-a-neck-comfort-device",
    "When to Use the Volas Vitality MagicPro 2.0 at Home",
    "Use it during quiet, seated home time. No session length is listed.",
    ["when to use a neck massager", "home neck massager", "Volas Vitality MagicPro 2.0", "rest time", "seated use", "everyday comfort", "wearable session", "quiet use", "compact device", "how-to"],
    "when to use a neck comfort device", p, f"""
<p>The {link(p)} listing frames the device as everyday home comfort and mentions resting. Sit still enough to keep the U-shaped frame in place.</p>
<p>The page does not say to use it while driving or as a substitute for medical care. No minute count is listed. Follow any booklet in the box rather than an invented timer.</p>
<p>Read the {link(p, "Volas Vitality MagicPro 2.0 page")} for the wearable shape.</p>
"""))

repairs.append(payload(A + "1010508071261", "how-to-store-neck-comfort-device",
    "How to Store the Volas Vitality MagicPro 2.0",
    "Set it on a dry, stable surface. No case, charger or waterproof rating is listed.",
    ["store neck massager", "neck device storage", "Volas Vitality", "MagicPro 2.0 care", "home storage", "compact wearable", "U-shaped device", "no case listed", "dry storage", "setup"],
    "how to store a neck comfort device", p, f"""
<p>The {link(p)} page does not list a case, charger type or battery size.</p>
<p>Take it off, set it on a dry stable surface, and keep the button panel off a table edge. No waterproof rating is listed, so keep it away from water. If a cable arrives in the box, follow that hardware.</p>
<p>Confirm the same device on the {link(p, "Volas Vitality MagicPro 2.0 product page")}.</p>
"""))

repairs.append(payload(A + "1010508104029", "who-a-neck-comfort-device-is-for",
    "Who the Volas Vitality MagicPro 2.0 Is For",
    "It suits a home shopper who wants a wearable neck device and can work from photos plus a short comfort listing.",
    ["who needs a neck massager", "Volas Vitality MagicPro 2.0", "home comfort shopper", "wearable neck device", "compact massager", "default variant", "no size range", "buying guide", "U-shaped wearable", "everyday device"],
    "who a neck comfort device is for", p, f"""
<p>The {link(p)} is for someone who wants a U-shaped neck wearable at home and accepts a single default variant.</p>
<p>It is a weaker fit if you need a listed neck-size range, published battery specs, or a medical treatment. Look at the photos and the home-comfort sentence. Ignore unverified outcome claims for the buying decision.</p>
<p>See the {link(p, "Volas Vitality MagicPro 2.0")}.</p>
"""))

repairs.append(payload(A + "1010508169565", "how-to-put-on-u-shaped-neck-device",
    "How to Put On the U-Shaped Vitality Neck Device",
    "Lower the open U onto your shoulders, then use the side buttons. Lift it up and forward to take it off.",
    ["put on neck massager", "U-shaped neck device", "Volas Vitality", "MagicPro 2.0 setup", "wearable how-to", "shoulder placement", "take off massager", "home device", "button panel", "fit limits"],
    "how to put on a U-shaped neck device", p, f"""
<p>Putting on the {link(p)} follows the open U in the photos. There is no listed zipper or clasp.</p>
<p>Hold the padded contacts toward your neck, bring the open side forward, and lower the curve onto your shoulders. Check both sides before you use the buttons. To remove it, lift the U upward and forward.</p>
<p>No size option is listed. If it will not rest evenly, this product may not match your neck shape.</p>
<p>Return to the {link(p, "Volas Vitality MagicPro 2.0 page")} for the photos.</p>
"""))

repairs.append(payload(A + "1010508202333", "what-magicpro-2-0-photos-show",
    "What the Vitality MagicPro 2.0 Photos Show",
    "The photos show a white U-shaped wearable with padded contacts, rounded upper contacts and three side buttons.",
    ["MagicPro 2.0 photos", "neck massager appearance", "Volas Vitality", "what you get", "U-shaped wearable", "white neck device", "product photos", "buying visual", "side port", "home device"],
    "what MagicPro 2.0 photos show", p, f"""
<p>The written {link(p)} listing is short. The photos carry most of the product identity.</p>
<p>You can see a white U-shaped frame, two inner padded contacts, two rounded upper contacts, three side buttons, and a small side opening. The listing does not name that opening as a specific charger. The photos do not prove battery size, modes or a medical result.</p>
<p>Look through the {link(p, "Volas Vitality MagicPro 2.0 image set")} before you decide.</p>
"""))

repairs.append(payload(A + "1010508235101", "how-to-use-neck-device-at-a-desk",
    "Using the Volas Vitality MagicPro 2.0 While Sitting",
    "Sit still, put the device on, and use the side controls. The listing says home comfort, not office productivity.",
    ["neck massager at desk", "seated neck device", "Volas Vitality", "home desk use", "MagicPro 2.0", "quiet sitting", "wearable at rest", "how to use", "U-shaped frame", "home comfort"],
    "how to use a neck comfort device at a desk", p, f"""
<p>A seated home setting is one place the {link(p)} can stay in place. The listing does not name office use.</p>
<p>Sit with support if you can, put the U on evenly, and reach the buttons without twisting the frame. The page does not list a timer or call this a productivity tool.</p>
<p>View the {link(p, "Volas Vitality MagicPro 2.0")} and confirm the shape.</p>
"""))

# ---- Fan ----
p = FAN
repairs.append(payload(A + "1010508267869", "how-to-use-bladeless-mini-fan",
    "How to Use the Volas Bladeless Mini Fan",
    "Charge it over USB, choose White, Green or Pink, and use it as a compact personal fan.",
    ["bladeless mini fan", "portable USB fan", "how to use a mini fan", "Volas mini fan", "personal cooling", "rechargeable fan", "White Green Pink", "quiet fan", "travel fan", "Electrics"],
    "how to use a bladeless mini fan", p, f"""
<p>The {link(p)} is listed as a bladeless, quiet, USB-rechargeable compact personal fan. It is in the Electrics collection.</p>
<ol>
<li>Choose White, Green or Pink.</li>
<li>Charge it with USB. The page does not name a cable type beyond USB.</li>
<li>Set it on a stable surface or hold it as a personal fan. No clip or stand spec is listed.</li>
</ol>
<p>No speed list or runtime is published. Whisper-quiet is claimed without a decibel number.</p>
<p>Pick a colour on the {link(p, "Volas bladeless mini fan page")}.</p>
"""))

repairs.append(payload(A + "1010508300637", "how-to-choose-mini-fan-color",
    "White, Green or Pink: Choosing a Volas Mini Fan Colour",
    "Colour is the only option. USB charging and the quiet personal-cooling listing stay the same.",
    ["mini fan colour", "pink USB fan", "green portable fan", "white bladeless fan", "Volas mini fan", "choose fan colour", "personal fan", "Electrics", "travel fan colours", "rechargeable fan"],
    "how to choose mini fan colour", p, f"""
<p>Colour is the only selector on the {link(p)}. The values are White, Green and Pink.</p>
<p>Colour changes the look you carry. It does not add a second motor or a different noise claim. There is no black option and no charge-time difference by colour.</p>
<p>Open the {link(p, "Volas mini fan colour options")}.</p>
"""))

repairs.append(payload(A + "1010508333405", "how-usb-rechargeable-mini-fans-work",
    "How the Volas USB Rechargeable Mini Fan Is Meant to Be Used",
    "Charge it over USB, then use it as a compact bladeless personal fan. Runtime is not listed.",
    ["USB rechargeable fan", "how USB fans work", "Volas mini fan", "everyday portable fan", "personal cooling", "bladeless USB", "charge a mini fan", "Electrics", "low-energy fan", "travel charging"],
    "how USB rechargeable mini fans work", p, f"""
<p>The {link(p)} title and bullets both say USB rechargeable. Everyday use means charge the fan, then take the compact body with you.</p>
<p>Runtime hours and charge minutes are not on the page. A cable is not listed in the box contents. Low-energy personal cooling is the wording to shop by, without a number.</p>
<p>See the {link(p, "Volas USB rechargeable mini fan")} in Electrics.</p>
"""))

repairs.append(payload(A + "1010508366173", "when-a-quiet-mini-fan-helps",
    "When the Volas Quiet Mini Fan Is Listed For Work or Sleep",
    "The listing says whisper-quiet performance for work and sleep. Use it as personal airflow, not a room fan.",
    ["quiet mini fan", "fan for sleep", "desk fan", "Volas bladeless fan", "whisper-quiet fan", "personal cooling", "USB night fan", "work fan", "Electrics", "portable quiet fan"],
    "when a quiet mini fan helps", p, f"""
<p>One bullet on the {link(p)} says whisper-quiet performance for work and sleep. Aim it at the space you occupy.</p>
<p>It is not listed as a whole-room cooler or a ceiling-fan replacement. No decibel rating or sleep timer is published. Charge it before you rely on it through a work block or overnight, because runtime is not listed.</p>
<p>Open the {link(p, "Volas mini fan listing")} and choose a colour.</p>
"""))

repairs.append(payload(A + "1010508398941", "how-to-pack-a-travel-mini-fan",
    "How to Pack the Volas Compact Travel Mini Fan",
    "Pack the fan and a USB power source. No travel case is listed.",
    ["travel mini fan", "pack a portable fan", "compact USB fan", "Volas bladeless fan", "holiday fan", "lightweight cooling", "White Green Pink", "Electrics", "USB travel", "personal fan"],
    "how to pack a travel mini fan", p, f"""
<p>The {link(p)} listing says compact and lightweight for travel convenience.</p>
<p>Pack the fan in the colour you chose and a USB power source. The exact plug shape is not named beyond USB. Keep the compact body where heavier items will not crush it. Airline rules are not on the product page.</p>
<p>Choose a colour on the {link(p, "Volas travel mini fan page")}.</p>
"""))

repairs.append(payload(A + "1010508431709", "what-a-bladeless-mini-fan-changes",
    "What “Bladeless” Means on the Volas Mini Fan",
    "Bladeless is a listed housing choice. It is still a compact personal fan.",
    ["bladeless fan", "bladeless design", "Volas mini fan", "personal fan housing", "safe cooling design", "USB bladeless", "portable cooling", "Electrics", "quiet personal fan", "buying guide"],
    "what a bladeless mini fan changes", p, f"""
<p>The first bullet on the {link(p)} says safe and innovative bladeless cooling design.</p>
<p>That changes the housing you hold. It does not change the job: compact personal cooling, USB charging, and White, Green or Pink. The word safe is product copy, not a published certification. No airflow CFM is listed.</p>
<p>Compare the look on the {link(p, "Volas bladeless mini fan page")}.</p>
"""))

repairs.append(payload(A + "1010508464477", "who-a-personal-mini-fan-is-for",
    "Who the Volas Personal Mini Fan Is For",
    "It suits someone who wants compact USB personal cooling, not a room air system.",
    ["personal mini fan", "who needs a USB fan", "Volas portable fan", "desk cooling", "travel shoppers", "Electrics", "quiet personal fan", "bladeless USB", "White Green Pink", "buying guide"],
    "who a personal mini fan is for", p, f"""
<p>The {link(p)} is a personal device: compact, USB rechargeable and listed as low-energy personal cooling.</p>
<p>It may suit you if you want airflow for one person and can charge a USB device. It is a weaker fit if you need listed runtime, wattage, a clip or a household tower fan. Those are not on the page.</p>
<p>Choose a colour on the {link(p, "Volas mini fan page")}.</p>
"""))

repairs.append(payload(A + "1010508497245", "how-to-charge-a-usb-mini-fan",
    "How to Charge the Volas USB Mini Fan",
    "Charge it with USB as listed. Voltage, capacity and charge minutes are not published.",
    ["charge USB fan", "rechargeable mini fan", "Volas mini fan", "USB charging", "portable fan battery", "everyday charge", "Electrics", "travel charging", "bladeless fan", "how-to"],
    "how to charge a USB mini fan", p, f"""
<p>The {link(p)} is USB rechargeable. Connect a USB power source and charge it before work, sleep or travel if you do not know the runtime.</p>
<p>The listing does not give voltage, milliamp-hours or a full-in-X-minutes claim. It also does not say whether the fan can run while charging.</p>
<p>Return to the {link(p, "Volas mini fan product page")} to pick White, Green or Pink.</p>
"""))

repairs.append(payload(A + "1010508530013", "low-energy-personal-cooling-mini-fan",
    "What Low-Energy Personal Cooling Means on the Volas Mini Fan",
    "The listing describes one-person USB cooling. It is not a published watt rating or an air conditioner.",
    ["low-energy fan", "personal cooling", "Volas USB fan", "compact cooling", "bladeless personal fan", "Electrics", "quiet USB fan", "travel cooling", "energy wording", "buying guide"],
    "low-energy personal cooling mini fan", p, f"""
<p>The last bullet on the {link(p)} says low-energy personal cooling solution. Read that as scale: one person, USB power, compact body.</p>
<p>No watt figure is published. It is not listed as a substitute for air conditioning. Colour does not change the energy wording.</p>
<p>See the {link(p, "Volas bladeless mini fan")} in Electrics.</p>
"""))

repairs.append(payload(A + "1010508562781", "how-to-use-a-mini-fan-while-traveling",
    "How to Use the Volas Mini Fan While Travelling",
    "Charge it, pack the colour you chose, and use it for listed personal cooling. Airline rules are not on the page.",
    ["travel fan", "mini fan for travel", "Volas portable fan", "USB travel fan", "holiday cooling", "bladeless travel", "compact fan use", "Electrics", "personal cooling", "how-to"],
    "how to use a mini fan while travelling", p, f"""
<p>Travel is a listed use for the {link(p)}: compact, lightweight, USB rechargeable personal cooling.</p>
<p>Charge it before you leave, pack the colour you chose, and recharge with USB when you have power. It remains a personal fan, not a hotel-room air system. Ask the airline about personal electronic fans; that is not on the listing.</p>
<p>Pick White, Green or Pink on the {link(p, "Volas mini fan travel details")}.</p>
"""))

# ---- Chew ----
p = CHEW
repairs.append(payload(A + "1010508595549", "how-to-use-pet-chew-toy-food-dispenser",
    "How to Use the Volas Pet Chew Toy With Food Dispenser",
    "Add treats the dispenser can hold, offer the Red or Green toy, and supervise play. Dental and anxiety claims are not used here.",
    ["treat dispenser toy", "dog chew toy", "food dispenser toy", "Volas pet chew toy", "interactive chew", "Red or Green", "Pets collection", "how to use", "bite-resistant toy", "supervised play"],
    "how to use a pet chew toy with a food dispenser", p, f"""
<p>The {link(p)} is listed as a treat-dispensing, bite-resistant, interactive toy. It is in the Pets collection. Colours are Red and Green.</p>
<ol>
<li>Choose Red or Green.</li>
<li>Add treats or kibble that can move through the dispenser. No treat size is named.</li>
<li>Offer the toy and watch your pet.</li>
</ol>
<p>Dental-health and anxiety bullets are not treated as verified results here. Bite-resistant is listed; indestructible is not.</p>
<p>See the {link(p, "Volas pet chew toy options")} and the Pets collection.</p>
"""))

repairs.append(payload(A + "1010508628317", "how-to-choose-chew-toy-color",
    "Red or Green: Choosing a Volas Chew Toy Colour",
    "Colour is the only option. Both colours share the treat dispenser listing.",
    ["chew toy colour", "red dog toy", "green chew toy", "Volas treat dispenser", "pet toy colours", "interactive toy", "Pets collection", "bite-resistant toy", "choose toy colour", "food dispenser"],
    "how to choose chew toy colour", p, f"""
<p>The {link(p)} has one option: Color, Red or Green.</p>
<p>Colour changes how easy the toy is to see. It does not add a second dispenser system. Durability language is written for the product, not per colour.</p>
<p>Open the {link(p, "Volas chew toy colour options")}.</p>
"""))

repairs.append(payload(A + "1010508661085", "how-a-treat-dispensing-chew-toy-works",
    "How the Volas Treat-Dispensing Chew Toy Works",
    "You add food. The pet chews or moves the toy. Treats can come out. Capacity is not listed.",
    ["treat dispensing toy", "how chew dispensers work", "Volas pet chew toy", "interactive play", "kibble dispenser", "Pets collection", "Red Green toy", "supervised chewing", "food puzzle", "buying guide"],
    "how a treat dispensing chew toy works", p, f"""
<p>The {link(p)} combines a chew body with a food dispenser. Interactive play is the third listed idea.</p>
<p>Fill it, offer it, and let movement release treats. The page does not diagram the opening or name a capacity. Stop if the toy is damaged.</p>
<p>It is not listed as a slow-feeder pad. Ask a veterinarian if you need diet advice.</p>
<p>See the toy on the {link(p, "Volas chew toy page")}.</p>
"""))

assert len(repairs) == 53, len(repairs)
handles = [r["handle"] for r in repairs]
assert len(handles) == len(set(handles))

index = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\article-index.json").read_text(encoding="utf-8"))
old_by_id = {x["id"]: x for x in index}

manifest = []
for i, rec in enumerate(repairs, start=1):
    old = old_by_id[rec["id"]]
    rec["old_title"] = old["title"]
    path = OUT / f"update-{i:02d}.json"
    path.write_text(json.dumps({"id": rec["id"], "article": rec["article"]}, ensure_ascii=False, indent=2), encoding="utf-8")
    manifest.append({
        "file": path.name,
        "id": rec["id"],
        "old_title": old["title"],
        "new_title": rec["article"]["title"],
        "handle": rec["handle"],
        "product": rec["product"],
        "product_url": rec["product_url"],
        "keyword": rec["keyword"],
        "tags": rec["article"]["tags"],
        "image": rec["article"]["image"]["url"],
        "public_url": f"https://www.volas.net/blogs/product-guides/{rec['handle']}",
    })
    print(f"{i:02d}", rec["handle"], "tags", len(rec["article"]["tags"]))

Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\repair-manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("wrote", len(repairs), "update files")
