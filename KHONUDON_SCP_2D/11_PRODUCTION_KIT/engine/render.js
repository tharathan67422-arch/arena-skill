// node render.js <page.html> s work ช็อต:สัดส่วน ... | r เริ่ม จบ out.mp4   (หน้า reel ใช้วินาทีแทนชื่อช็อต)
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const [pg,m,...A]=process.argv.slice(2),reel=/reel/.test(path.basename(pg));let bad=0;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();
p.on('pageerror',e=>{bad=1;console.log('ERR',e.message,(e.stack||'').slice(0,300))});
await p.goto('file://'+path.resolve(pg));await p.evaluate(()=>Promise.all(['600 50px Kanit','400 50px Kanit','800 50px KanitX'].map(f=>document.fonts.load(f,'กa'))));
const G=f=>p.evaluate(([f,r])=>r?rgrab(f):grab(f),[f,reel]).then(s=>Buffer.from(s,'base64'));
if(m=='s'){for(const a of A.slice(1)){try{const f=reel?Math.round(+a*24):await p.evaluate(([n,k])=>{const s=TL.shots.find(s=>s.n==n);if(!s)throw Error('ไม่มีช็อต '+n);return Math.round((s.t+s.d*k)*24)},[a.split(':')[0],+a.split(':')[1]||.5]);fs.writeFileSync(`${A[0]}/${a.replace(':','_')}.jpg`,await G(f))}catch(e){bad=1;console.log('FAIL',a,e.message.split('\n')[0])}}}
else if(m=='t'){for(const n of A.slice(1))fs.writeFileSync(`${A[0]}/THUMB_${n}.jpg`,Buffer.from(await p.evaluate(n=>thumb(n),n),'base64'))}
else{const [x,z,o]=[+A[0],+A[1],A[2]];const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',o]);ff.stderr.on('data',d=>console.log(''+d));
for(let f=x;f<z;f++)if(!ff.stdin.write(await G(f)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();if(await new Promise(r=>ff.on('close',r)))bad=1;if(!bad)console.log('done')}
await b.close();process.exit(bad)})().catch(e=>{console.log('ERR',e.message);process.exit(1)});
