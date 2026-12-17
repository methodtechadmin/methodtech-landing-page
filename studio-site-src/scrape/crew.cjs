const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(4000);
await p.evaluate(()=>document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager'));
await p.evaluate(()=>document.querySelector('.crew').scrollIntoView({block:'center'}));await p.waitForTimeout(4000);
const r=await p.evaluate(()=>{const e=document.querySelector('.crew').getBoundingClientRect();return {y:e.top,h:e.height}});
await p.screenshot({path:process.argv[2]+'/shots/crew.png',clip:{x:0,y:Math.max(0,r.y-20),width:1440,height:Math.min(900-Math.max(0,r.y-20),r.h+40)}});await b.close()})();
