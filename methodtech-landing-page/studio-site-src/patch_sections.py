import sys
# One header style for Products, Use cases and the flowchart (now its own section), and matching box corners.
p = sys.argv[1]
s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)

# ---------- CSS ----------
rep('''.work-head{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:clamp(28px,5vh,56px)}
.work-head h2{font-size:clamp(32px,5vw,72px);font-weight:500;letter-spacing:-.05em;line-height:.95;white-space:nowrap}
.work-head p{flex:0 1 24em;min-width:0;text-align:right;font-size:24px;font-weight:400;line-height:1.35;letter-spacing:-.01em;text-wrap:balance}
''', '''/* section header, shared by Products, Use cases and How it works: label, title, two-tone intro */
.sec-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,26em);column-gap:4vw;align-items:end;margin-bottom:clamp(32px,5.5vh,64px)}
.sec-head .eyebrow{grid-column:1/-1;font-family:var(--mono);font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.06em;
  display:flex;align-items:center;gap:10px;margin-bottom:clamp(16px,2.6vh,32px)}
.sec-head .eyebrow::before{content:"";width:10px;height:10px;border-radius:50%;background:var(--blue)}
.sec-title{font-size:clamp(32px,5vw,72px);font-weight:500;letter-spacing:-.05em;line-height:.98;text-wrap:balance}
.sec-intro{font-size:clamp(16px,1.15vw,22px);line-height:1.5;color:var(--muted);letter-spacing:-.005em;text-wrap:pretty}
.sec-intro b{font-weight:500;color:var(--ink)}
#flow{position:relative;padding:16vh var(--gx) 18vh}
''')
rep('#about{padding:16vh var(--gx) 20vh}', '#about{padding:16vh var(--gx) 0}')
rep('''#about .eyebrow{font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.06em;margin-bottom:40px;display:flex;align-items:center;gap:10px}
#about .eyebrow::before{content:"";width:10px;height:10px;border-radius:50%;background:var(--blue)}
''', '')
rep('''  .work-head{flex-direction:column;align-items:flex-start}
  .work-head p{text-align:left}''', '''  .sec-head{grid-template-columns:1fr;row-gap:14px}''')
# same corners as the product cards
rep('.ucx{margin-top:clamp(40px,6vh,80px);display:grid;grid-template-columns:minmax(280px,.85fr) minmax(0,2fr);\n  border:1px solid var(--line);border-radius:clamp(16px,1.3vw,28px);',
    '.ucx{display:grid;grid-template-columns:minmax(280px,.85fr) minmax(0,2fr);\n  border:1px solid var(--line);border-radius:22px;')
rep('position:relative;margin-top:clamp(56px,8vh,110px);border-radius:clamp(20px,1.6vw,34px);overflow:hidden;isolation:isolate;',
    'position:relative;border-radius:22px;overflow:hidden;isolation:isolate;')

# ---------- HTML ----------
rep('''  <div class="work-head">
    <h2 class="split reveal">Products</h2>
    <p class="fade">Build, test, optimize and deploy systematic strategies on an institutional-grade stack.</p>
  </div>''', '''  <div class="sec-head">
    <div class="eyebrow">Products</div>
    <h2 class="sec-title split reveal">Six products. One platform.</h2>
    <p class="sec-intro fade"><b>Build, test, optimize and deploy</b> systematic strategies on an institutional-grade stack.</p>
  </div>''')
rep('''  <div class="eyebrow">Use cases</div>
<div class="uc-head">
    <p class="statement" id="statement">
      <span class="sline">Five teams. One stack.</span>
    </p>
    <p class="uc-intro fade"><b>Same data, same risk model, same optimizer.</b> Pick your workflow. The infrastructure is already built.</p>
  </div>''', '''  <div class="sec-head">
    <div class="eyebrow">Use cases</div>
    <h2 class="sec-title split reveal" id="statement">Five teams. One stack.</h2>
    <p class="sec-intro fade"><b>Same data, same risk model, same optimizer.</b> Pick your workflow. The infrastructure is already built.</p>
  </div>''')
a = s.index('  <figure class="flow2" id="flow2">')
b = s.index('</figure>', a) + len('</figure>\n')
fig = s[a:b]
s = s[:a] + s[b:]
rep('''</section>
<section id="team">''', '''</section>

<section id="flow">
  <div class="sec-head">
    <div class="eyebrow">How it works</div>
    <h2 class="sec-title split reveal">From raw data to live portfolios.</h2>
    <p class="sec-intro fade"><b>Every product runs on one pipeline,</b> from vendor data all the way to production.</p>
  </div>
''' + fig + '''</section>
<section id="team">''')
open(p, 'w').write(s)
print('ok')
