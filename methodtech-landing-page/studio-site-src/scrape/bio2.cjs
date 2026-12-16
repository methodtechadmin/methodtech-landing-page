const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();
for(const w of [1280,1366,1440,1600,1920]){const p=await b.newPage({viewport:{width:w,height:900}});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(2500);
console.log(w,JSON.stringify(await p.evaluate(()=>{const ul=document.querySelector('.founder ul'),body=document.querySelector('.founder .f-body');
 const li=[...ul.children].map(l=>{l.style.whiteSpace='nowrap';const s=l.scrollWidth;l.style.whiteSpace='';return s});
 return {body:Math.round(body.getBoundingClientRect().width), ul:Math.round(ul.getBoundingClientRect().width), need:li}})));await p.close();}
await b.close()})();
