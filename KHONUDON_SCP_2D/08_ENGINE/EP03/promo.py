import base64,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F='../vid/fonts/fontsource-kanit-5.3.1/package/files/kanit-%s-800-normal.woff2';f=''
for l in('thai','latin'):f+="@font-face{font-family:KanitX;font-weight:800;src:url(data:font/woff2;base64,%s);%s}"%(base64.b64encode(open(F%l,'rb').read()).decode(),'unicode-range:U+0E00-0E7F,U+200C-200D,U+25CC;' if l=='thai' else '')
s=open('../ep2/page.html').read().replace('</style>',f+'</style>',1);i=s.rindex('</script>');open('promo.html','w').write(s[:i]+open('p3.js').read()+'(()=>{'+open('promo.js').read()+';window.promo=promo})();'+'</script>')
open('promo_r.js','w').write("""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/promo.html');await p.evaluate(()=>Promise.all([document.fonts.load('800 50px KanitX','กa'),document.fonts.load('600 50px Kanit','กa')]));for(const n of 'VHS')fs.writeFileSync('work/promo_'+n+'.jpg',Buffer.from(await p.evaluate(n=>promo(n),n),'base64'));await b.close()})()""")
subprocess.run(['node','promo_r.js'],check=True)
