import re,json,sys
D=sys.argv[1]+'/'
def L(f): return [l.rstrip('\n') for l in open(D+f+'.txt',encoding='utf8')]
def join(lines):
    paras=[]
    for l in lines:
        l=l.strip()
        if not l: continue
        if paras and (not re.search(r'[.!?:]$',paras[-1]) or re.match(r'^[a-z(,.;—–-]',l)):
            sep='' if re.match(r'^[,.;)]',l) else ' '
            paras[-1]=paras[-1]+sep+l
        else: paras.append(l)
    return [re.sub(r'\s+',' ',p).replace(' ,',',').strip() for p in paras]
def items(lines,start=None,stop=None,maxn=99,stop_titles=()):
    i=0
    if start:
        i=next(k for k,l in enumerate(lines) if re.search(start,l))+1
    out=[];cur=None
    for l in lines[i:]:
        if stop and re.search(stop,l): break
        if l.startswith('<H'):
            if cur: break
            continue
        m=re.match(r'^\[IMG (\S+)\]$',l)
        if m:
            if cur: out.append(cur)
            if len(out)>=maxn: cur=None;break
            cur={'img':m.group(1),'title':None,'body':[]};continue
        if cur is None: continue
        if cur['title'] is None:
            if l in stop_titles: cur=None;break
            cur['title']=l
        else: cur['body'].append(l)
    if cur: out.append(cur)
    for o in out: o['body']=join(o['body'])
    # de-dup consecutive identical items
    res=[]
    for o in out:
        if res and res[-1]['title']==o['title']: continue
        res.append(o)
    return res
def text_after(lines,pat,n=1):
    k=next(k for k,l in enumerate(lines) if re.search(pat,l)); return lines[k+1:k+1+n]
def head(lines):
    k=next(k for k,l in enumerate(lines[2:],2) if l.startswith('<H2>'))
    h=lines[k][5:].strip()
    return h
img=lambda i:f'https://framerusercontent.com/images/{i}.png'
vid=lambda i:f'https://framerusercontent.com/assets/{i}.mp4'

rm=L('risk-model__default'); an=L('analytics__default'); pc=L('portfolio-construction__Features')
sb=L('strategy-builder__Features'); am=L('alpha-machine__Screener_Factor'); wm=L('wealth-management__Scheme_Analytics')
def intro(lines):
    k=next(k for k,l in enumerate(lines[2:],2) if l.startswith('<H2>'))
    out=[]
    for l in lines[k+1:]:
        if l.startswith('<H') or l.startswith('[') or l in ('Features','Screener/Factor','Scheme Analytics'): break
        out.append(l)
    return join(out)
ps_u=L('strategy-builder__Portfolio_Settings__Universe'); ps_o=L('strategy-builder__Portfolio_Settings__Objectives'); ps_c=L('strategy-builder__Portfolio_Settings__Constraints')
def universe(lines):
    k=next(k for k,l in enumerate(lines) if l.startswith('<H5> Universe'))
    im=re.match(r'^\[IMG (\S+)\]$',lines[k-1]).group(1)
    body=lines[k+1:]; body=body[:body.index('Constraints')] if 'Constraints' in body else body
    groups=[];cur=None
    for l in body:
        if l in ('Standard Universes','Screener Universes','Why It Matters'):
            cur={'img':im,'title':l,'body':[]};groups.append(cur)
        elif cur: cur['body'].append(l)
    for g in groups: g['body']=join(g['body'])
    return groups
PS_DESC=next(l for l in ps_u if l.startswith('Portfolio Settings defines'))
ps_variants=[
  {'id':'universe','label':'Universe','features':universe(ps_u)},
  {'id':'objectives','label':'Objectives','features':items(ps_o,start=r'^Universe$')},
  {'id':'constraints','label':'Constraints','features':items(ps_c,start=r'^Universe$')},
]
pw=L('strategy-builder__Production_Workflow')
k=next(k for k,l in enumerate(pw) if l.startswith('<H5> Production Workflow'))
pwimg=re.match(r'^\[IMG (\S+)\]$',pw[k-1]).group(1); pwf=[];cur=None
for l in pw[k+1:]:
    if len(l)<40 and not l.endswith('.'):
        if pwf and pwf[-1]['title']==l: cur=None; continue
        cur={'img':pwimg,'title':l,'body':[]};pwf.append(cur)
    elif cur: cur['body'].append(l)
