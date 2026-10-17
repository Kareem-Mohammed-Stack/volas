import html
import json
import re
import time
from pathlib import Path

import update_articles_factual as up

EXPAND_ROOT = up.ROOT / "expand"
EXPAND_ROOT.mkdir(parents=True, exist_ok=True)
PROGRESS = EXPAND_ROOT / "progress.json"
BRANDS = ("volas", "sollora", "sollorarotating", "vostara", "vostora", "grabora")


def category_name(product: dict) -> str:
    title = re.sub(r"[™®]", "", product.get("title") or "")
    words = [word for word in re.split(r"\s+", title) if word.lower().strip("-") not in BRANDS]
    name = " ".join(words).strip(" -")
    return name or title or "this product"


def verified_section(product: dict) -> str:
    blocks = up.listing_blocks(product)
    title = product.get("title") or "This product"
    parts = [f"<h2>What the {html.escape(title)} listing says</h2>"]
    parts.append(
        f"<p>The details in this section come from the {html.escape(title)} product page. "
        "They are the only product-specific facts used here.</p>"
    )
    if not blocks:
        parts.append("<p>The listing does not publish a long description. Options and photos on the product page are the extra product-specific details available there.</p>")
    else:
        parts.append(up.render_blocks(blocks))
    options = []
    for option in product.get("options") or []:
        values = [value for value in option.get("values") or [] if value and value != "Default Title"]
        if values:
            options.append(f"{option.get('name')}: {', '.join(values)}")
    variants = []
    for variant in (product.get("variants") or {}).get("nodes") or []:
        name = variant.get("title") or ""
        if name and name != "Default Title":
            variants.append(name)
    if options:
        parts.append("<h2>Options published on the product page</h2><ul>")
        parts.extend(f"<li>{html.escape(item)}</li>" for item in options)
        parts.append("</ul>")
    if variants:
        shown = list(dict.fromkeys(variants))[:24]
        parts.append("<h2>Variants published on the product page</h2><ul>")
        parts.extend(f"<li>{html.escape(item)}</li>" for item in shown)
        parts.append("</ul>")
        if len(variants) > len(shown):
            parts.append(f"<p>The listing includes {len(set(variants))} variants. The product page shows the full set.</p>")
    handle = product.get("handle")
    if handle:
        parts.append(f'<p><a href="/products/{html.escape(handle)}">View {html.escape(title)}</a></p>')
    return "\n".join(parts)


