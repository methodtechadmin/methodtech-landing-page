import sys
# Use cases v2, "stack" version: an exploded stack of five layers on the left (one per team), the team's text on the right.
# The section pins; each scroll step pulls the next layer out of the stack and swaps the text.
# Input: index-uc-v2.pre-stack.html (five-column version). Output: index-uc-v2.html
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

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
NAMES = {'alpha-machine': 'Alpha Machine', 'strategy-builder': 'Strategy Builder', 'portfolio-construction': 'Portfolio Construction',
         'risk-model': 'Risk Model', 'wealth-management': 'Wealth Management', 'analytics': 'Analytics'}
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

# ---------- the stack drawing (isometric slabs) ----------
W, H, TH, GAP = 156, 90, 18, 78         # half-width, half-height of a top face, slab thickness, vertical spacing
CX, CY0 = 372, 118                      # centre of the top slab's top face
VW, VH = 620, CY0 + 4 * GAP + H + TH + 60
def pts(*p): return ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)
slabs, labels = [], []
for i in range(5):
    cls = T[i][0]; cy = CY0 + i * GAP
    top = pts((CX, cy - H), (CX + W, cy), (CX, cy + H), (CX - W, cy))
    inner = pts((CX, cy - H * .55), (CX + W * .55, cy), (CX, cy + H * .55), (CX - W * .55, cy))
    left = pts((CX - W, cy), (CX, cy + H), (CX, cy + H + TH), (CX - W, cy + TH))
    right = pts((CX, cy + H), (CX + W, cy), (CX + W, cy + TH), (CX, cy + H + TH))
    slabs.append(f'<g class="sl {cls}" style="--d:{4 - i}"><polygon class="sl-l" points="{left}"/><polygon class="sl-r" points="{right}"/>'
                 f'<polygon class="sl-t" points="{top}"/><polygon class="sl-i" points="{inner}"/></g>')
    ly = cy + TH / 2
    labels.append(f'<g class="lb {cls}" data-k="{i}" role="button" tabindex="0" aria-label="{T[i][2]}">'
                  f'<line x1="{CX - W - 50}" y1="{ly:.1f}" x2="{CX - W - 10}" y2="{ly:.1f}"/>'
                  f'<text x="{CX - W - 60}" y="{ly + 4.5:.1f}" text-anchor="end"><tspan class="num">0{i + 1}</tspan>  {T[i][1]}</text></g>')
# draw bottom slab first so the upper ones sit on top of it
svg = (f'<svg viewBox="0 0 {VW} {VH:.0f}" role="img" aria-label="Five teams on one stack">'
       + ''.join(reversed(slabs)) + ''.join(labels) + '</svg>')

