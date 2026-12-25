import base64,re
F='../vid/fonts/fontsource-kanit-5.3.1/package/files/kanit-%s-800-normal.woff2';f=''
for l in('thai','latin'):f+="@font-face{font-family:KanitX;font-weight:800;src:url(data:font/woff2;base64,%s);%s}"%(base64.b64encode(open(F%l,'rb').read()).decode(),'unicode-range:U+0E00-0E7F,U+200C-200D,U+25CC;' if l=='thai' else '')
s=open('page.html').read().replace('</style>',f+'</style>',1)
SUP="""const KK=1.5,_F=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'filter'),_G=Object.getOwnPropertyDescriptor(OffscreenCanvasRenderingContext2D.prototype,'filter');
function sup(c){const k=c.canvas;k.width=W*KK;k.height=H*KK;k.__k=KK;const st=c.setTransform.bind(c),di=c.drawImage.bind(c),A=c instanceof CanvasRenderingContext2D?_F:_G;c.setTransform=(a,b,e,d,x,y)=>st(a*KK,b*KK,e*KK,d*KK,x*KK,y*KK);c.drawImage=(i,...a)=>a.length==2&&i.__k?di(i,a[0],a[1],i.width/i.__k,i.height/i.__k):di(i,...a);Object.defineProperty(c,'filter',{get(){return A.get.call(c)},set(v){A.set.call(c,v.replace(/([\\d.eE-]+)px/g,(m,n)=>n*KK+'px'))}});c.setTransform(1,0,0,1,0,0);return c}
"""
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("const INK='#0d1016';",SUP+"const INK='#0d1016';");r("LA=mk(),LB=mk()","LA=sup(mk()),LB=sup(mk())");r("RW=1440,RH=810","RW=1920,RH=1080")
s=s.replace("subs(CX,T);return s.n","return s.n")
m=re.search(r"CX=CV\.getContext\([^)]*\)",s);print(m and m.group(0),[l[:200] for l in s.splitlines() if 'mk()' in l and 'LA=' not in l][:5])
s=s.replace(m.group(0),"CX=sup(CV.getContext('2d'))",1)
s=s.replace('lamp:120*(1-ss(1.6,2.4,t))+20','lamp:34*(1-ss(1.6,2.4,t))+14')
i=s.rindex('</script>');open('page_r.html','w').write(s[:i]+'const RL='+open('reel.json').read()+';'+open('reel.js').read()+'</script>')
j=open('rf.js').read().replace('page.html','page_r.html').replace("document.fonts.load('400 50px Kanit','กa')","document.fonts.load('400 50px Kanit','กa'),document.fonts.load('800 50px KanitX','กa')").replace('grab(f)','rgrab(f)')
j=j.replace("const [n,k]=a.split(':');","const n='r',k=a;").replace("const s=TL.shots.find(s=>s.n==n);return Math.round((s.t+s.d*k)*24)","return Math.round(k*24)");open('rfr.js','w').write(j)
