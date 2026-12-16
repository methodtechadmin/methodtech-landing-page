const {chromium}=require('/auto/scratch/asaoji/home/delphos/Packages/node/lib/node_modules/@playwright/cli/node_modules/playwright-core');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const bad=[];p.on('pageerror',e=>bad.push('ERR '+e.message));p.on('response',r=>{if(r.status()>=400)bad.push(r.status()+' '+r.url())});
await p.goto('http://localhost:8811/index.html');await p.waitForTimeout(5000);
await p.evaluate(()=>document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager'));
await p.evaluate(()=>document.querySelector('#team').scrollIntoView());await p.waitForTimeout(4000);
await p.screenshot({path:process.argv[2]+'/shots/team.png'});
console.log('broken imgs:',await p.evaluate(()=>[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src)));
for(const id of ['risk-model','alpha-machine','portfolio-construction','strategy-builder','analytics','wealth-management']){
  await p.goto('http://localhost:8811/product.html?p='+id);await p.waitForTimeout(2500);
  const h=await p.evaluate(()=>[document.querySelector('h1')?.innerText, document.querySelectorAll('img').length]);
  console.log(id,JSON.stringify(h));
  if(id==='strategy-builder') await p.screenshot({path:process.argv[2]+'/shots/prod.png'});
}
console.log('problems:',bad.length?bad:'none');await b.close()})();
