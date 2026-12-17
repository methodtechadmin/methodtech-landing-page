import sys
# v3 bento: tighter spacing, team names as the card titles
p = sys.argv[1]
s = open(p).read()
R = [
 ('margin-top:clamp(56px,9vh,120px)}\n.uc2 > li{', 'margin-top:clamp(36px,5vh,64px)}\n.uc2 > li{'),
 ('padding:clamp(22px,1.9vw,38px);border-radius:clamp(18px,1.4vw,28px);border:1px solid var(--line);\n  background:linear',
  'padding:clamp(20px,1.5vw,30px) clamp(20px,1.6vw,32px);border-radius:clamp(16px,1.2vw,24px);border:1px solid var(--line);\n  background:linear'),
 ('''.ucc-top{display:flex;justify-content:space-between;align-items:center;gap:12px;font-family:var(--mono);font-size:clamp(11.5px,.72vw,14px);
  text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ucc-n{color:var(--c);font-weight:600}
.ucc-team{text-align:right}''',
  '''.ucc-top{display:flex;align-items:center;gap:12px}
.ucc-n{flex:none;display:inline-flex;align-items:center;justify-content:center;min-width:34px;height:24px;padding:0 8px;border-radius:24px;
  font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.02em;color:var(--c);
  background:color-mix(in srgb,var(--c) 14%,transparent);border:1px solid color-mix(in srgb,var(--c) 35%,transparent)}
.ucc-team{font-size:clamp(17px,1.2vw,23px);font-weight:600;letter-spacing:-.02em;line-height:1.2;color:var(--ink)}'''),
 ('.ucc h3{margin-top:clamp(28px,3vw,60px);font-size:clamp(24px,1.85vw,38px);',
  '.ucc h3{margin-top:clamp(12px,1.1vw,20px);font-size:clamp(21px,1.5vw,30px);'),
 ('.ucc-list{align-self:start;list-style:none;margin-top:clamp(22px,2vw,40px);display:grid;gap:clamp(10px,.8vw,16px) 2.4vw;font-size:clamp(15px,1vw,19px);',
  '.ucc-list{align-self:start;list-style:none;margin-top:clamp(14px,1.2vw,22px);display:grid;gap:clamp(7px,.55vw,11px) 2.4vw;font-size:clamp(14.5px,.92vw,17.5px);'),
 ('.ucc-foot{align-self:start;padding-top:clamp(26px,2.4vw,48px)}', '.ucc-foot{align-self:start;padding-top:clamp(16px,1.3vw,24px)}'),
 ('.ucc-foot .k{display:block;padding-top:clamp(16px,1.3vw,24px);', '.ucc-foot .k{display:block;padding-top:clamp(12px,.9vw,16px);'),
 ('.ucc-prods{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}', '.ucc-prods{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}'),
 ('gap:8px;height:34px;padding:0 14px;border-radius:34px;border:1px solid var(--line);\n  font-size:14px;',
  'gap:7px;height:30px;padding:0 12px;border-radius:30px;border:1px solid var(--line);\n  font-size:13.5px;'),
 ('.uc2 > li{grid-column:span 2;grid-row:span 4;display:grid;grid-template-rows:subgrid;margin-bottom:clamp(12px,1vw,20px)}',
  '.uc2 > li{grid-column:span 2;grid-row:span 4;display:grid;grid-template-rows:subgrid;margin-bottom:clamp(10px,.8vw,16px)}'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('ok')
