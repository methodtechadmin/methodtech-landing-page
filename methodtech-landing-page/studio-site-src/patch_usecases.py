import re, sys
p = sys.argv[1]
s = open(p).read()

# ---------- CSS ----------
old_css_start = s.index('.uc{list-style:none;')
old_css_end = s.index('.flow{margin-top:')
css = r'''.uc-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,26em);gap:4vw;align-items:end}
.uc-intro{font-size:clamp(16px,1.15vw,22px);line-height:1.5;color:var(--muted);letter-spacing:-.005em}
.uc-intro b{font-weight:500;color:var(--ink)}
.uc2{list-style:none;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(12px,1vw,20px);margin-top:clamp(56px,9vh,120px)}
.uc2 > li{grid-column:span 2}
.uc2 > li.wide{grid-column:span 3}
.ucc{--c:var(--blue);position:relative;isolation:isolate;height:100%;display:flex;flex-direction:column;overflow:hidden;
  padding:clamp(22px,1.9vw,38px);border-radius:clamp(18px,1.4vw,28px);border:1px solid var(--line);
  background:linear-gradient(180deg,color-mix(in srgb,var(--surface) 94%,var(--ink) 6%),var(--surface) 46%);
  transition:border-color .5s var(--ease)}
/* accent rule along the top edge: a short stub that runs the full width on hover */
.ucc::before{content:"";position:absolute;left:0;top:0;height:2px;width:100%;background:var(--c);transform:scaleX(.14);transform-origin:left;
  transition:transform .9s var(--ease)}
/* soft light that follows the pointer */
.ucc::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;opacity:0;transition:opacity .5s var(--ease);
  background:radial-gradient(420px circle at var(--mx,50%) var(--my,0%),color-mix(in srgb,var(--c) 12%,transparent),transparent 70%)}
.ucc:hover{border-color:color-mix(in srgb,var(--c) 40%,var(--line))}
.ucc:hover::before{transform:scaleX(1)}
.ucc:hover::after{opacity:1}
.ucc-top{display:flex;justify-content:space-between;align-items:center;gap:12px;font-family:var(--mono);font-size:clamp(11.5px,.72vw,14px);
  text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ucc-n{color:var(--c);font-weight:600}
.ucc-team{text-align:right}
.ucc h3{margin-top:clamp(28px,3vw,60px);font-size:clamp(24px,1.85vw,38px);font-weight:500;letter-spacing:-.035em;line-height:1.08;max-width:15em}
.ucc h3 span{display:block;color:var(--muted)}
.ucc-list{list-style:none;margin-top:clamp(22px,2vw,40px);display:grid;gap:clamp(10px,.8vw,16px) 2.4vw;font-size:clamp(15px,1vw,19px);line-height:1.4}
.wide .ucc-list{grid-template-columns:1fr 1fr}
.ucc-list li{position:relative;padding-left:22px}
.ucc-list li::before{content:"";position:absolute;left:0;top:.7em;width:10px;height:1.5px;border-radius:2px;background:var(--c)}
.ucc-foot{margin-top:auto;padding-top:clamp(26px,2.4vw,48px)}
.ucc-foot .k{display:block;padding-top:clamp(16px,1.3vw,24px);border-top:1px solid var(--line);font-family:var(--mono);font-size:11.5px;
  text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ucc-prods{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.ucc-prods a{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 14px;border-radius:34px;border:1px solid var(--line);
  font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;background:var(--surface);
  transition:border-color .35s var(--ease),background-color .35s var(--ease)}
.ucc-prods a::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
.ucc-prods a svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;
  margin-right:-3px;opacity:.45;transition:transform .35s var(--ease),opacity .35s var(--ease)}
.ucc-prods a:hover{border-color:color-mix(in srgb,var(--c) 60%,transparent);background:color-mix(in srgb,var(--c) 10%,var(--surface))}
.ucc-prods a:hover svg{transform:translate(2px,-2px);opacity:1}
.uc-cta{margin-top:clamp(12px,1vw,20px);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;
  padding:clamp(18px,1.5vw,30px) clamp(22px,1.9vw,38px);border-radius:clamp(18px,1.4vw,28px);border:1px dashed var(--line)}
.uc-cta p{font-size:clamp(17px,1.2vw,23px);letter-spacing:-.015em;line-height:1.35}
.uc-cta p span{color:var(--muted)}
.uc-cta .pill{text-transform:none}
@media (max-width:1100px){ .uc2{grid-template-columns:1fr 1fr} .uc2 > li,.uc2 > li.wide{grid-column:span 1} .uc2 > li:last-child{grid-column:span 2} }
@media (max-width:800px){ .uc-head{grid-template-columns:1fr} }
@media (max-width:700px){ .uc2{grid-template-columns:1fr} .uc2 > li:last-child{grid-column:auto} .wide .ucc-list{grid-template-columns:1fr} }
'''
s = s[:old_css_start] + css + s[old_css_end:]