# ---------- CSS ----------
a = s.index('/* Use cases v2: every team visible at once')
b = s.index('.uc-cta{margin-top:')
css = r'''/* Use cases v2: an exploded stack, one layer per team, with the team's text beside it.
   Without JS (or with reduced motion) the labels switch teams on click and nothing pins. */
.ucv{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(24px,4vw,80px);align-items:center;margin-top:clamp(28px,4vh,60px)}
.stk{display:flex;align-items:center;justify-content:center;min-height:0}
.stk svg{display:block;width:100%;max-width:600px;height:auto;overflow:visible;font-family:var(--mono)}
.sl{transition:transform .9s var(--ease),opacity .7s var(--ease)}
.sl polygon{stroke-width:1;stroke-linejoin:round;transition:fill .6s var(--ease),stroke .6s var(--ease),opacity .6s var(--ease)}
.sl-t{fill:color-mix(in srgb,var(--ink) 5%,var(--surface));stroke:color-mix(in srgb,var(--ink) 22%,transparent)}
.sl-l{fill:color-mix(in srgb,var(--ink) 9%,var(--bg));stroke:color-mix(in srgb,var(--ink) 16%,transparent)}
.sl-r{fill:color-mix(in srgb,var(--ink) 4%,var(--bg));stroke:color-mix(in srgb,var(--ink) 16%,transparent)}
.sl-i{fill:none;stroke:var(--c);opacity:.35;stroke-dasharray:3 5}
.sl.on .sl-t{fill:color-mix(in srgb,var(--c) 22%,var(--surface));stroke:var(--c)}
.sl.on .sl-l{fill:color-mix(in srgb,var(--c) 34%,var(--bg));stroke:color-mix(in srgb,var(--c) 70%,transparent)}
.sl.on .sl-r{fill:color-mix(in srgb,var(--c) 20%,var(--bg));stroke:color-mix(in srgb,var(--c) 70%,transparent)}
.sl.on .sl-i{fill:color-mix(in srgb,var(--c) 30%,transparent);opacity:1;stroke-dasharray:none}
.sl.on{transform:translate(46px,26px);filter:drop-shadow(0 18px 34px color-mix(in srgb,var(--c) 35%,transparent))}
.sl.above{transform:translate(0,-12px)}
.sl.below{transform:translate(0,12px)}
.sl.above,.sl.below{opacity:.8}
/* first time the stack comes into view the layers drop in, bottom one first */
.stk.pre .sl{opacity:0;transform:translate(0,-60px)}
.stk.entering .sl{transition-delay:calc(var(--d) * 90ms)}
.lb{cursor:pointer;outline:none}
.lb text{font-size:13px;letter-spacing:.04em;fill:var(--muted);transition:fill .4s var(--ease)}
.lb .num{fill:var(--c);opacity:.6}
.lb line{stroke:var(--line);stroke-width:1;transition:stroke .4s var(--ease)}
.lb:hover text,.lb.on text{fill:var(--ink)}
.lb.on .num{opacity:1}
.lb.on line{stroke:var(--c)}
.lb:focus-visible text{text-decoration:underline}
/* the text side */
.ucv-ps{display:grid;min-width:0}
.ucv-p{--c:var(--blue);grid-area:1/1;display:flex;flex-direction:column;gap:clamp(18px,2.4vh,32px);
  opacity:0;visibility:hidden;transform:translateY(18px);
  transition:opacity .35s var(--ease),transform .6s var(--ease),visibility 0s linear .35s}
.ucv-p.on{opacity:1;visibility:visible;transform:none;transition:opacity .6s var(--ease) .12s,transform .9s var(--ease) .12s,visibility 0s}
.ucv-k{display:flex;align-items:center;gap:12px;font-size:clamp(15px,1.05vw,20px);font-weight:500;letter-spacing:-.015em}
.ucv-k .n{font-family:var(--mono);font-size:12.5px;letter-spacing:.04em;color:var(--c);display:flex;align-items:center;gap:8px}
.ucv-k .n::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.ucv-k .n i{font-style:normal;color:var(--muted)}
.ucv-p h3{font-size:clamp(30px,3.1vw,60px);font-weight:500;letter-spacing:-.045em;line-height:1.02}
.ucv-p h3 span{display:block;color:var(--c)}
.ucv-list{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:clamp(10px,1.4vh,16px) clamp(18px,2vw,36px);font-size:clamp(14.5px,.98vw,18.5px);line-height:1.38}
.ucv-list li{display:grid;grid-template-columns:18px minmax(0,1fr);gap:12px;align-items:start}
.ucv-list svg{width:18px;height:18px;margin-top:.1em;border-radius:50%;padding:3.5px;background:color-mix(in srgb,var(--c) 16%,transparent);
  fill:none;stroke:var(--c);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ucv-foot{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding-top:clamp(14px,2vh,24px);border-top:1px solid var(--line)}
.ucv-foot .k{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-right:6px}
.ucv-foot a{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 13px;border-radius:32px;border:1px solid var(--line);
  font-size:13.5px;font-weight:500;color:var(--ink);text-decoration:none;white-space:nowrap;
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucv-foot a::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
.ucv-foot a svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-2px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucv-foot a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,transparent)}
.ucv-foot a:hover svg{transform:translate(2px,-2px);opacity:1}
/* pinned: heading + stack + text fill one screen, the scroll track gives one step per team */
.ucs.on{height:calc(100vh + 4 * var(--step,55vh))}
.ucs.on .ucs-pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;
  padding-top:clamp(70px,10vh,120px);padding-bottom:clamp(16px,4vh,48px);overflow:hidden;
  margin:0 calc(-1 * var(--gx));padding-left:var(--gx);padding-right:var(--gx)}
#about .ucs.on .eyebrow{margin-bottom:clamp(14px,2.2vh,40px)}
.ucs.on .ucv{flex:1;min-height:0}
.ucs.on .stk{height:100%}
.ucs.on .stk svg{width:auto;height:100%;max-height:min(62vh,620px)}
@media (max-width:1100px){ .ucv-list{grid-template-columns:1fr} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr}
  .ucv{grid-template-columns:1fr;gap:8px;align-items:start}
  .ucs.on .uc-intro{display:none}
  .ucs.on .ucv{flex:none}
  .ucs.on .stk{height:auto}
  .ucs.on .stk svg{width:100%;height:auto;max-height:30vh}
  .lb text{font-size:24px}
  .ucv-p h3 span{display:inline}
  .ucv-p{gap:14px} }
@media (max-height:760px) and (min-width:801px){ .ucs.on .uc-intro{font-size:15px} .ucs.on .statement{font-size:clamp(28px,4vw,56px)} }
'''
s = s[:a] + css + s[b:]
for k in ('amber', 'green', 'violet', 'pink'):
    s = s.replace(f'.ucg-c.{k}{{', f':is(.sl,.lb,.ucv-p).{k}{{')
