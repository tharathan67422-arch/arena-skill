#!/usr/bin/env python3
"""ตัวสั่งงานสตูดิโอ KHONUDON  ใช้: python3 kit.py <คำสั่ง> [ค่า]
 setup            ติดตั้งไลบรารี (เพิ่ม asr = โหลดตัวถอดเสียงไทย)
 docs             สร้างบทเต็มและกล่องก๊อปวางเสียง จาก episode/script.py
 guide            สร้างเสียงไกด์ชั่วคราว ใช้ตรวจภาพก่อนมีเสียงจริง
 cut              ตัดเสียงจริง real/1.wav ... เป็นรายประโยค
 build            คำนวณเวลา + ประกอบหน้าเว็บ
 sheet A1:.5 ...  ภาพนิ่งรวมแผ่น out/sheet.jpg (ไม่ใส่ช็อต = ทุกช็อต)
 mix              ผสมเสียง + ซับ
 render [เลขท่อน] เรนเดอร์คลิปเต็ม
 final            รวมภาพกับเสียง 1080p และ 720p
 reel             คลิปสั้นแนวตั้งทั้งขั้นตอน (reelsheet = ดูภาพนิ่งก่อน)
 thumb            ปก
 check            ตรวจไฟล์ที่ได้"""
import sys,os,json,glob,re,subprocess as sp,shutil
from concurrent.futures import ThreadPoolExecutor
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R)
PY=R+'/venv/bin/python'
if len(sys.argv)<2:sys.exit(__doc__)
C,A=sys.argv[1],sys.argv[2:]
for d in('real','v','work','out'):os.makedirs(d,exist_ok=True)
if C=='setup':
    if not os.path.exists(PY):sp.run([sys.executable,'-m','venv','venv'],check=True)
    sp.run([PY,'-m','pip','-q','install','numpy','scipy','soundfile','pillow','sherpa-onnx'],check=True)
    if 'asr' in A and not glob.glob('asr/tokens.txt'):
        os.makedirs('asr',exist_ok=True);u='https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-thai-2024-06-20.tar.bz2'
        sp.run(f"curl -fsSL '{u}' | tar xj -C asr --strip-components=1",shell=True,check=True)
    for t in('ffmpeg','node'):print(t,'OK' if shutil.which(t) else 'ไม่มี ต้องติดตั้งก่อน')
    print('playwright','OK' if sp.run(['node','-e',"require('playwright')"],capture_output=True).returncode==0 else 'ไม่มี: npm i playwright && npx playwright install chromium');sys.exit()
if sys.prefix==sys.base_prefix and os.path.exists(PY):os.execv(PY,[PY,R+'/kit.py']+sys.argv[1:])
sys.path[:0]=[R+'/episode',R];sys.dont_write_bytecode=True
import script as E
S=E.S;FPS=24
assert len({s[0] for s in S})==len(S),'ชื่อช็อตซ้ำ'
est=lambda x:len(x)*.068+.4
for s_ in S:
    for _,x_ in s_[3]:assert not re.search('[ๆ0-9]',x_),('บทพูดห้ามมีไม้ยมกหรือตัวเลข ให้เขียนเป็นคำอ่าน',x_)
LINES=lambda:[(f'{s[0]}_{i}',v,x) for s in S for i,(v,x) in enumerate(s[3])]
def sets():
    o=[]
    for name,v,g,st in E.SETS:o.append((name,st,[(f'{s[0]}_{i}',x) for s in S for i,(a,x) in enumerate(s[3]) if a==v and s[0] not in getattr(E,'REUSE',{}) and (g=='*' or s[0][0] in g)]))
    k=[x[0] for q in o for x in q[2]];RU=getattr(E,'REUSE',{});want={x[0] for x in LINES() if x[0].split('_')[0] not in RU};assert len(k)==len(set(k)) and set(k)==want,('ประโยคตกหล่นหรือซ้ำในชุด',want^set(k));return o
def par(jobs,n=4):
    with ThreadPoolExecutor(n) as p:r=list(p.map(lambda c:sp.run(c,capture_output=True,text=True),jobs))
    for c,x in zip(jobs,r):
        if x.returncode:print('ล้มเหลว',c[-3:],x.stdout[-400:],x.stderr[-400:])
    if any(x.returncode for x in r):sys.exit('RENDER_FAILED')
