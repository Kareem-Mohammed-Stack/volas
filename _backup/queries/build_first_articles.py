import json
from pathlib import Path

BLOG_ID = "gid://shopify/Blog/134276481373"
PRODUCT_ID = "gid://shopify/Product/16426739499357"
PRODUCT_HANDLE = "bamboo-mattress-topper"
PRODUCT_URL = "https://www.volas.net/products/bamboo-mattress-topper"
AUTHOR = {"name": "Volas Editorial Team"}
BATCH = "START-001"
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")

IMG1 = "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Untitleddesign_33.png?v=1786969586"
IMG2 = "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Untitleddesign_31.png?v=1786969586"
IMG3 = "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Untitleddesign_29.png?v=1786969586"

def metafields(slot, keyword):
    return [
        {"namespace": "custom", "key": "content_system", "type": "single_line_text_field", "value": "volas-product-guides"},
        {"namespace": "custom", "key": "related_product_id", "type": "single_line_text_field", "value": PRODUCT_ID},
        {"namespace": "custom", "key": "related_product_handle", "type": "single_line_text_field", "value": PRODUCT_HANDLE},
        {"namespace": "custom", "key": "article_slot", "type": "number_integer", "value": str(slot)},
        {"namespace": "custom", "key": "primary_keyword", "type": "single_line_text_field", "value": keyword},
        {"namespace": "custom", "key": "batch_id", "type": "single_line_text_field", "value": BATCH},
    ]

