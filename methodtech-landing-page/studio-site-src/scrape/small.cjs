const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const bad=[];p.on('pageerror',e=>bad.push('ERR '+e.message));p.on('response',r=>{if(r.status()>=400)bad.push(r.status()+' '+r.url())});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(4500);
let i=0;for(const f of [0.0,0.2,0.4]){await p.evaluate(f=>{const s=document.querySelector('#story');window.scrollTo(0,s.offsetTop+(s.offsetHeight-innerHeight)*f)},f);
await p.waitForTimeout(3000);await p.screenshot({path:`${process.argv[2]}/shots/sm-${i++}.png`});}
console.log('problems:',bad.length?bad:'none');await b.close()})();
