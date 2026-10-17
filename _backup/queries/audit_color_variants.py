import json
import subprocess
import sys

QUERY = r"""
query ProductsColorAudit($cursor: String) {
  products(first: 50, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes {
      id handle title
      options { name position values }
      media(first: 30) {
        nodes {
          id
          alt
          mediaContentType
          preview { image { url } }
        }
      }
      variants(first: 100) {
        nodes {
          id title availableForSale
          selectedOptions { name value }
          image { id url altText }
        }
      }
    }
  }
}
"""

COLOR_NAMES = {"color", "colour", "shade"}


def run(cursor=None):
    vars_json = json.dumps({"cursor": cursor})
    cmd = (
        f'shopify store execute --store 11agbq-wz.myshopify.com '
        f'--query "{QUERY.replace(chr(10), " ")}" '
        f'--variables \'{vars_json}\' -j'
    )
    out = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    data = None
    for line in out.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "products" in obj:
            data = obj
    if data is None and out.stderr:
        print(out.stderr, file=sys.stderr)
    return data


def main():
    all_products = []
    cursor = None
    for _ in range(30):
        data = run(cursor)
        if not data:
            print("GraphQL failed", file=sys.stderr)
            sys.exit(1)
        all_products.extend(data["products"]["nodes"])
        if not data["products"]["pageInfo"]["hasNextPage"]:
            break
        cursor = data["products"]["pageInfo"]["endCursor"]

    issues = []
    color_product_count = 0
    for p in all_products:
        opts = p.get("options") or []
        color_opt = next((o for o in opts if o["name"].lower() in COLOR_NAMES), None)
        if not color_opt:
            continue
        color_product_count += 1
        values = color_opt["values"]
        for cv in values:
            variants = [
                v
                for v in p["variants"]["nodes"]
                if any(
                    so["name"].lower() in COLOR_NAMES and so["value"] == cv
                    for so in v["selectedOptions"]
                )
            ]
            if not variants:
                issues.append(
                    {"handle": p["handle"], "color": cv, "issue": "no_variants_for_value"}
                )
                continue
            if not any(v.get("image") for v in variants):
                issues.append(
                    {"handle": p["handle"], "color": cv, "issue": "no_variant_image"}
                )

    out_path = "_backup/queries/color-audit-result.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "product_count": len(all_products),
                "color_product_count": color_product_count,
                "issue_total": len(issues),
                "issues": issues,
            },
            f,
            indent=2,
        )
    print(f"Wrote {out_path}: {color_product_count} color products, {len(issues)} issues")


if __name__ == "__main__":
    main()
