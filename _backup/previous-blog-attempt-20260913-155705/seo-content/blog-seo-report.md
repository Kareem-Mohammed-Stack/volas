# Volas blog SEO report

Date: 13 September 2026  
Store: `11agbq-wz.myshopify.com` / [www.volas.net](https://www.volas.net)  
Local path: `C:\Users\zezos\OneDrive\Desktop\orca\volas`  
Publication mode: local drafts only

## Access and capability

- The local `volas` folder is an empty directory. It is not a Shopify theme on disk.
- No project `AGENTS.md`, Cursor rules, or theme templates exist in this path.
- A theme repository alone cannot create Shopify Admin blog posts.
- No authenticated Admin API session was used.
- Latest stable Admin API version at audit time: `2026-07`.
- `articleCreate` was not used. No Shopify drafts were created.
- Published product data came from the public storefront product JSON.
- Metafields were not readable from the storefront JSON. No merchant brand documents were supplied.

## Language and market note

Intake listed content language as `Europe`. The live storefront and News blog are in English. Drafts are written in English for Europe, Australia, New Zealand, the United States, and Canada.

## Theme and blog audit

Live theme:

- Name: `Orca`
- Schema: Beauty `14.5.7`
- Role: main

Existing blog:

- `News` exists at `/blogs/news` and is empty.
- `Product Guides` does not exist. Prepare it later. Do not create it until you approve.
- No article cards, tags, authors, or featured-image style exist to copy.
- Product images are almost all 1:1, commonly 1080 × 1080.
- Recommended article hero until a blog card style exists: 16:9 crop, WebP or optimized JPEG.

Live blog index notes:

- One visible H1: `News`
- Canonical: `https://www.volas.net/blogs/news`
- Organization JSON-LD is present
- No article cards, no Open Graph article image, no `BlogPosting` data yet
- Placeholder copy: “Share information about your brand…”
- No local article template to fix. Theme SEO edits are deferred until the theme is in this folder.

Likely hosted article template, based on sibling Orca/Beauty stores:

- One H1 from the article title
- Optional date; author often hidden
- Featured image with width/height and responsive `srcset`
- `BlogPosting` microdata on the article wrapper
- Do not add a second Article schema later if the theme already outputs one

## Product audit

- 80 published products were found.
- Draft and archived products were not included in the public catalog.
- Vendor is `Sollora` on almost every product. Storefront brand is Volas. One product vendor is `MATVIR` (mattress topper).
- Product type is blank on all reviewed products.
- Product tags are blank on all reviewed products.
- Most descriptions are five marketing bullets, often wrapped in leftover editor HTML.
- Collections: Accessories (`accessories`, 5), Best sellers (16), Electrics (21), New arrivals (9), Nutritionals (4), Pets (8). Frontpage collection has 0 products.

Catalog issues that block or weaken articles:

1. Handle `medieval-style-rabbit-family-figurine` is titled as a folding stool.
2. Handle `sollora-hair-washing-brush-and-shampoo-comb` is titled as a Neakasa pet clipper.
3. `Volas Handmade Woven Crossbody Bag` is described as both a finished bag and a DIY kit.
4. `Volas vitamin` title does not match joint/sleep/energy bullets.
5. Hair-dryer photos show extra styling heads. The written listing only names a concentrator and diffuser.
6. Mattress-topper copy claims insomnia, chronic pain, and fibromyalgia results. Those claims must not be reused.

## Content strategy

One article was mapped per published product so each URL has a distinct question. Thin clones were not written.

Keyword decisions are relevance-based. No search-volume, competition, or ranking-difficulty numbers were invented.

Cannibalization controls:

- Two posture products get different primaries: wear guide vs vibration reminder.
- Three night lights get different primaries: USB star lamp, rotating starry sky, animal night light.
- Two slow feeders get bowl vs lick-mat keywords.
- Hair dryer and wireless comb get different primaries.

## Counts

| Item | Count |
| --- | --- |
| Products analyzed | 80 |
| Articles proposed | 80 |
| Ready for draft with current facts | 16 |
| Needs merchant information | 64 |
| Held. Do not write yet | 8 |
| Articles generated | 1 |
| Shopify Admin drafts created | 0 |
| Product tags modified | 0 |

Held products: Fat-Burning Machine, Advanced Joint Support Formula, Volas vitamin, NØX sinus product, TheraWrap, inflatable lumbar reliever, EMS foot pad, Vitality MagicPro 2.0.

## Three proposed articles

These are the first three to review. Only article 1 has a full draft.

### 1. Sample generated

Product:
Volas Professional Hair Dryer with Negative Ion Technology

Search intent:
How-to / informational. How to use ion-dryer settings and attachments.

Primary keyword:
how to use a negative ion hair dryer

Secondary keywords:
negative ion hair dryer; hair dryer concentrator vs diffuser; hot and cool hair dryer settings

Article angle:
A settings routine using only listed features: airflow, ions, 3 speeds, hot and cool air, overheat protection, concentrator and diffuser.

Target customer:
Home stylists in the target markets comparing an ion dryer with a basic dryer.

Recommended title:
How to Use a Negative Ion Hair Dryer for Smoother Everyday Styling

Reason this article is useful:
The product page is five bullets. The article answers a use question without repeating the listing.

Internal links:
Product page. Electrics collection.

Recommended featured image:
Gallery image 3, 16:9 crop. Not the logo podium image.

Local files:
`seo-content/articles/how-to-use-negative-ion-hair-dryer/`

### 2. Proposed next

Product:
Volas Silicone Ice Cube Mold

Search intent:
How to use and care for a flexible silicone ice mold.

Primary keyword:
how to use a silicone ice cube mold

Secondary keywords:
BPA-free ice mold; cylindrical ice cube tray

Article angle:
Fill, freeze, release, and store. Low-risk home article with enough verified facts.

Target customer:
Home cooks and people who make chilled drinks.

Recommended title:
How to Use a Silicone Ice Cube Mold for Clearer Everyday Ice

Reason this article is useful:
Care and use are not explained on the product page.

Internal links:
Product page.

Recommended featured image:
Existing product image, 16:9 crop.

Status:
Ready for draft. Missing only cube count and dishwasher safety.

### 3. Proposed next

Product:
Volas pet Carrier Backpack for Small Dogs

Search intent:
How to use a backpack carrier for walks and short trips.

Primary keyword:
small dog backpack carrier

Secondary keywords:
mesh pet carrier backpack; pet travel backpack

Article angle:
Fit, ventilation, and a first-walk routine from the listed mesh panels and padded straps.

Target customer:
Small-dog owners who travel or walk.

Recommended title:
How to Use a Small Dog Backpack Carrier for Walks and Short Trips

Reason this article is useful:
Travel use is a different question from the feature list.

Internal links:
Product page. Pets collection.

Recommended featured image:
Existing product image, 16:9 crop.

Status:
Needs merchant information: weight limit, dimensions, airline rules.

## Sample article quality check

- Grammar: checked
- Facts limited to the listing
- Extra photo attachments were not described as included
- Original how-to. Not a rewritten product description
- One H1. Logical H2s. H3s only for concentrator, diffuser, and FAQ
- Product link and Electrics link included
- No other articles exist, so no article-to-article links were invented
- 11 blog tags
- Suggested product tags are separate. Existing product tags were not changed
- Featured-image alt describes the visible tools
- Sensitive medical claims: none
- Theme/browser presentation: not verified. Local theme is empty and the article is not on Shopify yet

```json
{
  "blog_tags": [
    "Volas Professional Hair Dryer",
    "Hair dryers",
    "Negative ion styling",
    "Frizz control",
    "Smoother everyday styling",
    "At-home hair routine",
    "Beauty shoppers",
    "Concentrator and diffuser",
    "How-to guide",
    "Volas",
    "Electrics"
  ],
  "suggested_product_tags": [
    "hair dryer",
    "negative ion",
    "beauty",
    "electrics",
    "styling tools"
  ],
  "existing_product_tags_preserved": true
}
```

## Theme SEO improvements

None applied. The local theme is empty.

When the theme is in this folder, audit:

- Exactly one visible H1
- Featured image alt, width, height, and responsive `srcset`
- Canonical, Open Graph, and Twitter tags
- Existing `BlogPosting` data. Do not duplicate it
- Breadcrumbs
- Related product CTA
- Related articles
- Mobile overflow

## Manual actions still required

1. Confirm English is the correct content language.
2. Add the theme files to `C:\Users\zezos\OneDrive\Desktop\orca\volas`, or say if they live elsewhere.
3. Create the `Product Guides` blog later. Do not create it yet.
4. Review the sample article.
5. Approve generation of the remaining drafts, or change the first three.
6. Supply missing product facts, especially for held and legal-review items.
7. Fix catalog mismatches before those articles are written.
8. After approval, create unpublished Shopify drafts with `isPublished: false`.
9. Upload featured images. Do not paste local file paths into Shopify HTML.
10. Create metafield `custom.related_articles` as a list of blog post references. Assign articles without replacing existing values.
11. Do not publish without explicit approval.

## Approval request

I have not created Shopify Admin articles and have not published anything.

Please approve or change:

1. The sample hair-dryer article.
2. Whether I should generate the ice-cube-mold and pet-backpack articles next.
3. Whether I should generate all “Ready for draft” articles after that.
4. Whether held and legal-review products should stay on hold.
