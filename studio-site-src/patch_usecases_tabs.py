import sys
p = sys.argv[1]
s = open(p).read()

# ---------- CSS: replace the rows styles with the switcher ----------
a = s.index('/* Use cases: an editorial list')
b = s.index('.flow{margin-top:')
css = r'''/* Use cases: one compact switcher, teams on the left, the selected team's workflow on the right */
.ucx{margin-top:clamp(40px,6vh,80px);display:grid;grid-template-columns:minmax(280px,.85fr) minmax(0,2fr);
  border:1px solid var(--line);border-radius:clamp(16px,1.3vw,28px);background:var(--surface);overflow:hidden}
.ucx-tabs{display:flex;flex-direction:column;gap:2px;padding:clamp(8px,.7vw,12px);border-right:1px solid var(--line)}
.uct{--c:var(--blue);appearance:none;border:0;background:none;font:inherit;color:var(--muted);text-align:left;cursor:pointer;position:relative;
  display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:clamp(12px,1vw,18px);
  padding:clamp(14px,1.15vw,22px) clamp(14px,1.2vw,22px);border-radius:clamp(10px,.8vw,14px);
  transition:color .4s var(--ease),background-color .4s var(--ease)}
.uct .n{font-family:var(--mono);font-size:12px;letter-spacing:.04em;color:var(--c);opacity:.55;transition:opacity .4s var(--ease)}
.uct .t{font-size:clamp(15px,1.05vw,20px);font-weight:500;letter-spacing:-.015em;line-height:1.25}
.uct svg{width:16px;height:16px;fill:none;stroke:var(--c);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  opacity:0;transform:translateX(-6px);transition:opacity .4s var(--ease),transform .5s var(--ease)}
.uct::before{content:"";position:absolute;left:0;top:26%;bottom:26%;width:3px;border-radius:3px;background:var(--c);
  transform:scaleY(0);transition:transform .5s var(--ease)}
.uct:hover{color:var(--ink);background:color-mix(in srgb,var(--ink) 4%,transparent)}
.uct.on{color:var(--ink);background:color-mix(in srgb,var(--c) 9%,transparent)}
.uct.on .n{opacity:1}
.uct.on svg{opacity:1;transform:none}
.uct.on::before{transform:none}
.uct:focus-visible{outline:2px solid var(--c);outline-offset:-2px}
.ucx-panels{display:grid;min-width:0}
.ucp{--c:var(--blue);grid-area:1/1;display:flex;flex-direction:column;gap:clamp(22px,2.2vw,40px);padding:clamp(28px,3vw,56px);
  background:radial-gradient(60% 80% at 100% 0%,color-mix(in srgb,var(--c) 11%,transparent),transparent 70%);
  opacity:0;visibility:hidden;transform:translateY(12px);
  transition:opacity .35s var(--ease),transform .6s var(--ease),visibility 0s linear .35s}
.ucp.on{opacity:1;visibility:visible;transform:none;transition:opacity .6s var(--ease) .08s,transform .8s var(--ease) .08s,visibility 0s}
.ucp-k{font-family:var(--mono);font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);display:flex;align-items:center;gap:10px}
.ucp-k::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.ucp h3{font-size:clamp(28px,2.6vw,52px);font-weight:500;letter-spacing:-.04em;line-height:1.04;margin-top:calc(-1 * clamp(8px,1vw,20px))}
.ucp h3 span{color:var(--c)}
.ucp-list{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,1.1vw,20px) clamp(20px,2.4vw,48px);
  font-size:clamp(15px,1vw,19px);line-height:1.4}
.ucp-list li{display:grid;grid-template-columns:20px minmax(0,1fr);gap:12px;align-items:start}
.ucp-list svg{width:20px;height:20px;margin-top:.05em;border-radius:50%;background:color-mix(in srgb,var(--c) 16%,transparent);
  fill:none;stroke:var(--c);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;padding:4px}
.ucp-foot{margin-top:auto;padding-top:clamp(18px,1.6vw,28px);border-top:1px solid var(--line);display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.ucp-foot .k{font-family:var(--mono);font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-right:8px}
.ucp-foot a{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 14px;border-radius:34px;border:1px solid var(--line);
  font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;background:var(--surface);
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucp-foot a::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
.ucp-foot a svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-3px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucp-foot a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,var(--surface))}
.ucp-foot a:hover svg{transform:translate(2px,-2px);opacity:1}
.uc-cta{margin-top:clamp(28px,3vw,48px);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.uc-cta p{font-size:clamp(17px,1.2vw,23px);letter-spacing:-.015em;line-height:1.35}
.uc-cta p span{color:var(--muted)}
.uc-cta .pill{text-transform:none}
@media (max-width:1000px){ .ucp-list{grid-template-columns:1fr} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr}
  .ucx{grid-template-columns:1fr}
  .ucx-tabs{flex-direction:row;overflow-x:auto;scrollbar-width:none;border-right:0;border-bottom:1px solid var(--line)}
  .ucx-tabs::-webkit-scrollbar{display:none}
  .uct{flex:none;grid-template-columns:auto auto;white-space:nowrap;padding:12px 16px}
  .uct svg{display:none}
  .uct::before{left:16px;right:16px;top:auto;bottom:4px;width:auto;height:2px;transform:scaleX(0)}
  .uct.on::before{transform:none}
  .ucp{padding:24px 20px 22px} }
'''
s = s[:a] + css + s[b:]
# colour classes: same palette, now on tabs and panels
s = s.replace('.ucc.amber{--c:#f0a23b}.ucc.green{--c:#34d3a0}.ucc.violet{--c:#9b8cff}.ucc.pink{--c:#ff6b9a}',
              '.amber{--c:#f0a23b}.green{--c:#34d3a0}.violet{--c:#9b8cff}.pink{--c:#ff6b9a}'.replace('.amber', '.uct.amber,.ucp.amber')
              .replace('.green', '.uct.green,.ucp.green').replace('.violet', '.uct.violet,.ucp.violet').replace('.pink', '.uct.pink,.ucp.pink'))