def page(name,extra=''):
    b=open('engine/base.html').read().replace('/*TL*/','const TL='+open('work/tl.json').read()+';\n',1)
    ep='\n'.join(open(f).read() for f in sorted(glob.glob('episode/shots/*.js')))
    return b+'\nconst OLD={...SH};for(const k in SH)delete SH[k];Object.assign(SPK,'+json.dumps(E.COLORS)+');const EPI='+json.dumps(E.EPI,ensure_ascii=False)+';\n{\n'+ep+'\n}\nconst MISS=TL.shots.filter(s=>!SH[s.n]).map(s=>s.n);if(MISS.length)throw Error("ยังไม่มีภาพช็อต: "+MISS);\n'+extra+'</script>'
def wav(p):
    import soundfile as sf
    return sf.read(p)
if C=='docs':
    t=0;o=[];n=0
    for s in S:
        i,m,v,L=s[:4]
        if i in E.SC:n+=1;o.append(f'\n## SC{n:02d} {E.SC[i]}\n\n| ช็อต | เวลา | ยาว | ภาพ | เสียงพูด | เสียงประกอบ |\n|---|---|---|---|---|---|')
        d=max(m,sum(est(x)+.5 for _,x in L));o.append(f"| {i} | {int(t)//60:02d}:{int(t)%60:02d} | {d:.1f} | {v} | {'<br>'.join(E.WHO[a]+': '+x for a,x in L) or 'ไม่มี'} | {s[4] if len(s)>4 else ''} |");t+=d
    open('out/SCRIPT.md','w').write(f"# {E.EPI['no']} {E.EPI['title']}\n\nราว {int(t)//60}:{int(t)%60:02d} นาที · {len(S)} ช็อต\n"+'\n'.join(o)+'\n')
    open('out/VOICE_COPY.md','w').write('\n'.join(f'## ชุด {k}: {a}\n\n**Style**\n```\n{st}\n```\n**ข้อความ**\n```\n'+'\n\n'.join(x for _,x in L)+'\n```\n' for k,(a,st,L) in enumerate(sets(),1)));print('out/SCRIPT.md out/VOICE_COPY.md',f'{int(t)//60}:{int(t)%60:02d}')
elif C=='guide':
    import numpy as np,soundfile as sf
    for k,v,x in LINES():
        if k.split('_')[0] in getattr(E,'REUSE',{}) and os.path.exists(f'v/{k}.wav'):continue
        d=est(x);t=np.arange(int(d*48000))/48000;sf.write(f'v/{k}.wav',.06*np.sin(2*np.pi*170*t)*(np.sin(2*np.pi*3.2*t)>-.3)*np.minimum(1,np.minimum(t,d-t)*20),48000)
    print('เสียงไกด์',len(LINES()),'ประโยค (ชั่วคราว ห้ามใช้ลงจริง)')
