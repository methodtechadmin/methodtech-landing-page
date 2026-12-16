const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();
for(const w of [1280,1440,1920]){const p=await b.newPage({viewport:{width:w,height:900}});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(3500);
await p.evaluate(()=>document.querySelector('.founder').scrollIntoView({block:'center'}));await p.waitForTimeout(2500);
const r=await p.evaluate(()=>[...document.querySelectorAll('.founder li')].map(li=>{const rg=document.createRange();rg.selectNodeContents(li);return [li.textContent.slice(0,30),rg.getClientRects().length>1?'multi':'', Math.round(li.getBoundingClientRect().height), Math.round(li.getBoundingClientRect().width), Math.round(li.scrollWidth)]}));
console.log(w,JSON.stringify(r));
if(w===1440){const e=await p.evaluate(()=>{const r=document.querySelector('.founder').getBoundingClientRect();return [r.top,r.height]});await p.screenshot({path:process.argv[2]+'/shots/bio.png',clip:{x:0,y:Math.max(0,e[0]-10),width:1440,height:Math.min(e[1]+20,890-Math.max(0,e[0]-10))}});}
await p.close();}
await b.close()})();
