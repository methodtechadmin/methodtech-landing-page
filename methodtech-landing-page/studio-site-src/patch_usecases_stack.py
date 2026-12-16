import sys
# Use cases v2, stacked: the section pins and each scroll step slides the next team's card over the previous ones.
# Input/output: index-uc-v2.html (the five-column version from patch_usecases_cols.py).
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

# ---------- CSS ----------
a = s.index('/* Use cases v2: every team visible at once')
b = s.index('.uc-cta{margin-top:')
css = r'''/* Use cases v2: a deck of team cards. Without JS (or with reduced motion) it is a plain list of cards;
   .ucs.on turns it into a pinned deck where each scroll step brings the next card up over the others. */
.ucs-deck{display:grid;gap:16px;margin-top:clamp(36px,5vh,64px)}
.ucs-card{--c:var(--blue);position:relative;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) minmax(0,.6fr);
  gap:clamp(24px,3vw,64px);align-items:end;min-height:clamp(290px,36vh,430px);padding:clamp(26px,2.6vw,52px);
  border:1px solid var(--line);border-radius:clamp(16px,1.3vw,28px);overflow:hidden;
  background:radial-gradient(55% 90% at 100% 0%,color-mix(in srgb,var(--c) 13%,transparent),transparent 70%),var(--surface);
  box-shadow:0 -24px 60px -36px rgba(0,0,0,.55);transform-origin:50% 0}
:root:not([data-theme="dark"]) .ucs-card{box-shadow:0 -20px 50px -34px rgba(20,30,50,.28)}
.ucs-card::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:var(--c)}
.ucs-a{align-self:stretch;display:flex;flex-direction:column;justify-content:space-between;gap:clamp(28px,4vh,60px)}
.ucs-top{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.ucs-top .n{font-family:var(--mono);font-size:12.5px;letter-spacing:.04em;color:var(--c);display:flex;align-items:center;gap:8px}
.ucs-top .n::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.ucs-top .n i{font-style:normal;color:var(--muted)}
.ucs-top .t{font-size:clamp(16px,1.1vw,21px);font-weight:500;letter-spacing:-.015em;color:var(--ink)}
.ucs-card h3{font-size:clamp(30px,3vw,60px);font-weight:500;letter-spacing:-.045em;line-height:1.02}
.ucs-card h3 span{display:block;color:var(--c)}
.ucs-list{list-style:none;display:flex;flex-direction:column;gap:clamp(10px,.9vw,16px);font-size:clamp(14.5px,.98vw,18.5px);line-height:1.38}
.ucs-list li{display:grid;grid-template-columns:18px minmax(0,1fr);gap:12px;align-items:start}
.ucs-list svg{width:18px;height:18px;margin-top:.1em;border-radius:50%;padding:3.5px;background:color-mix(in srgb,var(--c) 16%,transparent);
  fill:none;stroke:var(--c);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ucs-foot{display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.ucs-foot .k{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:4px}
.ucs-foot a{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 13px;border-radius:32px;border:1px solid var(--line);
  font-size:13.5px;font-weight:500;color:var(--ink);text-decoration:none;white-space:nowrap;background:var(--surface);
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucs-foot a::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
.ucs-foot a svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-2px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucs-foot a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,var(--surface))}
.ucs-foot a:hover svg{transform:translate(2px,-2px);opacity:1}
/* progress: one segment per team */
.ucs-nav{display:none;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(8px,.8vw,14px);margin-top:clamp(18px,2.4vh,28px)}
.ucs-nav button{--c:var(--blue);appearance:none;border:0;background:none;font:inherit;cursor:pointer;text-align:left;padding:10px 0 0;position:relative;
  font-size:13px;font-weight:500;color:var(--muted);transition:color .4s var(--ease);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ucs-nav button::before,.ucs-nav button::after{content:"";position:absolute;left:0;right:0;top:0;height:2px;border-radius:2px}
.ucs-nav button::before{background:var(--line)}
.ucs-nav button::after{background:var(--c);transform:scaleX(0);transform-origin:left;transition:transform .6s var(--ease)}
.ucs-nav button.done::after,.ucs-nav button.on::after{transform:none}
.ucs-nav button.on{color:var(--ink)}
.ucs-nav button:hover{color:var(--ink)}
.ucs-nav button:focus-visible{outline:2px solid var(--c);outline-offset:4px;border-radius:2px}
/* the pinned deck */
.ucs.on{height:calc(100vh + 4 * var(--step,60vh))}
.ucs.on .ucs-pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;
  padding-top:clamp(70px,9vh,110px);padding-bottom:clamp(16px,3vh,40px);overflow:hidden;
  margin:0 calc(-1 * var(--gx));padding-left:var(--gx);padding-right:var(--gx)}
#about .ucs.on .eyebrow{margin-bottom:clamp(16px,2.4vh,40px)}
.ucs.on .ucs-deck{gap:0;padding-top:42px;margin-top:clamp(12px,3vh,48px)}
.ucs.on .ucs-card{grid-area:1/1;will-change:transform}
.ucs.on .ucs-nav{display:grid}
@media (max-width:1100px){ .ucs-card{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr)} .ucs-foot{grid-column:1/-1;flex-direction:row;flex-wrap:wrap;align-items:center}
  .ucs-foot .k{margin:0 6px 0 0} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr}
  .ucs-card{grid-template-columns:1fr;gap:20px;align-items:start;min-height:0;padding:22px 20px}
  .ucs-a{gap:14px}
  .ucs-card h3 span{display:inline}
  .ucs.on .uc-intro{display:none}
  .ucs-nav button{font-size:0;padding-top:0;height:14px} }
@media (max-height:760px) and (min-width:801px){ .ucs.on .uc-intro{font-size:15px} .ucs.on .statement{font-size:clamp(28px,4vw,56px)} }
'''
s = s[:a] + css + s[b:]
s = s.replace('.ucg-c.amber{', ':is(.ucs-card,.ucs-nav button).amber{').replace('.ucg-c.green{', ':is(.ucs-card,.ucs-nav button).green{').replace('.ucg-c.violet{', ':is(.ucs-card,.ucs-nav button).violet{').replace('.ucg-c.pink{', ':is(.ucs-card,.ucs-nav button).pink{')
# drop the old v2 media query line (it lived after .uc-cta)
a = s.index('/* narrower screens: same five columns')
b = s.index('\n', s.index('@media (max-width:800px){ .uc-head{grid-template-columns:1fr} .ucg{', a)) + 1
s = s[:a] + s[b:]
assert '.ucg' not in s.split('</style>')[0], 'leftover five-column css'

