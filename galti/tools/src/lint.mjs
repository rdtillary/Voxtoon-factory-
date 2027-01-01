import fs from 'fs';for(const n of['trap','piq','ppdt','waiting','lecturette']){const src=fs.readFileSync(`shows/${n}.js`,'utf8'),v=JSON.parse(fs.readFileSync(`shows/${n}.vo.json`)).lines;
const chk=(l,o,c)=>{const m=/^w(\d+)/.exec(o||'');if(!v[l-1])console.log(n,'no line',l,c);else if(m&&+m[1]>=v[l-1].w.length)console.log(n,'line',l,o,'only',v[l-1].w.length,v[l-1].w.map(x=>x[0]).join(' '))};
for(const m of src.matchAll(/l:(\d+),o:'(w\d+[^']*)'/g))chk(+m[1],m[2],'shot');for(const m of src.matchAll(/\[(\d+),'(w\d+[^']*)'/g))chk(+m[1],m[2],'mark');
for(const m of src.matchAll(/'([mf]_[a-z_0-9]+)'/g))if(!fs.existsSync(`a/anim/${m[1]}.fbx`)&&!fs.existsSync(`a/anim/${m[1]}.max.fbx`))console.log(n,'clip missing',m[1])}