for g in pwf: g['body']=join(g['body'])

def am_sub(f,desc_pat):
    ls=L(f); d=next(l for l in ls if re.match(desc_pat,l))
    v=next((re.match(r'^\[VIDEO (\S+)\]$',l).group(1) for l in ls if l.startswith('[VIDEO')),None)
    return ls,d,v
scr_titles=('Build Your Universe',)
amd=intro(am)
ce,ce_d,ce_v=am_sub('alpha-machine__Code_Editor',r'^Code Editor is')
uf,uf_d,_=am_sub('alpha-machine__Upload_Factors',r'^Upload Factors enables')
amm,amm_d,_=am_sub('alpha-machine__Alpha_Model',r'^Alpha Model transforms')
scr_desc=next(l for l in am if l.startswith('Create custom stock screens'))
scr_v=next(re.match(r'^\[VIDEO (\S+)\]$',l).group(1) for l in am if l.startswith('[VIDEO'))
different=items(am,start=r'^<H2> How MethodTech Is Different')

bb_desc=next(l for l in L('wealth-management__Basket_Builder__Static_Allocation') if l.startswith('The Basket Builder enables'))
bo=L('wealth-management__Basket_Builder__Optimized_Allocation')
def plain(ls,a,b):
    i=ls.index(a); j=ls.index(b,i+1) if b else len(ls); return join(ls[i+1:j])
bbstat=L('wealth-management__Basket_Builder__Static_Allocation')
ki=bbstat.index('<H2> Key Features')
static=[
 {'img':img('YIzFexsTMYTYbQvhL2f6mdT67NY'),'title':'Settings','body':join(bbstat[ki+2:bbstat.index('Fund Cards',ki)])},
 {'img':img('jLocChicHOSoPNRwQtcxGmK70ok'),'title':'Fund Cards','body':join(bbstat[bbstat.index('Fund Cards',ki)+1:])},
]
ko=bo.index('<H2> Key Features')
seg=bo[ko+2:bo.index('Constraints',bo.index('Run',ko))]
r=seg.index('Run')
optim=[
 {'img':img('G7BMAtDWgy3IKkqtwKnEms7bzhs'),'title':'Universe','body':join(seg[:seg.index('Set the boundaries with')])},
 {'img':img('INWUQ7PpRmAwe60k0ovwI7RNFdg'),'title':'Constraints & Objectives','body':join(seg[seg.index('Set the boundaries with'):r])},
 {'img':img('G7BMAtDWgy3IKkqtwKnEms7bzhs'),'title':'Compute & Run','body':join(seg[r:])},
]
aw_raw=open(D+'bb.txt',encoding='utf8').read().split('## AW WALK')[1].split('\n')
ai=aw_raw.index('Analytics Workspace'); aw_intro=join(aw_raw[ai+1:aw_raw.index('<H2> Key Features',ai)])
awl=aw_raw[aw_raw.index('<H2> Key Features',ai)+1:]
awl=awl[:next(k for k,l in enumerate(awl) if l.startswith('## AW'))]
aw_titles={'Overview':'G7BMAtDWgy3IKkqtwKnEms7bzhs','Holdings':'NvzJyPMH51hHn1JLT5eDOjRV2c4','Risk Decomposition':'oqaD4jzEq4kH0z0vEZjdl788','Factor Exposure':'Io9sAkcnukiKHbSojNH129yoHs','Slicing N Dicing':'takzPx8VQTJfgU1JjBNzU3YYAU','Underlying Holdings':'conypHx4i6sD1FpcIeFcRKctkGk'}
aw=[];cur=None
for l in awl:
    if l in aw_titles and (cur is None or cur['title']!=l) and not (l=='Factor Exposure' and cur and cur['title']=='Factor Exposure'):
        cur={'img':img(aw_titles[l]),'title':l,'body':[]};aw.append(cur)
    elif cur: cur['body'].append(l)
for g in aw: g['body']=join(g['body'])