def general_sections(category: str, product_title: str, slot: int) -> str:
    c = category
    p = product_title
    angles = [
        (
            f"What people usually mean by a {c}",
            [
                f"Shoppers use the name {c} for a group of products that serve a similar everyday purpose. The name describes the category, not a promise that every item in the category is built the same way. Two listings can share a name and still differ in size, materials, controls, and what is included.",
                f"A useful way to read the category is to separate the job people want done from the claims on a single page. People look for a {c} because they already have a task in mind, such as organising, carrying, cleaning, lighting, resting, playing, or caring for something at home. The task is general. The exact item still has to be checked on its own listing.",
                f"Category names are often broad. A page may lead with the product type and then add words about colour, power source, size, or who it is aimed at. Those extra words matter only when they appear on that product’s page. A general article can explain what the category is for, then point back to the listing for the details that belong to {p}.",
                f"In general, people compare items in the {c} category by reading the title, the description, the option names, and the photos. They also look for what the listing does not say. Missing measurements, missing materials, or missing care notes are not the same as a hidden feature. If a fact is not on the page, it should not be assumed.",
                f"This category guide stays at that level on purpose. It can explain how people shop for a {c}, what questions are normal, and how to use the product page. It does not add a size, fabric, battery, certification, or performance claim for {p}.",
            ],
        ),
        (
            f"Common reasons people shop for a {c}",
            [
                f"People usually start with a situation, not a specification sheet. They may want a {c} for home, for travel, for a desk, for a hobby, or as a spare. Those are common shopping reasons across the category. They do not, by themselves, describe how {p} is made.",
                f"A frequent reason is replacing something that no longer fits the routine. Another is adding a spare so the household is not depending on one item. Another is matching a colour or a size that the shopper already knows they need. The listing is where those choices are either offered or not offered.",
                f"Gift shopping is also common in many categories. A gift buyer often knows the type of product and not the measurements. In that case the useful step is to read the options aloud from the product page: colours, sizes, and variant names. Guessing a fit from the category name is how orders disappoint.",
                f"Some shoppers are comparing a {c} with doing the job another way, such as using a larger tool, a different storage method, or no extra product at all. That comparison is general. It helps a buyer decide whether this type of product is even the right search. It is not a test result for one listing.",
                f"When you write or read a guide, keep those reasons labelled as reasons people shop. Say that {p} is one product in the category, then use its own title, options, and description for anything more specific.",
            ],
        ),
        (
            f"General types you may see in the {c} category",
            [
                f"Retail listings for a {c} often fall into a few broad types. Some are single-purpose. Some are described as multi-purpose. Some are sized or coloured in a range, and some are sold as one fixed version. Those patterns show up across many brands. They are a map of the category, not a diagram of {p}.",
                f"One type is the basic version: the listing describes the main job and little else. Another type adds options, such as colour or size, so the buyer has to choose a variant before ordering. Another type uses photos to show accessories. An accessory is only included when the listing or the variant name says so.",
                f"You may also see compact versions aimed at travel and larger versions aimed at home use. “Compact” and “large” are comparative words. Unless the page gives a measurement, they only tell you how the seller is positioning the item. They are not a hidden dimension.",
                f"Powered and non-powered versions can share a category name. A cable, a battery, a bulb, or a motor belongs to the product only if the description, title, or variant says so. The general fact is that shoppers should look for those words, not that every {c} has them.",
                f"Use the types as a checklist while you read {p}. Ask which type the listing actually matches. If it does not mention a type, do not assign one.",
            ],
        ),
        (
            "Materials and build, in general",
            [
                f"Materials are one of the first things shoppers ask about, and one of the easiest things to get wrong. Across the {c} category, listings may mention fabric, plastic, metal, wood, silicone, foam, or a blend. Any of those can appear in the category. None of them should be assigned to {p} unless that word is on its page.",
                f"A general material note is still useful. Hard materials are often chosen when the item needs to hold a shape. Soft materials are often chosen when the item touches skin, pets, or furniture. Coatings and linings are separate from the main material. A photo can suggest a texture, but a photo is not a lab test, so this guide does not treat colour or shine as a material fact.",
                f"Build quality in everyday shopping usually means seams, edges, closures, and whether replaceable parts are mentioned. Shoppers look for words such as zipper, lid, strap, clip, or cover. If those words are absent, the honest conclusion is that the listing does not describe them, not that the item lacks them or has them.",
                f"Care labels are part of build information too. A category may include items that wipe clean and items that need a gentle wash. The right instruction is the one printed for that product. A general article can only say: look for a care line, and do not copy care advice from a different product.",
                f"For {p}, quote the material words that appear in the title or description and stop there. The rest of this section is category background.",
            ],
        ),
        (
            f"How people typically use a {c}",
            [
                f"Typical use is a pattern, not a manual for one model. People tend to set a {c} up once, then use it in short sessions or leave it in place as part of a room. The pattern depends on the category. Storage stays put. Portable items get packed and unpacked. Lighting is switched on and off. Wearable items are put on and taken off.",
                f"A sensible general habit is to read the listing before the first use, check the variant you ordered, and compare it with the photo for that variant. If the page shows more than one colour or size, the photo on the order should match the variant name. That habit applies to the category as a whole.",
                f"People also learn use from context. An item kept by a door is used on the way in and out. An item kept in a kitchen is used around food prep or washing up. An item kept in a bedroom is used around sleep or getting dressed. Those are placement habits. They do not prove that {p} is designed for every one of those rooms.",
                f"If a category can be used by children or around pets, shoppers usually add supervision as a general rule, especially for small parts, cables, or heat. That is general safety sense. It is not a certification, and it is not a claim that this listing has passed a named test.",
                f"When the listing for {p} describes a specific setup, follow that description. When it does not, keep the how-to language general and say so.",
            ],
        ),
        (
            f"What to look for when choosing a {c}",
            [
                f"Choosing well is mostly careful reading. Start with the product title, then the options, then the description, then the photos. For {p}, those four pieces are the product-specific record. Everything else in a buying guide is there to help you notice what to read.",
                f"In general, shoppers check whether a size, a colour, or a count is an option or just a word in the title. An option can be selected. A word in the title might describe the line and still leave only one version for sale. The variant list settles that question.",
                f"They also check compatibility in a general sense: will this type of product fit the space, the person, the pet, or the routine I have? The category can tell you which kind of fit question is relevant. The measurement, if it exists, has to come from the listing. If it does not, the honest note is that the page does not give that measurement.",
                f"Reviews and photos from other shoppers can show real orders, but they can also show a different variant. Use them as illustrations of the category only when you cannot tie them to the exact variant. Do not turn another shopper’s result into a specification.",
                f"A practical close is a short list you fill in yourself: option chosen, quantity, and any care sentence copied from the page. That list is about your order. It is not an extra feature of the product.",
            ],
        ),
        (
            "Care and storage, as general guidance",
            [
                f"Care advice has to stay general unless the listing prints its own instructions. For a {c}, people commonly keep the item dry if it is not described as washable, keep it out of long direct heat if the page does not discuss heat, and store it where it will not be crushed if it is soft. Those are ordinary household habits, not a care label for {p}.",
                f"Cleaning across this kind of category ranges from a wipe to a full wash. Because that range is wide, copying a wash method from a similar product is a mistake. If {p} names a material and a cleaning method, use that. If it does not, the accurate sentence is that the listing does not give a cleaning method.",
                f"Storage is similar. Folding, hanging, stacking, or packing flat may all be reasonable for different items that share a category name. The photo sometimes shows the item folded or assembled. A photo of the packed shape is still not a weight or a folded measurement.",
                f"Between uses, people often check straps, lids, and cables in a general way so the next use starts without a surprise. That inspection is a habit. It does not mean this product has a strap, a lid, or a cable.",
                f"If you need a care step that the page does not provide, treat it as unknown. General guidance can help you wait for the listing or the packaging, rather than inventing a step.",
            ],
        ),
        (
            "Questions shoppers often ask",
            [
                f"Does every {c} include the same parts? No. In general, included parts are whatever the listing and the variant name itemise. A photo of a styled scene can include objects that are not part of the order.",
                f"Can I assume the size? No. Category names rarely include a measurement that is true for every brand. If {p} prints a size in the title, the description, or a variant, that printed size is the one to use. If it does not, the size is not established by this article.",
                f"Is a general benefit a promise for this item? No. Comfort, strength, quietness, or battery life are claims. They belong in the article only when the product page says them, and even then they should be quoted as listing language rather than turned into a test.",
                f"Where can this kind of product be used? People commonly consider home, travel, work, school, and everyday errands when the category fits those settings. That is a list of places shoppers think about. It is not a statement that {p} is certified or designed for each of them.",
                f"What if two guides for the same product sound different? They should. One can focus on choosing, another on care, another on how to read variants. The product-specific facts should still match the same listing. The general sections are allowed to cover different questions.",
            ],
        ),
        (
            "Everyday settings, described generally",
            [
                f"Home is the most common setting people mention for a {c}. That can mean a cupboard, a bedside, a desk, a kitchen, or a hallway, depending on the category. Naming those rooms explains how shoppers imagine use. It does not assign {p} to a room the listing never mentions.",
                f"Travel comes up when the category includes items people pack. In general, travellers care about weight, folds, leaks, and whether a power source is needed. Those are questions to take to the product page. If the page is silent, the travel suitability is simply not specified.",
                f"Offices, schools, and shared spaces raise a different general question: will the item be used by more than one person, and does the listing mention cleaning or a personal size? Shared use is a situation, not a feature. Personal size only exists if a variant says so.",
                f"Everyday carry is similar. People ask whether they would keep the item in a bag. A category answer is that some items in the category are meant to be left in place and some are meant to move. The listing title and photos are the clue for {p}, not a guess from the category.",
                f"Use these settings as a way to decide which question you still need answered. Then answer it from the product page, or leave it unanswered.",
            ],
        ),
        (
            f"How to read the {p} page without adding facts",
            [
                f"Start at the title and write down only the words that name a type, a colour, a size, or a function. Those words are the seller’s description of {p}. Do not expand them into a material or a measurement that is not written.",
                f"Move to the options. Each option name tells you what you must choose. Each value is a published choice. If there is a single default variant, say that the listing is sold as that version. Do not invent a range around it.",
                f"Read the description once and mark sentences that state a feature, a contents list, or a care line. Leave marketing lines as marketing lines. A sentence such as “comfortable” or “premium” is not a specification. You can mention that the listing uses that wording. You should not translate it into a number.",
                f"Look at the photos as photos of this product’s gallery. They show appearance. They can help you recognise colour and shape. They are a weak source for capacity, weight, or internal parts unless the page also writes those facts down.",
                f"The general sections in this article are there so the guide is useful even when the listing is short. They describe the {c} category. They are not extra lines on the {p} specification list. If a detail matters for your order, the product page is the source to trust.",
            ],
        ),
    ]
    start = slot % len(angles)
    chosen = [angles[(start + offset) % len(angles)] for offset in (0, 3, 6)]
    html_parts = [
        "<h2>General information about the category</h2>",
        f"<p>The following sections are general information about the {html.escape(c)} category. "
        f"They are not additional specifications for {html.escape(p)}. "
        "If a detail is not in the listing section above, this article does not claim it for the product.</p>",
    ]
    for heading, paragraphs in chosen:
        html_parts.append(f"<h2>{html.escape(heading)}</h2>")
        for paragraph in paragraphs:
            html_parts.append(f"<p>{html.escape(paragraph)}</p>")
    return "\n".join(html_parts)


