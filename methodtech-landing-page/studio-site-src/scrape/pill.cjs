const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const bad=[];p.on('pageerror',e=>bad.push('ERR '+e.message));p.on('console',m=>{if((m.type()==='warning'||m.type()==='error')&&!/GPU stall/.test(m.text()))bad.push(m.text().slice(0,150))});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(4500);
let i=0;for(const f of [0.58,0.85]){await p.evaluate(f=>{const s=document.querySelector('#story');window.scrollTo(0,s.offsetTop+(s.offsetHeight-innerHeight)*f)},f);
await p.waitForTimeout(3000);await p.screenshot({path:`${process.argv[2]}/shots/pl-${i++}.png`});}
await p.click('.play-pill',{force:true});await p.waitForTimeout(800);
console.log('lightbox',await p.evaluate(()=>document.querySelector('.reel-box').className));
console.log('problems:',bad.length?bad:'none');await b.close()})();
