import json, subprocess
from pathlib import Path

SHOPIFY_CMD = r'C:\Users\zezos\AppData\Roaming\npm\shopify.cmd'

MUTATION = """
mutation UpdateArticle($id: ID!, $article: ArticleUpdateInput!) {
  articleUpdate(id: $id, article: $article) {
    article {
      id
      title
      blog { handle }
      isPublished
    }
    userErrors { field message }
  }
}
""".strip()

variables = {
    'id': 'gid://shopify/Article/1010505351517',
    'article': {
        'blogId': 'gid://shopify/Blog/125944463709',
        'title': 'How to Choose a Size for the Volas Mattress Topper',
        'bodyHtml': '<p>The Volas Mattress Topper is a premium quilted sleep upgrade.</p><h2>Key Features</h2><ul><li>Bamboo-blend cover</li><li>Machine washable</li></ul><p>More content here to extend the body.</p>',
        'isPublished': True,
        'tags': ['Volas', 'Mattress Topper', 'buying guide'],
    }
}

qf = Path('test2_m.graphql')
vf = Path('test2_v.json')
qf.write_bytes(MUTATION.encode('utf-8'))
vf.write_bytes(json.dumps(variables, ensure_ascii=False).encode('utf-8'))

cmd = [SHOPIFY_CMD, 'store', 'execute', '--store', '11agbq-wz.myshopify.com',
       '--json', '--allow-mutations', '--query-file', str(qf), '--variable-file', str(vf)]
proc = subprocess.run(cmd, capture_output=True)
out = proc.stdout.decode('utf-8', errors='replace')
err = proc.stderr.decode('utf-8', errors='replace')
print('RC:', proc.returncode)
print('STDOUT:', out[:800])
if proc.returncode != 0:
    print('STDERR:', err[:400])

qf.unlink(missing_ok=True)
vf.unlink(missing_ok=True)
