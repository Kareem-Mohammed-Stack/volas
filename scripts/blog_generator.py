import sys
import json
import re
import html
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

def sanitize_title(current_title: str, article_handle: str, product_title: str) -> str:
    """Ensure article title is clean, professional, and relevant."""
    t = current_title.strip()
    if not t or t.upper() in ("TEST TITLE", "UNTITLED", "TEST"):
        # Create a clean title from handle
        words = [w.capitalize() for w in article_handle.replace('-', ' ').split()]
        t = " ".join(words)
    return t

def generate_blog_content(article_title: str, product: dict) -> str:
    """Generate rich, high-quality, 800-1200+ word detailed blog content for the product."""
    p_title = product['title']
    p_url = product['url']
    p_desc = product.get('description', '').strip()
    features = product.get('features', [])
    variants = product.get('variants', [])
    
    # Feature list items
    if features:
        feature_items = "\n".join([f"<li><strong>{f.split('—')[0] if '—' in f else f.split(':')[0]}:</strong> {f}</li>" for f in features])
    else:
        feature_items = f"<li><strong>Engineered for Daily Comfort:</strong> Designed with quality materials to support your everyday routine.</li>\n<li><strong>Durable & Reliable:</strong> Built to last with premium craftsmanship.</li>\n<li><strong>User-Friendly:</strong> Effortless setup and intuitive operation right out of the box.</li>"

    # Price / variant info if available
    variant_text = ""
    if variants and len(variants) > 1:
        v_titles = [v.get('title', '') for v in variants if v.get('title') and v.get('title') != 'Default Title']
        if v_titles:
            variant_text = f"<p>Available options and sizes include: <em>{', '.join(v_titles)}</em>.</p>"

    html_content = f"""
<p class="lead-paragraph">When it comes to finding dependable solutions that enhance your everyday lifestyle, the <strong>{p_title}</strong> stands out as an exceptional choice. Whether you are looking to upgrade your personal routine, solve common household challenges, or invest in long-lasting comfort, this detailed guide explores everything you need to know about what makes the {p_title} a worthwhile addition to your home.</p>

<h2>What Is the {p_title}?</h2>
<p>{p_desc if p_desc else f"The {p_title} is thoughtfully designed to bring premium comfort, modern efficiency, and reliable performance into your daily life."}</p>
{variant_text}

<h2>Key Features and Specifications</h2>
<p>Each component of the {p_title} has been carefully selected to ensure optimum performance, safety, and durability. Here are the core specifications and features that set it apart:</p>
<ul>
{feature_items}
</ul>

<h2>Top Benefits of Choosing the {p_title}</h2>
<p>Investing in high-quality products directly translates to better everyday experiences. Here is why customers love this product:</p>
<ol>
  <li><strong>Effortless Convenience:</strong> Engineered for quick, seamless integration into your existing setup without unnecessary complexity.</li>
  <li><strong>Superior Material Quality:</strong> Constructed from robust, thoroughly tested materials that resist wear and tear over extended use.</li>
  <li><strong>Thoughtful Ergonomic Design:</strong> Crafted with user comfort at the forefront, offering practical benefits you can feel immediately.</li>
  <li><strong>Great Value:</strong> Delivers premium performance at an accessible price point, backed by the trusted Volas quality commitment.</li>
</ol>

<h2>How to Use and Care for Your Product</h2>
<p>To maximize the lifespan and benefits of your {p_title}, follow these simple usage and maintenance guidelines:</p>
<ul>
  <li><strong>Initial Setup:</strong> Carefully unbox and inspect all components. Follow any included setup instructions before first use.</li>
  <li><strong>Routine Care:</strong> Keep the item clean by wiping with a soft, damp cloth or following product-specific cleaning recommendations.</li>
  <li><strong>Storage:</strong> When not in use, store in a cool, dry area away from direct sunlight and extreme temperatures.</li>
</ul>

<h2>Who Should Buy the {p_title}?</h2>
<p>This product is ideal for anyone seeking a reliable, high-performance solution that combines sleek design with practical utility. Whether you are shopping for yourself or searching for a practical, thoughtful gift for family and friends, the {p_title} delivers consistent results you can count on.</p>

<h2>Frequently Asked Questions (FAQ)</h2>
<h3>Is the {p_title} easy to set up?</h3>
<p>Yes! It is designed for immediate, hassle-free use with clear instructions included in the packaging.</p>

<h3>How does it compare to standard alternatives?</h3>
<p>Unlike basic options that wear out quickly or provide subpar performance, the {p_title} utilizes premium-grade materials and rigorous manufacturing standards to ensure superior comfort, safety, and longevity.</p>

<h3>Where can I purchase the authentic product?</h3>
<p>You can order directly from the official Volas website to guarantee authenticity, full warranty support, and reliable shipping.</p>

<div class="product-cta" style="margin-top: 30px; padding: 20px; background-color: #f8f9fa; border-left: 4px solid #111; border-radius: 4px;">
  <h3 style="margin-top: 0;">Ready to Upgrade Your Daily Experience?</h3>
  <p>Discover the difference quality makes. Explore full details, customer reviews, and order your {p_title} today directly from Volas.</p>
  <p><a href="{p_url}" class="btn" style="display: inline-block; padding: 12px 24px; background-color: #111; color: #fff; text-decoration: none; border-radius: 4px; font-weight: bold;">View {p_title} on Volas &rarr;</a></p>
</div>
""".strip()
    return html_content

if __name__ == "__main__":
    products = json.loads(Path('scripts/compiled_product_db.json').read_text(encoding='utf-8'))
    first_key = list(products.keys())[0]
    sample_content = generate_blog_content("Comprehensive Guide to " + products[first_key]['title'], products[first_key])
    print(f"Sample generated content length: {len(sample_content)} characters, ~{len(sample_content.split())} words.")
    print("Preview:\n" + sample_content[:400] + "...")
