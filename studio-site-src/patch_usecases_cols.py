import sys
# Use cases v2: all five teams side by side in one frame. Input is the switcher version (patch_usecases_tabs.py output).
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

a = s.index('/* Use cases: one compact switcher')
b = s.index('.flow{margin-top:')
css = r'''/* Use cases v2: every team visible at once, five aligned columns in one frame */
.ucg-wrap{margin-top:clamp(40px,6vh,80px);border:1px solid var(--line);border-radius:clamp(16px,1.3vw,28px);background:var(--line);
  overflow-x:auto;scrollbar-width:none;scroll-snap-type:x mandatory}
.ucg-wrap::-webkit-scrollbar{display:none}
.ucg{list-style:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-template-rows:repeat(4,auto);gap:0 1px}
.ucg-c{--c:var(--blue);grid-row:span 4;display:grid;grid-template-rows:subgrid;row-gap:clamp(16px,1.3vw,26px);position:relative;
  padding:clamp(22px,1.7vw,34px) clamp(18px,1.4vw,30px) clamp(20px,1.5vw,30px);background:var(--surface);scroll-snap-align:start;
  transition:background-color .5s var(--ease)}
/* a team-colour line on top of each column; together they read as one segmented bar */
.ucg-c::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:var(--c);opacity:.85}
.ucg-c::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .6s var(--ease);
  background:radial-gradient(90% 55% at 50% 0%,color-mix(in srgb,var(--c) 14%,transparent),transparent 75%)}
.ucg-c:hover::after{opacity:1}
.ucg-top{display:flex;flex-direction:column;gap:10px}
.ucg-top .n{font-family:var(--mono);font-size:12px;letter-spacing:.04em;color:var(--c);display:flex;align-items:center;gap:8px}
.ucg-top .n::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--c)}
.ucg-top .t{font-size:clamp(15px,1vw,19px);font-weight:500;letter-spacing:-.015em;line-height:1.25;color:var(--ink)}
.ucg-c h3{font-size:clamp(20px,1.5vw,30px);font-weight:500;letter-spacing:-.035em;line-height:1.08}
.ucg-c h3 span{color:var(--c)}
.ucg-list{list-style:none;display:flex;flex-direction:column;gap:clamp(9px,.7vw,13px);font-size:clamp(13.5px,.86vw,16.5px);line-height:1.38;color:color-mix(in srgb,var(--ink) 86%,transparent)}
.ucg-list li{display:grid;grid-template-columns:16px minmax(0,1fr);gap:10px;align-items:start}
.ucg-list svg{width:16px;height:16px;margin-top:.12em;border-radius:50%;padding:3px;background:color-mix(in srgb,var(--c) 16%,transparent);
  fill:none;stroke:var(--c);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ucg-foot{align-self:start;align-content:start;padding-top:clamp(14px,1.1vw,20px);border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:6px}
.ucg-foot .k{width:100%;font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:4px}
.ucg-foot a{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 11px;border-radius:30px;border:1px solid var(--line);
  font-size:13px;font-weight:500;color:var(--ink);text-decoration:none;white-space:nowrap;position:relative;z-index:1;
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucg-foot a::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--c)}
.ucg-foot a svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-2px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucg-foot a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,var(--surface))}
.ucg-foot a:hover svg{transform:translate(2px,-2px);opacity:1}
.uc-cta{margin-top:clamp(28px,3vw,48px);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.uc-cta p{font-size:clamp(17px,1.2vw,23px);letter-spacing:-.015em;line-height:1.35}
.uc-cta p span{color:var(--muted)}
.uc-cta .pill{text-transform:none}
/* narrower screens: same five columns, swiped sideways */
@media (max-width:1180px){ .ucg{grid-template-columns:repeat(5,minmax(250px,1fr))} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr} .ucg{grid-template-columns:repeat(5,78vw)} .ucg-c{padding:22px 20px} }
'''
s = s[:a] + css + s[b:]
for k in ('amber', 'green', 'violet', 'pink'):
    s = s.replace(f'.uct.{k},.ucp.{k}{{', f'.ucg-c.{k}{{')
s = s.replace(':is(.uct,.ucp).', '.ucg-c.')
assert '.uct' not in s.split('</style>')[0] and '.ucp' not in s.split('</style>')[0], 'leftover switcher css'

ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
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
cols = []
for i, (cls, team, h1, h2, items, prods) in enumerate(T, 1):
    li = ''.join(f'<li>{CK}<span>{x}</span></li>' for x in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    cols.append(f'<li class="ucg-c {cls}"><div class="ucg-top"><span class="n">0{i}</span><span class="t">{team}</span></div>'
                f'<h3>{h1} <span>{h2}</span></h3><ul class="ucg-list">{li}</ul>'
                f'<div class="ucg-foot"><span class="k">Runs on</span>{pr}</div></li>')
html = '  <div class="ucg-wrap fade">\n    <ul class="ucg">\n      ' + '\n      '.join(cols) + '\n    </ul>\n  </div>\n'
a = s.index('  <div class="ucx fade">')
b = s.index('  <div class="uc-cta fade">')
s = s[:a] + html + s[b:]

a = s.index('<script>\n/* use cases switcher */')
b = s.index('</script>\n</body>') + len('</script>\n')
s = s[:a] + s[b:]
open(dst, 'w').write(s)
print('ok')
