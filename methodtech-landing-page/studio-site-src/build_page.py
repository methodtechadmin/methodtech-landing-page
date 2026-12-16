import sys, re, json
S = sys.argv[1]
s = open(S + '/studio-site/index.html', encoding='utf8').read()
logo = re.search(r'<a class="logo"[^>]*>(<svg.*?</svg>)</a>', s, re.S).group(1)
t = open(S + '/product.template.html', encoding='utf8').read()
data = json.dumps(json.load(open(S + '/products.json')), ensure_ascii=False).replace('</', '<\\/')
t = t.replace('__LOGO__', logo).replace('__DATA__', data)
assert '__DATA__' not in t
open(S + '/studio-site/product.html', 'w', encoding='utf8').write(t)
print('built', len(t))