# light theme: deeper accents so they hold up on white
s = s.replace('.flow-svg{display:block;', '.ucc.amber{--c:#f0a23b}.ucc.green{--c:#34d3a0}.ucc.violet{--c:#9b8cff}.ucc.pink{--c:#ff6b9a}\n'
  ':root:not([data-theme="dark"]) .ucc.amber{--c:#b86e00}:root:not([data-theme="dark"]) .ucc.green{--c:#0f8f6a}'
  ':root:not([data-theme="dark"]) .ucc.violet{--c:#6a55e6}:root:not([data-theme="dark"]) .ucc.pink{--c:#d63a72}\n.flow-svg{display:block;', 1)

# ---------- HTML ----------
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
NAMES = {'alpha-machine':'Alpha Machine','strategy-builder':'Strategy Builder','portfolio-construction':'Portfolio Construction',
         'risk-model':'Risk Model','wealth-management':'Wealth Management','analytics':'Analytics'}
def card(n, cls, team, h1, h2, items, prods, wide=False):
    li = ''.join(f'<li>{i}</li>' for i in items)
    pr = ''.join(f'<a href="product.html?p={x}" data-hover>{NAMES[x]}{ARR}</a>' for x in prods)
    return (f'<li class="fade{" wide" if wide else ""}"><article class="ucc {cls}">'
            f'<div class="ucc-top"><span class="ucc-n">{n}</span><span class="ucc-team">{team}</span></div>'
            f'<h3>{h1} <span>{h2}</span></h3><ul class="ucc-list">{li}</ul>'
            f'<div class="ucc-foot"><span class="k">Runs on</span><div class="ucc-prods">{pr}</div></div></article></li>\n')

cards = (
  card('01','','Quantitative Investment Teams','Idea to live strategy.','One pipeline.',
       ['Build custom alpha signals','Backtest point-in-time, with costs','Optimize under real constraints','Deploy, rebalance, monitor'],
       ['alpha-machine','strategy-builder','portfolio-construction']) +
  card('02','amber','Fundamental Investment Teams','Deeper research.','No hidden bets.',
       ['Screen and score any universe','Research deeper with AI, no code','Expose hidden factor and sector bets','Optimize around your conviction'],
       ['alpha-machine','risk-model','portfolio-construction']) +
  card('03','green','Wealth Management Teams','Pick managers on skill,','not rankings.',
       ['Screen the full fund universe','Separate skill from factor and luck','Build and benchmark fund baskets','Defend every recommendation'],
       ['wealth-management','analytics']) +
  card('04','violet','ETF &amp; Index Product Teams','Indices that do','exactly what they claim.',
       ['Define factor or thematic rules','Backtest with costs and liquidity','Monitor exposure and tracking error','Explain performance to clients'],
       ['strategy-builder','risk-model','analytics'], wide=True) +
  card('05','pink','Risk &amp; CIO Office','Every book.','One live risk view.',
       ['Decompose risk across every portfolio','Spot crowded factor and stock bets','Attribute returns to their real drivers','Flag drift and concentration early'],
       ['risk-model','analytics'], wide=True)
)

BOOK = 'https://bookings.cloud.microsoft/book/MethodTech1@methodtech.in/?ismsaljsauthenabled'
new_html = ('''<div class="uc-head">
    <p class="statement" id="statement">
      <span class="sline">Five teams.</span>
      <span class="sline">One stack.</span>
    </p>
    <p class="uc-intro fade"><b>Same data, same risk model, same optimizer.</b> Pick your workflow. The infrastructure is already built.</p>
  </div>
  <ul class="uc2">
''' + cards + '''  </ul>
  <div class="uc-cta fade">
    <p>Not sure where you fit? <span>Walk through your workflow with the founder.</span></p>
    <a class="pill dark" href="''' + BOOK + '''" data-hover><span class="arr"></span><span class="roll"><b>Request Demo</b><b>Request Demo</b></span></a>
  </div>
''')
a = s.index('  <p class="statement" id="statement">')
b = s.index('  <figure class="flow2" id="flow2">')
s = s[:a] + new_html + s[b:]

# ---------- JS: pointer light ----------
js = '''
/* use-case cards: soft light follows the pointer */
document.querySelectorAll('.ucc').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();
  c.style.setProperty('--mx',(e.clientX-r.left)+'px'); c.style.setProperty('--my',(e.clientY-r.top)+'px');}));
'''
i = s.rindex('</script>')
s = s[:i] + js + s[i:]
open(p, 'w').write(s)
print('ok')