# ---------- HTML ----------
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
NAMES = {'alpha-machine': 'Alpha Machine', 'strategy-builder': 'Strategy Builder', 'portfolio-construction': 'Portfolio Construction',
         'risk-model': 'Risk Model', 'wealth-management': 'Wealth Management', 'analytics': 'Analytics'}
T = [
  ('', 'Quant', 'Quantitative Investment Teams', 'Idea to live strategy.', 'One pipeline.',
   ['Build custom alpha signals', 'Backtest point-in-time, with costs', 'Optimize under real constraints', 'Deploy, rebalance, monitor'],
   ['alpha-machine', 'strategy-builder', 'portfolio-construction']),
  ('amber', 'Fundamental', 'Fundamental Investment Teams', 'Deeper research.', 'No hidden bets.',
   ['Screen and score any universe', 'Research deeper with AI, no code', 'Expose hidden factor and sector bets', 'Optimize around your conviction'],
   ['alpha-machine', 'risk-model', 'portfolio-construction']),
  ('green', 'Wealth', 'Wealth Management Teams', 'Pick managers on skill,', 'not rankings.',
   ['Screen the full fund universe', 'Separate skill from factor and luck', 'Build and benchmark fund baskets', 'Defend every recommendation'],
   ['wealth-management', 'analytics']),
  ('violet', 'ETF &amp; Index', 'ETF &amp; Index Product Teams', 'Indices that do', 'exactly what they claim.',
   ['Define factor or thematic rules', 'Backtest with costs and liquidity', 'Monitor exposure and tracking error', 'Explain performance to clients'],
   ['strategy-builder', 'risk-model', 'analytics']),
  ('pink', 'Risk &amp; CIO', 'Risk &amp; CIO Office', 'Every book.', 'One live risk view.',
   ['Decompose risk across every portfolio', 'Spot crowded factor and stock bets', 'Attribute returns to their real drivers', 'Flag drift and concentration early'],
   ['risk-model', 'analytics']),
]
cards, nav = [], []
for i, (cls, short, team, h1, h2, items, prods) in enumerate(T, 1):
    li = ''.join(f'<li>{CK}<span>{x}</span></li>' for x in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    cards.append(f'<article class="ucs-card {cls}"><div class="ucs-a"><div class="ucs-top"><span class="n">0{i} <i>/ 05</i></span>'
                 f'<span class="t">{team}</span></div><h3>{h1} <span>{h2}</span></h3></div>'
                 f'<ul class="ucs-list">{li}</ul><div class="ucs-foot"><span class="k">Runs on</span>{pr}</div></article>')
    nav.append(f'<button class="{cls}" type="button" data-hover aria-label="{team}">{short}</button>')

# pull the eyebrow + heading into the pinned frame together with the deck
a = s.index('  <div class="eyebrow">Use cases</div>', s.index('<section id="about">'))
b = s.index('  <div class="ucg-wrap fade">')
head = s[a:b]
c = s.index('  <div class="uc-cta fade">')
html = ('  <div class="ucs">\n   <div class="ucs-pin">\n' + head +
        '    <div class="ucs-deck">\n      ' + '\n      '.join(cards) + '\n    </div>\n'
        '    <div class="ucs-nav" aria-label="Teams">' + ''.join(nav) + '</div>\n   </div>\n  </div>\n')
s = s[:a] + html + s[c:]

# ---------- JS (inside the main module, so it can use gsap, ScrollTrigger and lenis) ----------
js = r'''
/* use cases v2: stacked deck, one team per scroll step */
(()=>{
  const wrap=document.querySelector('.ucs'); if(!wrap||reduced) return;
  const cards=[...wrap.querySelectorAll('.ucs-card')], nav=[...wrap.querySelectorAll('.ucs-nav button')], N=cards.length-1;
  const PEEK=14, SHRINK=.045;
  wrap.classList.add('on');
  gsap.set(cards.slice(1),{y:()=>innerHeight});
  const tl=gsap.timeline({defaults:{ease:'none',duration:1}});
  for(let i=1;i<=N;i++){
    tl.addLabel('s'+i);
    tl.to(cards[i],{y:0,ease:'power2.out'},'s'+i);
    for(let j=0;j<i;j++){ const d=i-j;
      tl.to(cards[j],{y:-PEEK*Math.min(d,3),scale:1-SHRINK*Math.min(d,3),ease:'power1.inOut'},'s'+i); }
  }
  const setNav=k=>nav.forEach((b,j)=>{b.classList.toggle('on',j===k);b.classList.toggle('done',j<k);b.setAttribute('aria-current',j===k?'step':'false');});
  setNav(0);
  const st=ScrollTrigger.create({trigger:wrap,start:'top top',end:'bottom bottom',scrub:.35,animation:tl,invalidateOnRefresh:true,
    onUpdate:self=>setNav(Math.min(N,Math.round(self.progress*N)))});
  wrap._st=st;
  const stepY=k=>st.start+(st.end-st.start)*k/N;
  nav.forEach((b,k)=>b.addEventListener('click',()=>lenis.scrollTo(stepY(k),{duration:1.1})));
  /* settle on a whole card: after a scroll stops inside the deck, finish the move in the direction it was going */
  let dir=1, snapping=false;
  lenis.on('scroll',({direction})=>{ if(direction) dir=direction; });
  ScrollTrigger.addEventListener('scrollEnd',()=>{
    if(snapping){snapping=false;return;}
    const y=lenis.scroll; if(y<=st.start+2||y>=st.end-2) return;
    const p=st.progress*N, k=Math.max(0,Math.min(N,dir>0?Math.ceil(p-.12):Math.floor(p+.12)));
    if(Math.abs(stepY(k)-y)<2) return;
    snapping=true; lenis.scrollTo(stepY(k),{duration:.7,easing:t=>1-Math.pow(1-t,3)});
  });
  /* content above can grow after load (images); keep the deck's scroll positions in step with the layout */
  let rh, lastH=document.body.scrollHeight;
  new ResizeObserver(()=>{ const h=document.body.scrollHeight; if(Math.abs(h-lastH)<2) return; lastH=h;
    clearTimeout(rh); rh=setTimeout(()=>ScrollTrigger.refresh(),150); }).observe(document.body);
  ScrollTrigger.refresh();
})();
'''
m = s.index('<script type="module">')
e = s.index('</script>', m)
s = s[:e] + js + s[e:]
open(dst, 'w').write(s)
print('ok')