articles = [
    {
        "blogId": BLOG_ID,
        "title": "How to Choose a Mattress Topper Size Without Replacing Your Mattress",
        "handle": "how-to-choose-mattress-topper-size",
        "author": AUTHOR,
        "isPublished": True,
        "summary": "Match Twin through California King and White or Black before you buy a mattress topper. Keep your current mattress and choose the listed Volas size options.",
        "tags": [
            "Volas Mattress Topper",
            "Mattress toppers",
            "Mattress size guide",
            "Twin to California King",
            "Keep your current mattress",
            "Bedroom shoppers",
            "White or Black",
            "Buying guide",
            "Bedding",
            "Volas",
            "Home",
        ],
        "image": {
            "url": IMG1,
            "altText": "Woman sleeping on a white quilted mattress topper with bamboo printed along the side",
        },
        "body": """
<p>A mattress topper is easiest to buy when you match it to the mattress you already have. The <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> is sold as a way to change the sleep surface without replacing the whole mattress, and it is listed in six sizes and two colors.</p>
<p>This guide uses only the sizes and colors shown on the product page. It does not diagnose sleep problems or promise medical results.</p>
<h2>Start with the mattress you already own</h2>
<p>Measure the mattress, or read the size label on its side. Then choose the matching topper size. The Volas listing includes:</p>
<ul>
<li>Twin</li>
<li>Twin XL</li>
<li>Full</li>
<li>Queen</li>
<li>King</li>
<li>California King</li>
</ul>
<p>Pick the same size as the mattress. A smaller topper leaves edges uncovered. A larger topper can overhang and feel uneven.</p>
<h2>Choose White or Black</h2>
<p>Each size is available in White or Black. That is the only option pair listed besides size. Choose the color that fits the rest of the bedding you already use.</p>
<h2>What the listing actually confirms</h2>
<p>The product is presented as a mattress topper you can add while keeping your current mattress. The storefront shows a quilted white surface in the photos. The written listing does not give thickness, fill type, or wash instructions, so those details are not guessed here.</p>
<h2>A simple size checklist</h2>
<ol>
<li>Confirm the current mattress size.</li>
<li>Select the same size on the product page.</li>
<li>Choose White or Black.</li>
<li>Review the selected variant before checkout.</li>
</ol>
<h2>Common size mistakes</h2>
<ul>
<li>Guessing Queen when the mattress is Full.</li>
<li>Confusing King with California King.</li>
<li>Choosing Twin XL for a standard Twin bed, or the reverse.</li>
</ul>
<h2>When this topper may be a practical choice</h2>
<p>It may suit someone who wants a new sleep surface and prefers not to replace the mattress underneath. It is less useful if you need a size that is not in the list above.</p>
<p>Explore the <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper sizes and color options</a> and choose the combination that matches your current bed.</p>
<h2>FAQ</h2>
<h3>Does the listing include every common mattress size?</h3>
<p>It includes Twin, Twin XL, Full, Queen, King, and California King. Other sizes are not listed.</p>
<h3>Can I keep my current mattress?</h3>
<p>Yes. The product is described as a way to sleep more comfortably without replacing the mattress.</p>
<h3>Are there options besides color and size?</h3>
<p>The listing shows Color and Choose Mattress Size only.</p>
<h2>Conclusion</h2>
<p>Match the topper to the mattress you already have, then choose White or Black. Review the <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> if those listed sizes fit your bed.</p>
""",
        "metafields": metafields(1, "how to choose a mattress topper size"),
    },
    {
        "blogId": BLOG_ID,
        "title": "How to Put a Mattress Topper on Your Current Bed",
        "handle": "how-to-put-on-a-mattress-topper",
        "author": AUTHOR,
        "isPublished": True,
        "summary": "Place a mattress topper on the mattress you already have. Use the listed Volas sizes and colors, then settle the quilted surface before you make the bed.",
        "tags": [
            "Volas Mattress Topper",
            "Mattress toppers",
            "How to put on a topper",
            "Bedroom setup",
            "Keep your current mattress",
            "Quilted sleep surface",
            "Home shoppers",
            "How-to guide",
            "Bedding setup",
            "Volas",
            "Home",
        ],
        "image": {
            "url": IMG2,
            "altText": "Hand pressing into a white quilted mattress topper",
        },
        "body": """
<p>Putting on a mattress topper is a placement task, not a mattress replacement. The <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> is listed as something you add to the mattress you already have.</p>
<p>Use the size you ordered. The listing includes Twin, Twin XL, Full, Queen, King, and California King, in White or Black.</p>
<h2>Clear the bed first</h2>
<ol>
<li>Remove the duvet or comforter, pillows, and fitted sheet.</li>
<li>Check that the bare mattress is the size you selected.</li>
<li>Unpack the topper and let it lie flat on the mattress.</li>
</ol>
<p>If the topper arrived folded, give it time to flatten before you judge the edges. The listing does not state an unboxing time, so wait until the surface looks even.</p>
<h2>Align the edges</h2>
<p>Center the topper so the sides follow the mattress. The photos show a quilted surface. Smooth that surface with your hands so it sits evenly from head to foot.</p>
<p>Do not stretch the topper to cover a larger mattress. If the size does not match, choose the correct variant instead of forcing the fit.</p>
<h2>Make the bed over the topper</h2>
<p>Put the fitted sheet over the topper and mattress together so the sheet holds the topper in place. Add the remaining bedding as usual.</p>
<h2>What this guide does not claim</h2>
<p>The product photos show a soft quilted surface. That is not the same as a measured thickness, a wash method, or a health result. Those details are not in the written listing, so they are omitted here.</p>
<h2>A short placement routine</h2>
<ol>
<li>Strip the bed.</li>
<li>Lay the topper flat and centered.</li>
<li>Smooth the quilted surface.</li>
<li>Add the fitted sheet over both layers.</li>
</ol>
<p>If you still need to choose a size or color, <a href="https://www.volas.net/products/bamboo-mattress-topper">review the Volas Mattress Topper options</a> before you place an order.</p>
<h2>FAQ</h2>
<h3>Should the topper go above or below the fitted sheet?</h3>
<p>Place it on the mattress, then put the fitted sheet over it so the sheet helps keep it in place.</p>
<h3>What if the corners do not match?</h3>
<p>Check that you ordered the same size as the mattress. The listing does not include extra sizes beyond the six named options.</p>
<h2>Conclusion</h2>
<p>Clear the bed, center the topper, and make the bed over it. Then use the <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> in the size that already matches your mattress.</p>
""",
        "metafields": metafields(2, "how to put on a mattress topper"),
    },
    {
        "blogId": BLOG_ID,
        "title": "What a Mattress Topper Changes If You Keep Your Current Mattress",
        "handle": "what-a-mattress-topper-changes",
        "author": AUTHOR,
        "isPublished": True,
        "summary": "A mattress topper adds a new sleep surface while you keep the mattress underneath. See the listed Volas sizes and colors, without unsupported health claims.",
        "tags": [
            "Volas Mattress Topper",
            "Mattress toppers",
            "Sleep surface",
            "Keep existing mattress",
            "Quilted topper",
            "White and Black options",
            "Bedroom shoppers",
            "Product benefits",
            "Bedding",
            "Volas",
            "Home",
        ],
        "image": {
            "url": IMG3,
            "altText": "White quilted mattress topper on a made bed",
        },
        "body": """
<p>The main listed reason to consider the <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> is practical: it adds a sleep surface so you can keep the mattress you already own.</p>
<p>That is different from replacing a mattress. It is also different from a medical claim. This article explains only what the listing and product options confirm.</p>
<h2>The change you can verify</h2>
<p>You keep the mattress. You add a topper on top. The listing describes this as a way to sleep more comfortably without buying a new mattress. Comfort is personal, so the useful fact is the setup: one extra layer, same bed frame, same mattress size.</p>
<h2>Options that change the look and fit</h2>
<p>The product is offered in:</p>
<ul>
<li>White or Black</li>
<li>Twin, Twin XL, Full, Queen, King, or California King</li>
</ul>
<p>Those options change the visible color and whether the topper matches the mattress. They do not add extra undocumented features.</p>
<h2>What the photos show</h2>
<p>The product photos show a quilted, padded surface. Some images include the word bamboo printed on the side. The written description does not list fabric content, thickness, or care steps, so those are not stated as specifications here.</p>
<h2>What this article does not promise</h2>
<p>The product description mentions sleep quality, spine support, and pain-related results. Those statements are not used here because they are medical or outcome claims without supporting evidence in the listing details. If you need medical advice, speak with a clinician. This page is only about the product setup and options.</p>
<h2>Who this setup may suit</h2>
<ul>
<li>Someone whose mattress size matches one of the six listed sizes</li>
<li>Someone who wants a new surface and prefers not to replace the mattress</li>
<li>Someone choosing between a white or black topper</li>
</ul>
<p>Explore the <a href="https://www.volas.net/products/bamboo-mattress-topper">complete Volas Mattress Topper details and available options</a> if that setup matches what you need.</p>
<h2>FAQ</h2>
<h3>Is a topper the same as a new mattress?</h3>
<p>No. It sits on the mattress you already have.</p>
<h3>Does the listing prove a health result?</h3>
<p>No. This article uses the size, color, and “keep your mattress” setup only.</p>
<h2>Conclusion</h2>
<p>A topper changes the sleep surface while the mattress stays in place. If that is what you want, review the <a href="https://www.volas.net/products/bamboo-mattress-topper">Volas Mattress Topper</a> in the listed sizes and colors.</p>
""",
        "metafields": metafields(3, "what a mattress topper changes"),
    },
]

for i, article in enumerate(articles, start=1):
    payload = {"article": article}
    path = OUT / f"article-{i}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", path.name, article["handle"], "tags", len(article["tags"]))