elif C=='cut':
    import numpy as np,soundfile as sf,difflib
    SR=48000;asr=None
    if glob.glob('asr/tokens.txt'):
        import sherpa_onnx as so
        from scipy.signal import resample_poly
        g=lambda p:glob.glob(p)[0];rec=so.OfflineRecognizer.from_transducer(encoder=g('asr/encoder*int8.onnx'),decoder='asr/decoder-epoch-12-avg-5.onnx',joiner=g('asr/joiner*int8.onnx'),tokens='asr/tokens.txt',num_threads=1)
        def asr(y):z=resample_poly(y,1,3);s=rec.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000),z,np.zeros(4000)]).astype('float32'));rec.decode_stream(s);return s.result.text
    c=lambda s:re.sub(r'[ .]','',s).replace('ำ','ํา');low=0
    for i,(name,_,L) in enumerate(sets(),1):
        if A and str(i) not in A:continue
        if not os.path.exists(f'real/{i}.wav'):print('ยังไม่มี',i,name);continue
        sp.run(['ffmpeg','-y','-loglevel','error','-i',f'real/{i}.wav','-ac','1','-ar',str(SR),'work/x.wav'],check=True);y=sf.read('work/x.wav')[0]
        h=480;e=np.sqrt(np.array([(y[j:j+h]**2).mean() for j in range(0,len(y)-h,h)]));th=max(.004,np.percentile(e,95)*.035);G=[]
        for q in np.where(e>th)[0]:
            if G and (q-G[-1][1])*.01<.3:G[-1][1]=q
            else:G.append([q,q])
        G=[(max(0,a*.01-.06),b*.01+.12) for a,b in G if b-a>8];n,m=len(G),len(L)
        if n<m:print(f'ชุด {i}: ได้ {n} ช่วงเสียง แต่บทมี {m} ประโยค ขอเสียงใหม่');low+=1;continue
        T=[asr(y[int(a*SR):int(b*SR)]) if asr else '' for a,b in G]
        tot=sum(b-a for a,b in G)/sum(est(x) for _,x in L)
        def cost(a,k,x):
            if asr:return difflib.SequenceMatcher(None,c(''.join(T[a:a+k])),c(x),autojunk=False).ratio()*len(x)**.5
            d=sum(q-p for p,q in G[a:a+k]);gin=max([G[j+1][0]-G[j][1] for j in range(a,a+k-1)] or [0]);return -abs(np.log(d/(est(x)*tot)))-max(0,gin-1.1)*3
        B={(0,0):(0,0)}
        for b in range(m):
            for a in range(n):
                if (a,b) in B:
                    for k in range(1,min(8,n-a+1)):
                        v=B[a,b][0]+cost(a,k,L[b][1])
                        if (a+k,b+1) not in B or v>B[a+k,b+1][0]:B[a+k,b+1]=(v,a)
        a=n;Q=[]
        for b in range(m,0,-1):p=B[a,b][1];Q.append((p,a));a=p
        for (k,x),(p,q) in zip(L,Q[::-1]):
            o=[]
            for j,(s,z) in enumerate(G[p:q]):
                w=y[int(s*SR):int(z*SR)].copy();f=576;w[:f]*=np.linspace(0,1,f);w[-3*f:]*=np.linspace(1,0,3*f)
                if j:o.append(np.zeros(int(SR*(min(.3,s-G[p+j-1][1]) if '...' in x else .06))))
                o.append(w)
            sf.write(f'v/{k}.wav',np.concatenate(o),SR)
            if asr:
                r=difflib.SequenceMatcher(None,c(''.join(T[p:q])),c(x),autojunk=False).ratio()
                if r<.72:low+=1;print('ฟังซ้ำ',i,k,round(r,2),x,'| ได้ยิน',' '.join(T[p:q]))
        print('ชุด',i,name,m,'ประโยค')
    print('จุดที่ต้องดู',low,'' if asr else '(ไม่มีตัวถอดเสียง จับคู่จากความยาวเท่านั้น: รัน setup asr เพื่อให้แม่นขึ้น)')
elif C=='build':
    import numpy as np
    t=0;o=[];env={}
    for s in S:
        n,D,_,L=s[:4];q=t+getattr(E,'DELAY',{}).get(n,.35);a=[]
        for i,(v,x) in enumerate(L):
            k=f'{n}_{i}';y,sr=wav(f'v/{k}.wav');assert sr==48000;d=len(y)/sr;e=[float(np.sqrt((y[j:j+4000]**2).mean())) for j in range(0,len(y),4000)];env[k]=[round(z/max(max(e),1e-6),2) for z in e]
            a.append(dict(k=k,t=round(q,3),d=round(d,3),x=x,v=v));q+=d+.25
        D=round(max(D,q-t+.05 if a else 0)*FPS)/FPS;o.append(dict(n=n,t=round(t,4),d=round(D,4),a=a));t+=D
    json.dump(dict(total=t,shots=o,env=env),open('work/tl.json','w'),ensure_ascii=False)
    open('work/page.html','w').write(page('page'));print(f'{int(t)//60}:{t%60:05.2f}',len(o),'ช็อต เฉลี่ย',round(t/len(o),2),'วิ')
