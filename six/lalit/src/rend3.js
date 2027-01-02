const {chromium}=require('playwright');const fs=require('fs');
const [a,b,fps]=[+process.argv[2],+process.argv[3],30];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:720,height:1280}});
await p.goto('file://'+process.cwd()+'/episode.html');await p.waitForTimeout(400);
await p.addStyleTag({content:'body{padding:0!important}.bar{display:none!important}.wrap{width:720px!important;border-radius:0!important;box-shadow:none!important}'});
await p.evaluate(()=>document.getElementById('startBtn').hidden=true);const w=p.locator('.wrap');
const t0=Date.now();
for(let f=a;f<b;f++){await p.evaluate(t=>window.render(t),f/fps);await w.screenshot({path:`fr/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92})}
console.log('done',a,b,(Date.now()-t0)/1000);await br.close()})();
