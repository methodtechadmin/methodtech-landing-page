const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
const fs=require('fs');
const OUT=process.argv[2];
const pages={
 'risk-model':[],
 'alpha-machine':['Screener/Factor','Code Editor','Upload Factors','Alpha Model'],
 'portfolio-construction':['Features','Portfolio Settings'],
 'strategy-builder':['Features','Portfolio Settings','Production Workflow'],
 'analytics':[],
 'wealth-management':['Scheme Analytics','Basket Builder','Build New Screen/Factor'],
};
const walk=`(()=>{
 const start=[...document.querySelectorAll('h2')].find(h=>/How MethodTech Fits/i.test(h.innerText));
 const out=[]; let on=false;
 const vis=e=>{const r=e.getBoundingClientRect(); const s=getComputedStyle(e); return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.opacity!=='0'&&s.display!=='none';};
 const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT);
 let n; while(n=tw.nextNode()){
   if(n.nodeType===1){ if(n===start) on=true;
     if(!on) continue;
     if(['SCRIPT','STYLE','svg'].includes(n.tagName)) continue;
     if(n.tagName==='IMG'&&vis(n)) out.push('[IMG '+n.currentSrc.split('?')[0]+']');
     if(n.tagName==='VIDEO'&&vis(n)) out.push('[VIDEO '+(n.currentSrc||n.src)+']');
     if(/^H[1-6]$/.test(n.tagName)&&vis(n)) out.push('<'+n.tagName+'> '+n.innerText.replace(/\\s+/g,' '));
     if(n.tagName==='FOOTER') break;
   } else if(on){ const p=n.parentElement; if(!p||!vis(p)||p.closest('h1,h2,h3,h4,h5,h6')) continue; const t=n.textContent.replace(/\\s+/g,' ').trim(); if(t) out.push(t); }
 }
 const o=[]; for(const l of out) if(o[o.length-1]!==l) o.push(l);
 const i=o.findIndex(l=>/^<H2> Book/.test(l)); return (i>0?o.slice(0,i):o).join('\\n');
})()`;
(async()=>{
 const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1440,height:900}});
 for(const [slug,tabs] of Object.entries(pages)){
   await pg.goto('https://www.methodtech.in/products-'+slug,{waitUntil:'networkidle',timeout:60000});
   for(let y=0;y<20000;y+=600){await pg.mouse.wheel(0,600);await pg.waitForTimeout(80);}
   await pg.waitForTimeout(800);
   fs.writeFileSync(`${OUT}/${slug}__default.txt`,await pg.evaluate(walk));
   for(const t of tabs){
     const loc=pg.getByText(t,{exact:true});
     const c=await loc.count(); let clicked=false;
     for(let i=0;i<c;i++){const el=loc.nth(i); if(await el.isVisible()){ try{await el.click({timeout:3000});clicked=true;break;}catch(e){} }}
     await pg.waitForTimeout(1500);
     for(let y=0;y<20000;y+=800){await pg.mouse.wheel(0,800);await pg.waitForTimeout(40);}
     await pg.waitForTimeout(600);
     fs.writeFileSync(`${OUT}/${slug}__${t.replace(/\W+/g,'_')}.txt`,(clicked?'':'[NOT CLICKED]\n')+await pg.evaluate(walk));
     // nested toggles
     for(const sub of ['Static Allocation','Optimized Allocation','Universe','Objective','Objectives','Constraint','Constraints']){
       const l2=pg.getByText(sub,{exact:true}); const n2=await l2.count();
       for(let i=0;i<n2;i++){const el=l2.nth(i); if(await el.isVisible()){ try{await el.click({timeout:2000}); await pg.waitForTimeout(1200);
         fs.writeFileSync(`${OUT}/${slug}__${t.replace(/\W+/g,'_')}__${sub.replace(/\W+/g,'_')}.txt`,await pg.evaluate(walk)); }catch(e){} break;}}
     }
   }
   console.log('done',slug);
 }
 await b.close();
})();
