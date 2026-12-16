const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
const fs=require('fs');
const walk=fs.readFileSync(__dirname+'/scrape.cjs','utf8').match(/const walk=`([\s\S]*?)`;/)[1].replace(/\\\\/g,'\\');
const imgs=`[...document.images].filter(i=>{const r=i.getBoundingClientRect();const s=getComputedStyle(i);return r.width>200&&s.visibility!=='hidden'&&s.opacity!=='0'&&i.offsetParent}).map(i=>i.currentSrc.split('?')[0]).join('\\n')`;
const vis=async(pg,t)=>{const l=pg.getByText(t,{exact:true});const n=await l.count();for(let i=0;i<n;i++){if(await l.nth(i).isVisible()){await l.nth(i).click({timeout:3000});await pg.waitForTimeout(1200);return true}}return false};
(async()=>{
 const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1440,height:900}});
 await pg.goto('https://www.methodtech.in/products-wealth-management',{waitUntil:'networkidle',timeout:60000});
 for(let y=0;y<15000;y+=600){await pg.mouse.wheel(0,600);await pg.waitForTimeout(60);}
 let o='';
 await vis(pg,'Basket Builder'); await vis(pg,'Static Allocation');
 for(const t of ['Settings','Fund Cards','Total Weight']){ const ok=await vis(pg,t); o+=`## STATIC ${t} clicked=${ok}\n`+await pg.evaluate(imgs)+'\n'; }
 await vis(pg,'Analytics Workspace'); o+='## AW WALK\n'+await pg.evaluate(walk)+'\n';
 for(const t of ['Performance Summary','Portfolio Holdings','Risk','Factor Exposure','Slicing N Dicing','Underlying Holdings']){ const ok=await vis(pg,t); o+=`## AW ${t} clicked=${ok}\n`+await pg.evaluate(imgs)+'\n'; }
 fs.writeFileSync(__dirname+'/bb.txt',o); await b.close();
})();
