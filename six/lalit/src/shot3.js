const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await p.goto('file://'+process.cwd()+'/episode.html');await p.waitForTimeout(500);
await p.addStyleTag({content:'body{padding:0!important}.bar{display:none!important}.wrap{width:540px!important;border-radius:0!important}'});
for(const t of process.argv.slice(2)){await p.evaluate(t=>{document.getElementById('startBtn').hidden=true;window.render(t)},+t);await p.waitForTimeout(60);await p.locator('.wrap').screenshot({path:`f_${t}.png`})}
console.log(errs.slice(0,8).join('\n')||'no errors');await b.close()})();