nsf=L('wealth-management__Build_New_Screen_Factor')
P=[
 {'id':'risk-model','name':'Risk Model','headline':head(rm),'intro':intro(rm),'pages':[
   {'id':'overview','name':'Factor Diagnostics','desc':intro(rm)[0],'video':None,'variants':[{'id':'efficacies','label':'Efficacies','features':items(rm,start=r'^<H2> Efficacies',stop=r'^Metric$')}]}]},
 {'id':'alpha-machine','name':'Alpha Machine','headline':head(am),'intro':amd,'pages':[
   {'id':'screener-factor','name':'Screener/Factor','desc':scr_desc,'video':scr_v,'variants':[{'id':'main','label':'Key features','features':items(am,start=r'^<H2> Key Features')}],'different':different},
   {'id':'code-editor','name':'Code Editor','desc':ce_d,'video':ce_v,'variants':[{'id':'main','label':'Key features','features':items(ce,start=r'^<H2> Key Features',stop_titles=scr_titles)}]},
   {'id':'upload-factors','name':'Upload Factors','desc':uf_d,'video':None,'variants':[{'id':'main','label':'Key features','features':items(uf,start=r'^<H2> Key Features',stop_titles=scr_titles)}]},
   {'id':'alpha-model','name':'Alpha Model','desc':amm_d,'video':None,'variants':[{'id':'main','label':'Key features','features':items(amm,start=r'^<H2> Key Features',stop_titles=scr_titles)}]}]},
 {'id':'portfolio-construction','name':'Portfolio Construction','headline':head(pc),'intro':intro(pc),'pages':[
   {'id':'features','name':'Features','desc':intro(pc)[0],'video':None,'variants':[{'id':'main','label':'Features','features':items(pc,start=r'^Portfolio Settings$')}]},
   {'id':'portfolio-settings','name':'Portfolio Settings','desc':PS_DESC,'video':None,'variants':ps_variants}]},
 {'id':'strategy-builder','name':'Strategy Builder','headline':head(sb),'intro':intro(sb),'pages':[
   {'id':'features','name':'Features','desc':intro(sb)[0],'video':None,'variants':[{'id':'main','label':'Features','features':items(sb,start=r'^Production Workflow$')}]},
   {'id':'portfolio-settings','name':'Portfolio Settings','desc':PS_DESC,'video':None,'variants':ps_variants},
   {'id':'production-workflow','name':'Production Workflow','desc':next(l for l in pw if l.startswith('Once a strategy')),'video':None,'variants':[{'id':'main','label':'Production Workflow tab','features':pwf}]}]},
 {'id':'analytics','name':'Analytics','headline':head(an),'intro':intro(an),'pages':[
   {'id':'overview','name':'Analytics Workspace','desc':intro(an)[0],'video':None,'variants':[{'id':'main','label':'Key features','features':items(an,start=r'^<H2> Key Features')}]}]},
 {'id':'wealth-management','name':'Wealth Management','headline':head(wm),'intro':intro(wm),'pages':[
   {'id':'scheme-analytics','name':'Scheme Analytics','desc':next(l for l in wm if l.startswith('The Scheme Analytics workflow')),'video':vid('ksgj85xsAgQ8zwfuF0SSmo791KI'),'variants':[{'id':'main','label':'Key features','features':items(wm,start=r'^<H2> Key Features')}]},
   {'id':'basket-builder','name':'Basket Builder','desc':bb_desc,'video':vid('ksgj85xsAgQ8zwfuF0SSmo791KI'),'variants':[
      {'id':'static','label':'Static allocation','features':static},
      {'id':'optimized','label':'Optimized allocation','features':optim},
      {'id':'workspace','label':'Analytics Workspace','intro':aw_intro,'features':aw}]},
   {'id':'build-new-screen','name':'Build New Screen / Factor','desc':next(l for l in nsf if l.startswith('Create custom stock screens')),'video':vid('ksgj85xsAgQ8zwfuF0SSmo791KI'),'variants':[{'id':'main','label':'Key features','features':items(nsf,start=r'^<H2> Key Features')}],'different':items(nsf,start=r'^<H2> How MethodTech Is Different')}]},
]
json.dump(P,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for p in P:
    for g in p['pages']:
        print(p['name'],'/',g['name'],'| video' if g['video'] else '',[ (v['label'],len(v['features'])) for v in g['variants']], 'diff' if g.get('different') else '')