elif C in('sheet','reelsheet'):
    from PIL import Image,ImageDraw
    if C=='reelsheet':
        sp.run([PY if os.path.exists(PY) else sys.executable,'kit.py','_reelpage'],check=True);T=json.load(open('work/reel.json'))['total'];W=A or [f'{(i+.5)*T/14:.2f}' for i in range(14)];pg='work/reel.html';w,h,n=270,480,7
    else:W=[a if ':' in a else a+':.5' for a in A] or [s[0]+':.5' for s in S];pg='work/page.html';w,h,n=480,270,4
    par([['node','engine/render.js',pg,'s','work']+W[i::4] for i in range(4) if W[i::4]])
    I=Image.new('RGB',(w*n,h*-(-len(W)//n)))
    for i,a in enumerate(W):
        m=Image.open(f"work/{a.replace(':','_')}.jpg").resize((w,h));ImageDraw.Draw(m).text((6,4),a,fill='yellow');I.paste(m,(i%n*w,i//n*h))
    I.save('out/sheet.jpg',quality=85);print('out/sheet.jpg',len(W))
elif C in('render','_reelrender'):
    reel=C!='render';TL=json.load(open('work/reel.json' if reel else 'work/tl.json'));N=round(TL['total']*FPS);K=max(4,min(32,N//150));pre='r' if reel else 'f'
    if not reel and not A:shutil.copy('work/page.html','work/page_frozen.html')
    elif not reel:shutil.copy('work/page.html','work/page_frozen.html')  # แก้บางท่อน: build ก่อนแล้วสั่ง render <เลขท่อน>
    pg='work/reel.html' if reel else 'work/page_frozen.html';W=[int(a) for a in A] or range(K)
    par([['node','engine/render.js',pg,'r',str(i*N//K),str((i+1)*N//K),f'work/{pre}_{i:02d}.mp4'] for i in W]);open(f'work/{pre}.txt','w').write(''.join(f"file '{pre}_{i:02d}.mp4'\n" for i in range(K)));print('RENDER_OK',N,'เฟรม',K,'ท่อน')
elif C in('mix','_reelmix'):
    reel=C!='mix';TLX=json.load(open('work/tl.json'));LIBX=next((p for p in [R+'/sfx']+glob.glob(os.path.expanduser('~/.claude/plugins/**/legendblock-sound-library/sfx'),recursive=True) if glob.glob(p+'/*.mp3')),None);assert LIBX,'ไม่พบคลังเสียง sfx'
    G=dict(TLX=TLX,LIBX=LIBX);exec(open('engine/mixlib.py').read(),G);RL=json.load(open('work/reel.json')) if reel else None
    if reel:
        import soundfile as sf,numpy as np
        B=sf.read('work/stem_fx.wav')[0];NN=int(RL['total']*48000)
        for b in('fx','mu','vo'):G[b]=np.zeros((NN,2))
        G['N']=NN
        for q in RL['seg']:a=int(q['src']*48000);G['put'](G['fx'],B[a:a+int((q['d']+.06)*48000)],q['t'],.9,.012,.07)
        G['TL']=dict(shots=RL['seg']);G['RL']=RL;exec(open('episode/reel_cues.py').read(),G)
    else:exec(open('episode/cues.py').read(),G)
    G['VOX']=getattr(E,'VOX',{});G['MAIN']=E.MAIN;G['RL_']=RL
    exec('''
for s in TL['shots']:
    for a in s['a']:
        y=sf.read(f"v/{a['k']}.wav")[0];y=y/max(1e-6,np.sqrt((y**2)[abs(y)>.01].mean()))*.12;f=VOX.get(a['v'])
        if f=='radio':y=filt(np.tanh(filt(y,420,2900)*9)*(.30 if f=='radio' and a['v']!=MAIN else .11),380,3200)
        if f=='far':y=filt(y,200,2400)
        if f=='whisper':
            y=filt(y,140,None);sd=1 if sum(map(ord,a['k']))%2 else -1;put(vo,y,a['t'],1.0,pan=.45*sd);put(vo,filt(y,900,None),a['t']+.055,.35,pan=-.8*sd)
        else:put(vo,y,a['t'],1.0 if a['v']==MAIN else 1.08)
        if f=='echo':
            for dl,q in((.09,.10),(.19,.07)):put(vo,filt(y,120,1800),a['t']+dl,q,pan=.4*(1 if dl<.1 else -1))
'''+open('engine/mixend.py').read()+'''
o='work/reel' if RL_ else 'work/mix'
if not RL_:sf.write('work/stem_fx.wav',fx,SR,subtype='FLOAT')
m_=vo+b;k=int(min(1.5,.1*N/SR)*SR);m_[-k:]*=np.linspace(1,0,k)[:,None];sf.write(o+'_raw.wav',m_*.5,SR,subtype='FLOAT')
subprocess.run(f"ffmpeg -y -loglevel error -i {o}_raw.wav -af 'aresample=192000,volume=9dB,alimiter=limit=0.75:attack=3:release=120:level=0,aresample=48000' -c:a pcm_s16le {o}.wav",shell=True,check=True)
''',G)
    if not reel:
        f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000);L=[a for s in TLX['shots'] for a in s['a']];open('out/subtitles_th.srt','w').write('\n'.join(f"{i}\n{f(a['t'])} --> {f(a['t']+a['d']+.25)}\n{a['x']}\n" for i,a in enumerate(L,1)))
    print('เสียง OK')
elif C=='final':
    n=E.EPI['no'].replace('.','')
    sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','work/f.txt','-i','work/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','24','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'out/{n}_FULL_1080p.mp4'],check=True)
    sp.run(['ffmpeg','-y','-loglevel','error','-i',f'out/{n}_FULL_1080p.mp4','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','24','-c:a','copy','-movflags','+faststart',f'out/{n}_FULL_720p.mp4'],check=True);print('คลิปเต็ม OK')
elif C=='_reelpage':
    TL=json.load(open('work/tl.json'));D={s['n']:s for s in TL['shots']};t=0;o=[]
    for n,a,d,x0,x1,z0,z1,v in E.REEL:
        s=D[n];a=a if a>=0 else max(0,s['d']+a);d=(max(q['t']+q['d'] for q in s['a'])-s['t']+.22-a) if d==99 else d;a=min(a,s['d']-.05);d=round(min(d,s['d']-a)*24)/24
        o.append(dict(n=n,src=s['t']+a,t=t,d=d,x=[x0,x1],z=[z0,z1],a=[dict(k=q['k'],v=q['v'],x=q['x'],t=t+q['t']-s['t']-a,d=q['d']) for q in s['a']] if v else []));t+=d
    assert t+1.8<=60,f'คลิปสั้นยาว {t+1.8:.1f} วิ เกิน 1 นาที';json.dump(dict(total=t+1.8,end=t,seg=o),open('work/reel.json','w'),ensure_ascii=False)
    h=page('reel','const RL='+open('work/reel.json').read()+';'+open('engine/reel.js').read())
    SUP=open('engine/super.js').read()
    for a,b in(("const INK='#0d1016';",SUP+"const INK='#0d1016';"),("LA=mk(),LB=mk()","LA=sup(mk()),LB=sup(mk())"),("RW=1440,RH=810","RW=1920,RH=1080")):
        assert h.count(a)==1,a;h=h.replace(a,b)
    h=h.replace('subs(CX,T);return s.n','return s.n');m=re.search(r"CX=CV\.getContext\([^)]*\)",h);h=h.replace(m.group(0),"CX=sup(CV.getContext('2d'))",1);open('work/reel.html','w').write(h);print('คลิปสั้น',round(t+1.8,1),'วิ')
elif C=='reel':
    me=[PY if os.path.exists(PY) else sys.executable,'kit.py'];n=E.EPI['no'].replace('.','')
    for c in('_reelpage','_reelmix','_reelrender'):sp.run(me+[c],check=True)
    sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','work/r.txt','-i','work/reel.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'out/{n}_SHORT_9x16.mp4'],check=True);print('คลิปสั้น OK')
elif C=='thumb':
    open('work/thumb.html','w').write(page('thumb','{'+open('episode/thumb.js').read()+'\nwindow.thumb=thumb}'));sp.run(['node','engine/render.js','work/thumb.html','t','out','A','B'],check=True);print('out/THUMB_A.jpg out/THUMB_B.jpg')
elif C=='check':
    for f in sorted(glob.glob('out/*.mp4')):
        i=sp.run(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split();l=sp.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;b=sp.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-an','-vf','scale=160:-1,blackdetect=d=1.2:pix_th=.04','-f','null','-'],capture_output=True,text=True).stderr
        print(f,i,re.findall(r'(I: +\S+|Peak: +\S+)',l)[-2:],'จอดำ',re.findall(r'black_start:\S+',b),f'{os.path.getsize(f)/1e6:.0f}MB')
else:sys.exit(__doc__)
