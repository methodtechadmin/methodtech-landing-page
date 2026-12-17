const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const bad=[];p.on('pageerror',e=>bad.push('ERR '+e.message));
p.on('response',r=>{if(r.status()>=400&&r.url().includes('localhost'))bad.push(r.status()+' '+r.url())});
await p.goto('http://localhost:8811/product.html?p=risk-model');await p.waitForTimeout(2500);
console.log('label:',await p.evaluate(()=>document.querySelector('#video .vlabel').textContent.trim()),'| disabled:',await p.evaluate(()=>document.querySelector('#video .play').disabled));
await p.evaluate(()=>document.querySelector('#video').scrollIntoView({block:'center'}));await p.waitForTimeout(800);
await p.screenshot({path:process.argv[2]+'/shots/yt-1.png'});
await p.click('#video .play');await p.waitForTimeout(6000);
console.log('iframe:',await p.evaluate(()=>{const f=document.querySelector('#video iframe');return f?f.src:null}),'| playing:',await p.evaluate(()=>document.querySelector('#video').classList.contains('playing')));
await p.screenshot({path:process.argv[2]+'/shots/yt-2.png'});
for(const id of ['alpha-machine','wealth-management','analytics']){await p.goto('http://localhost:8811/product.html?p='+id);await p.waitForTimeout(1500);
 console.log(id,await p.evaluate(()=>[!!document.querySelector('#video video'),document.querySelector('#video .vlabel').textContent.trim()]));}
console.log('problems:',bad.length?bad:'none');await b.close()})();
