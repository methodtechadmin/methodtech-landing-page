import sys
p = sys.argv[1]
s = open(p).read()

# ---------- CSS: replace the bento styles ----------
a = s.index('.uc-head{display:grid;')
b = s.index('.flow{margin-top:')
css = r'''.uc-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,26em);gap:4vw;align-items:end}
.uc-intro{font-size:clamp(16px,1.15vw,22px);line-height:1.5;color:var(--muted);letter-spacing:-.005em}
.uc-intro b{font-weight:500;color:var(--ink)}
/* Use cases: an editorial list, one full-width row per team, divided by hairlines */
.uc2{list-style:none;margin-top:clamp(56px,9vh,120px);border-bottom:1px solid var(--line)}
.ucc{--c:var(--blue);position:relative;display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.25fr) minmax(0,1.55fr);
  gap:clamp(20px,3vw,72px);padding:clamp(30px,3.2vw,60px) 0;border-top:1px solid var(--line)}
/* the hairline above each row fills with the team colour on hover */
.ucc::before{content:"";position:absolute;left:0;right:0;top:-1px;height:1px;background:var(--c);transform:scaleX(0);transform-origin:left;
  transition:transform 1s var(--ease)}
.ucc:hover::before{transform:scaleX(1)}
.ucr-id{display:flex;flex-direction:column;gap:12px;font-family:var(--mono);text-transform:uppercase;letter-spacing:.06em;
  font-size:clamp(11.5px,.72vw,14px);color:var(--muted);padding-top:.5em}
.ucc-n{display:flex;align-items:center;gap:10px;color:var(--c);font-weight:600}
.ucc-n::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.ucc-team{max-width:14em;font-family:Inter,system-ui,sans-serif;text-transform:none;letter-spacing:-.015em;font-size:clamp(18px,1.3vw,25px);font-weight:500;line-height:1.25;color:var(--ink)}
.ucc h3{font-size:clamp(26px,2.3vw,46px);font-weight:500;letter-spacing:-.04em;line-height:1.04}
.ucc h3 span{display:block;color:var(--muted);transition:color .6s var(--ease)}
.ucc:hover h3 span{color:var(--c)}
.ucc-list{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,1vw,18px) clamp(20px,2vw,40px);
  font-size:clamp(15px,1vw,19px);line-height:1.4;padding-top:.35em}
.ucc-list li{position:relative;padding-left:22px}
.ucc-list li::before{content:"";position:absolute;left:0;top:calc(.7em - 1px);width:10px;height:2px;border-radius:2px;background:var(--c)}
.ucc-prods{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:clamp(22px,1.8vw,34px)}
.ucc-prods .k{font-family:var(--mono);font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-right:8px}
.ucc-prods a{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 14px;border-radius:34px;border:1px solid var(--line);
  font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucc-prods a::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
.ucc-prods a svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-3px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucc-prods a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,transparent)}
.ucc-prods a:hover svg{transform:translate(2px,-2px);opacity:1}
.uc-cta{margin-top:clamp(36px,4vw,72px);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.uc-cta p{font-size:clamp(17px,1.2vw,23px);letter-spacing:-.015em;line-height:1.35}
.uc-cta p span{color:var(--muted)}
.uc-cta .pill{text-transform:none}
@media (max-width:1500px){ .ucc-list{grid-template-columns:1fr} }
@media (max-width:1100px){ .ucc{grid-template-columns:minmax(0,1fr) minmax(0,1.4fr)} .ucr-body{grid-column:2} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr} }
@media (max-width:700px){ .ucc{grid-template-columns:1fr;gap:18px} .ucr-body{grid-column:auto} .ucr-id{gap:8px;padding-top:0} .ucc-list{grid-template-columns:1fr} }
'''
s = s[:a] + css + s[b:]

# ---------- HTML: rows instead of cards ----------
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
NAMES = {'alpha-machine':'Alpha Machine','strategy-builder':'Strategy Builder','portfolio-construction':'Portfolio Construction',
         'risk-model':'Risk Model','wealth-management':'Wealth Management','analytics':'Analytics'}
def row(n, cls, team, h1, h2, items, prods):
    li = ''.join(f'<li>{i}</li>' for i in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    return (f'<li class="fade"><article class="ucc {cls}">'
            f'<div class="ucr-id"><span class="ucc-n">{n}</span><span class="ucc-team">{team}</span></div>'
            f'<h3>{h1} <span>{h2}</span></h3>'
            f'<div class="ucr-body"><ul class="ucc-list">{li}</ul><div class="ucc-prods"><span class="k">Runs on</span>{pr}</div></div>'
            f'</article></li>\n')
rows = (
  row('01','','Quantitative Investment Teams','Idea to live strategy.','One pipeline.',
      ['Build custom alpha signals','Backtest point-in-time, with costs','Optimize under real constraints','Deploy, rebalance, monitor'],
      ['alpha-machine','strategy-builder','portfolio-construction']) +
  row('02','amber','Fundamental Investment Teams','Deeper research.','No hidden bets.',
      ['Screen and score any universe','Research deeper with AI, no code','Expose hidden factor and sector bets','Optimize around your conviction'],
      ['alpha-machine','risk-model','portfolio-construction']) +
  row('03','green','Wealth Management Teams','Pick managers on skill,','not rankings.',
      ['Screen the full fund universe','Separate skill from factor and luck','Build and benchmark fund baskets','Defend every recommendation'],
      ['wealth-management','analytics']) +
  row('04','violet','ETF &amp; Index Product Teams','Indices that do','exactly what they claim.',
      ['Define factor or thematic rules','Backtest with costs and liquidity','Monitor exposure and tracking error','Explain performance to clients'],
      ['strategy-builder','risk-model','analytics']) +
  row('05','pink','Risk &amp; CIO Office','Every book.','One live risk view.',
      ['Decompose risk across every portfolio','Spot crowded factor and stock bets','Attribute returns to their real drivers','Flag drift and concentration early'],
      ['risk-model','analytics'])
)
a = s.index('  <ul class="uc2">')
b = s.index('  <div class="uc-cta fade">')
s = s[:a] + '  <ul class="uc2">\n' + rows + '  </ul>\n' + s[b:]

# pointer-glow script no longer needed
s = s.replace('''
/* use-case cards: soft light follows the pointer */
document.querySelectorAll('.ucc').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();
  c.style.setProperty('--mx',(e.clientX-r.left)+'px'); c.style.setProperty('--my',(e.clientY-r.top)+'px');}));
''', '\n')
open(p, 'w').write(s)
print('ok')