a = s.index('/* narrower screens: same five columns')
b = s.index('\n', s.index('@media (max-width:800px){ .uc-head{grid-template-columns:1fr} .ucg{', a)) + 1
s = s[:a] + s[b:]
assert '.ucg' not in s.split('</style>')[0], 'leftover five-column css'
# .sl / .lb default colour
s = s.replace('.sl{transition:', '.sl,.lb{--c:var(--blue)}\n.sl{transition:', 1)

# ---------- HTML ----------
panels = []
for i, (cls, short, team, h1, h2, items, prods) in enumerate(T, 1):
    li = ''.join(f'<li>{CK}<span>{x}</span></li>' for x in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    on = i == 1
    panels.append(f'<article class="ucv-p {cls}{" on" if on else ""}"{"" if on else " inert"}>'
                  f'<p class="ucv-k"><span class="n">0{i} <i>/ 05</i></span>{team}</p><h3>{h1} <span>{h2}</span></h3>'
                  f'<ul class="ucv-list">{li}</ul><div class="ucv-foot"><span class="k">Runs on</span>{pr}</div></article>')
a = s.index('  <div class="eyebrow">Use cases</div>', s.index('<section id="about">'))
b = s.index('  <div class="ucg-wrap fade">')
head = s[a:b]
c = s.index('  <div class="uc-cta fade">')
html = ('  <div class="ucs">\n   <div class="ucs-pin">\n' + head +
        '    <div class="ucv">\n      <div class="stk pre">' + svg + '</div>\n'
        '      <div class="ucv-ps" aria-live="polite">\n        ' + '\n        '.join(panels) + '\n      </div>\n    </div>\n   </div>\n  </div>\n')
s = s[:a] + html + s[c:]

# ---------- JS (inside the main module: gsap, ScrollTrigger, lenis, reduced) ----------
js = r'''
/* use cases v2: the stack. One layer per team; each scroll step pulls the next one out */
(()=>{
  const wrap=document.querySelector('.ucs'); if(!wrap) return;
  const stk=wrap.querySelector('.stk'), sl=[...wrap.querySelectorAll('.sl')].reverse(), lb=[...wrap.querySelectorAll('.lb')],
        ps=[...wrap.querySelectorAll('.ucv-p')], N=ps.length-1;
  let cur=-1;
  const set=k=>{ if(k===cur) return; cur=k;
    sl.forEach((g,j)=>{g.classList.toggle('on',j===k);g.classList.toggle('above',j<k);g.classList.toggle('below',j>k);});
    lb.forEach((g,j)=>{g.classList.toggle('on',j===k);g.setAttribute('aria-pressed',j===k);});
    ps.forEach((p,j)=>{p.classList.toggle('on',j===k);p.inert=j!==k;}); };
  set(0);
  const enter=()=>{ stk.classList.add('entering'); requestAnimationFrame(()=>stk.classList.remove('pre'));
    setTimeout(()=>stk.classList.remove('entering'),1400); };
  let go=k=>set(k);
  lb.forEach((g,k)=>{ g.addEventListener('click',()=>go(k));
    g.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){e.preventDefault();go(k);} }); });
  if(reduced){ stk.classList.remove('pre'); return; }
  ScrollTrigger.create({trigger:stk,start:'top 85%',once:true,onEnter:enter});
  wrap.classList.add('on');
  const st=ScrollTrigger.create({trigger:wrap,start:'top top',end:'bottom bottom',invalidateOnRefresh:true,
    onUpdate:self=>set(Math.min(N,Math.round(self.progress*N)))});
  wrap._st=st;
  const stepY=k=>st.start+(st.end-st.start)*k/N;
  go=k=>lenis.scrollTo(stepY(k),{duration:1});
  /* settle on a whole team: after a scroll stops inside the section, finish the move in the direction it was going */
  let dir=1, snapping=false;
  lenis.on('scroll',({direction})=>{ if(direction) dir=direction; });
  ScrollTrigger.addEventListener('scrollEnd',()=>{
    if(snapping){snapping=false;return;}
    const y=lenis.scroll; if(y<=st.start+2||y>=st.end-2) return;
    const p=st.progress*N, k=Math.max(0,Math.min(N,dir>0?Math.ceil(p-.12):Math.floor(p+.12)));
    if(Math.abs(stepY(k)-y)<2) return;
    snapping=true; lenis.scrollTo(stepY(k),{duration:.7,easing:t=>1-Math.pow(1-t,3)});
  });
  /* content above can grow after load (images); keep the scroll positions in step with the layout */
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
print('ok', VW, VH)
