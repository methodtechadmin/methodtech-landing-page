"""Set each product's YouTube tour video (and its thumbnail as the cover) on every page of that product.
Usage: patch_tours.py <products.json>"""
import sys, json
dp = sys.argv[1]
TOURS = {
    'risk-model': 'https://youtu.be/3y6uaNg_Z4A',
    'analytics': 'https://youtu.be/DuUwZh70UCU',
    'alpha-machine': 'https://youtu.be/RS-rj-Xn5jI',
    'portfolio-construction': 'https://youtu.be/MqFDVPfZd-4',
    'wealth-management': 'https://youtu.be/MlPKct2tlc8',
    'strategy-builder': 'https://youtu.be/rya7jBij1bA',
}
P = json.load(open(dp, encoding='utf8'))
for p in P:
    for s in p['pages']:
        old = s.get('video')
        s['video'] = TOURS[p['id']]
        s['thumb'] = f"media/tour-{p['id']}.jpg"
        print(f"{p['name']:24} / {s['name']:28} {old or '-'}  ->  {s['video']}")
json.dump(P, open(dp, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