L = ':root:not([data-theme="dark"])'
s = s.replace(f'{L} .ucc.amber{{--c:#b86e00}}{L} .ucc.green{{--c:#0f8f6a}}{L} .ucc.violet{{--c:#6a55e6}}{L} .ucc.pink{{--c:#d63a72}}',
              ''.join(f'{L} :is(.uct,.ucp).{k}{{--c:{v}}}' for k, v in
                      [('amber', '#b86e00'), ('green', '#0f8f6a'), ('violet', '#6a55e6'), ('pink', '#d63a72')]))
assert '.ucc' not in s.split('</style>')[0], 'leftover .ucc css'

# ---------- HTML ----------
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
NAMES = {'alpha-machine': 'Alpha Machine', 'strategy-builder': 'Strategy Builder', 'portfolio-construction': 'Portfolio Construction',
         'risk-model': 'Risk Model', 'wealth-management': 'Wealth Management', 'analytics': 'Analytics'}
T = [
  ('', 'Quantitative Investment Teams', 'Idea to live strategy.', 'One pipeline.',
   ['Build custom alpha signals', 'Backtest point-in-time, with costs', 'Optimize under real constraints', 'Deploy, rebalance, monitor'],
   ['alpha-machine', 'strategy-builder', 'portfolio-construction']),
  ('amber', 'Fundamental Investment Teams', 'Deeper research.', 'No hidden bets.',
   ['Screen and score any universe', 'Research deeper with AI, no code', 'Expose hidden factor and sector bets', 'Optimize around your conviction'],
   ['alpha-machine', 'risk-model', 'portfolio-construction']),
  ('green', 'Wealth Management Teams', 'Pick managers on skill,', 'not rankings.',
   ['Screen the full fund universe', 'Separate skill from factor and luck', 'Build and benchmark fund baskets', 'Defend every recommendation'],
   ['wealth-management', 'analytics']),
  ('violet', 'ETF &amp; Index Product Teams', 'Indices that do', 'exactly what they claim.',
   ['Define factor or thematic rules', 'Backtest with costs and liquidity', 'Monitor exposure and tracking error', 'Explain performance to clients'],
   ['strategy-builder', 'risk-model', 'analytics']),
  ('pink', 'Risk &amp; CIO Office', 'Every book.', 'One live risk view.',
   ['Decompose risk across every portfolio', 'Spot crowded factor and stock bets', 'Attribute returns to their real drivers', 'Flag drift and concentration early'],
   ['risk-model', 'analytics']),
]
tabs, panels = [], []
for i, (cls, team, h1, h2, items, prods) in enumerate(T, 1):
    on = i == 1
    tabs.append(f'<button class="uct {cls}{" on" if on else ""}" role="tab" id="uct-{i}" aria-controls="ucp-{i}" '
                f'aria-selected="{"true" if on else "false"}" tabindex="{0 if on else -1}" data-hover>'
                f'<span class="n">0{i}</span><span class="t">{team}</span>{CHEV}</button>')
    li = ''.join(f'<li>{CK}<span>{x}</span></li>' for x in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    panels.append(f'<div class="ucp {cls}{" on" if on else ""}" role="tabpanel" id="ucp-{i}" aria-labelledby="uct-{i}"{"" if on else " inert"}>'
                  f'<p class="ucp-k">For {team}</p><h3>{h1} <span>{h2}</span></h3><ul class="ucp-list">{li}</ul>'
                  f'<div class="ucp-foot"><span class="k">Runs on</span>{pr}</div></div>')
html = ('  <div class="ucx fade">\n    <div class="ucx-tabs" role="tablist" aria-label="Teams">\n      ' + '\n      '.join(tabs) +
        '\n    </div>\n    <div class="ucx-panels">\n      ' + '\n      '.join(panels) + '\n    </div>\n  </div>\n')
a = s.index('  <ul class="uc2">')
b = s.index('  <div class="uc-cta fade">')
s = s[:a] + html + s[b:]

# ---------- JS: tabs (click, arrow keys, hover on desktop) ----------
js = r'''<script>
/* use cases switcher */
document.querySelectorAll('.ucx').forEach(x=>{
  const tabs=[...x.querySelectorAll('.uct')], ps=[...x.querySelectorAll('.ucp')], bar=x.querySelector('.ucx-tabs');
  let cur=0, hov;
  const sel=(i,focus)=>{ if(i===cur&&!focus) return; cur=i;
    tabs.forEach((t,j)=>{const on=i===j; t.classList.toggle('on',on); t.setAttribute('aria-selected',on); t.tabIndex=on?0:-1;
      ps[j].classList.toggle('on',on); ps[j].inert=!on;});
    if(focus) tabs[i].focus({preventScroll:true});
    if(bar.scrollWidth>bar.clientWidth) bar.scrollTo({left:tabs[i].offsetLeft-16,behavior:'smooth'}); };
  const fine=matchMedia('(hover:hover) and (pointer:fine)');
  tabs.forEach((t,i)=>{
    t.addEventListener('click',()=>sel(i));
    t.addEventListener('pointerenter',()=>{ if(fine.matches){clearTimeout(hov); hov=setTimeout(()=>sel(i),90);} });
    t.addEventListener('pointerleave',()=>clearTimeout(hov));
    t.addEventListener('keydown',e=>{const k={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];
      if(k){e.preventDefault(); sel((i+k+tabs.length)%tabs.length,true);}
      else if(e.key==='Home'||e.key==='End'){e.preventDefault(); sel(e.key==='Home'?0:tabs.length-1,true);} });
  });
});
</script>
</body>'''
assert s.count('</body>') == 1
s = s.replace('</body>', js)
open(p, 'w').write(s)
print('ok')
