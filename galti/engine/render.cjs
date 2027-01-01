// node render.cjs DIR NAME a b : frames a..b-1 as JPG in DIR/f, from the engine served on port 8099
const {chromium}=require('playwright');const fs=require('fs');const http=require('http');const path=require('path');const[,,dir,name,a,b]=process.argv;
const T={'.js':'text/javascript','.html':'text/html','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
http.createServer((q,r)=>{const f=path.join(dir,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(8099);
(async()=>{const br=await chromium.launch({args:(process.env.CHROME_ARGS||'').split(' ').filter(Boolean)});const p=await br.newPage();p.on('pageerror',e=>{console.log('E',e.message);process.exit(1)});p.on('console',m=>{if(/^(NO|BAD|MARKS)/.test(m.text()))console.log(m.text())});
await p.goto(`http://127.0.0.1:8099/kit.html?show=${name}&w=1080`);await p.waitForFunction('window.READY',null,{timeout:240000});fs.mkdirSync(dir+'/f',{recursive:true});const t0=Date.now();
for(let i=+a;i<+b;i++){const d=await p.evaluate(t=>fr(t,.94),i/30);fs.writeFileSync(`${dir}/f/${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));if(i%100==0)console.log(i,((Date.now()-t0)/(i-a+1)|0)+' ms/frame')}
await br.close();process.exit(0)})()
