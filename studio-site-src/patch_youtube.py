"""Product page: allow a YouTube link as a product video (click-to-load embed), and set the Risk Model tour video.
Usage: patch_youtube.py <product.template.html> <products.json>"""
import sys, json
tp, dp = sys.argv[1], sys.argv[2]
t = open(tp, encoding='utf8').read()
def rep(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)

# markup: no <video> element for YouTube links; keep the product poster visible under the play button
rep("""      ${s.video?`<video preload="metadata" playsinline poster="${IMG(poster,1600)}" src="${s.video}"></video>`:''}
      <img class="poster" src="${IMG(poster,1600)}" alt="" ${s.video?'hidden':''}>""",
    """      ${s.video&&!ytId(s.video)?`<video preload="metadata" playsinline poster="${IMG(poster,1600)}" src="${s.video}"></video>`:''}
      <img class="poster" src="${IMG(poster,1600)}" alt="" ${s.video&&!ytId(s.video)?'hidden':''}>""")

# behaviour: the play button swaps in the YouTube player (nothing loads from YouTube until then)
rep("""function wireVideo(s){
  const box=$('#video'); video=$('video',box);""",
    """function ytId(u){ const m=/(?:youtu\\.be\\/|youtube\\.com\\/(?:watch\\?v=|embed\\/|shorts\\/))([\\w-]{11})/.exec(u||''); return m?m[1]:null; }
function wireVideo(s){
  const box=$('#video'); video=$('video',box);""")
rep("""  chips();
  if(!video) return;""",
    """  chips();
  const yt=ytId(s.video);
  if(yt){
    $('.play',box).addEventListener('click',()=>{
      if($('iframe',box)) return;
      box.insertAdjacentHTML('beforeend',`<iframe src="https://www.youtube-nocookie.com/embed/${yt}?autoplay=1&rel=0&modestbranding=1&playsinline=1" title="${esc(s.name)} product tour" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`);
      box.classList.add('playing');
    });
    return;
  }
  if(!video) return;""")
rep(".video.playing .veil{opacity:0;pointer-events:none}",
    ".video.playing .veil{opacity:0;pointer-events:none}\n.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}")
open(tp, 'w', encoding='utf8').write(t)

P = json.load(open(dp, encoding='utf8'))
rm = next(p for p in P if p['id'] == 'risk-model')
rm['pages'][0]['video'] = 'https://youtu.be/AKhNCNINEMs'
json.dump(P, open(dp, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('youtube support added; risk model video set')
