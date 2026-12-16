import shutil, os
SRC='/auto/scratch/asaoji/home/delphos/Frontend/studio-site'
OUT='/tmp/claude-1049/s/884517228034/scratchpad/publish'
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for d in ['team','logos','media']:
    os.makedirs(f'{OUT}/{d}')
    for f in os.listdir(f'{SRC}/{d}'):
        if f=='reel.mp4': continue
        shutil.copy(f'{SRC}/{d}/{f}', f'{OUT}/{d}/{f}')

def rep(s,a,b):
    assert s.count(a)==1,(a[:60],s.count(a)); return s.replace(a,b)

# ---- home page (and its alternate versions) ----
for PAGE in ['index.html','index-uc-v2.html','index-uc-v3.html']:
  s=open(f'{SRC}/{PAGE}').read()
  s=rep(s,'<title>MethodTech — Systematic Investing, Unified on One Stack</title>',
    '<title>MethodTech — Systematic Investing, Unified on One Stack</title>\n'
    '<meta name="claude:search" content="Marketing website for MethodTech, a systematic investing platform. Visitors scroll through a dark 3D hero, a product overview, use cases for five investment teams, a flowchart of the platform and the team. Looks like a modern fintech landing page with motion and a light and dark theme.">')
  # the reel video is not published: hide its play button and drop the source
  s=rep(s,'<video src="media/reel.mp4?v=2" poster="media/reel-poster.jpg"','<video poster="media/reel-poster.jpg"')
  s=rep(s,'</head>','<style>.play-pill{display:none!important}</style>\n</head>')
  open(f'{OUT}/{PAGE}','w').write(s)

# ---- product page ----
p=open(f'{SRC}/product.html').read()
p=rep(p,'<title>MethodTech — Products</title>',
  '<title>MethodTech — Products</title>\n'
  '<meta name="claude:search" content="Product pages for the MethodTech investing platform: Risk Model, Alpha Machine, Analytics, Portfolio Construction, Strategy Builder and Wealth Management. Each page shows the product\'s features, screenshots and a product tour video. Dark fintech product page.">')
old='''    $('.play',box).addEventListener('click',()=>{
      if($('iframe',box)) return;
      box.insertAdjacentHTML('beforeend',`<iframe src="https://www.youtube-nocookie.com/embed/${yt}?autoplay=1&rel=0&modestbranding=1&playsinline=1" title="${esc(s.name)} product tour" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`);
      box.classList.add('playing');
    });'''
new='''    { const pl=$('.play',box), a=document.createElement('a');   // shared copy: open the tour on YouTube
      a.href='https://www.youtube.com/watch?v='+yt; a.target='_blank'; a.rel='noopener';
      a.className=pl.className; a.innerHTML=pl.innerHTML; a.setAttribute('aria-label','Watch the '+s.name+' tour on YouTube');
      pl.replaceWith(a); }'''
p=rep(p,old,new)
open(f'{OUT}/product.html','w').write(p)
print(sorted(os.listdir(OUT)), sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(OUT) for f in fs))
