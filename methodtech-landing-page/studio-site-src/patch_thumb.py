"""Product video cover: use a page's own `thumb` image when it has one (e.g. a YouTube video's thumbnail).
Usage: patch_thumb.py <product.template.html> <products.json>"""
import sys, json
tp, dp = sys.argv[1], sys.argv[2]
t = open(tp, encoding='utf8').read()
def rep(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
rep("""      <img class="poster" src="${IMG(poster,1600)}" alt="" ${s.video&&!ytId(s.video)?'hidden':''}>""",
    """      <img class="poster${s.thumb?' thumb':''}" src="${s.thumb?s.thumb:IMG(poster,1600)}" alt="" ${s.video&&!ytId(s.video)?'hidden':''}>""")
rep(".video .poster{filter:saturate(.9)}",
    ".video .poster{filter:saturate(.9)}\n.video .poster.thumb{object-position:50% 50%;filter:none}")
open(tp, 'w', encoding='utf8').write(t)
P = json.load(open(dp, encoding='utf8'))
rm = next(p for p in P if p['id'] == 'risk-model')
rm['pages'][0]['thumb'] = 'media/risk-model-tour.jpg'
json.dump(P, open(dp, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('thumb support added; risk model cover set')