def expand_body(product: dict, article: dict) -> str:
    title = product.get("title") or article.get("title") or "This product"
    category = category_name(product)
    slot = int(article.get("slot") or 0)
    images = up.images_of(product)
    image_html = ""
    if images:
        image = images[slot % len(images)]
        image_html = f'<p><img src="{html.escape(image["url"])}" alt="{html.escape(image["alt"])}"></p>\n'
    body = image_html + verified_section(product) + "\n" + general_sections(category, title, slot)
    # One more distinct general block if the article is still under 1,000 words.
    if up.words(body) < 1000:
        body += "\n" + general_sections(category, title, slot + 1)
    return body


def load_progress() -> dict:
    if PROGRESS.exists():
        return json.loads(PROGRESS.read_text(encoding="utf-8"))
    return {"updated": [], "failed": []}


def update_one(article_id: str, body: str) -> dict:
    var = EXPAND_ROOT / "vars.json"
    var.write_text(json.dumps({"id": article_id, "article": {"body": body}}, ensure_ascii=False), encoding="utf-8")
    return up.payload(up.run_cli(up.QUERIES / "article-update.graphql", EXPAND_ROOT / "result.json", var, mutate=True))


def main():
    articles = json.loads(up.ARTICLE_CACHE.read_text(encoding="utf-8"))
    by_id = {article["id"]: article for article in articles}
    state = load_progress()
    done = set(state["updated"])
    cache = {}
    if up.PRODUCT_CACHE.exists():
        cache = json.loads(up.PRODUCT_CACHE.read_text(encoding="utf-8"))
    targets = [article for article in articles if article["id"] not in done and article.get("product_id")]
    print(f"expand existing pending={len(targets)}", flush=True)
    for article in targets:
        product = up.fetch_product(article["product_id"], cache)
        if not product:
            state["failed"].append({"id": article["id"], "reason": "product missing"})
            PROGRESS.write_text(json.dumps(state), encoding="utf-8")
            continue
        body = expand_body(product, article)
        result = update_one(article["id"], body)
        errors = ((result.get("articleUpdate") or {}).get("userErrors")) or []
        if errors or "articleUpdate" not in result:
            state["failed"].append({"id": article["id"], "errors": errors or result})
            print("EXPAND FAIL", article["handle"], flush=True)
        else:
            state["updated"].append(article["id"])
            print(f"EXPAND OK {article['handle']} words={up.words(body)}", flush=True)
        PROGRESS.write_text(json.dumps(state), encoding="utf-8")
        time.sleep(0.35)
    print(json.dumps({"expanded": len(state["updated"]), "failed": len(state["failed"])}), flush=True)


if __name__ == "__main__":
    main()
