import sys
src=open('../vid/mix2.py').read();exec(src[:src.index('# ฝน:')].replace('tl2.json','tl.json'))
m=open('../vid/mixf.py').read()
D=lambda n:S[n]['d']
for a,b in[('def drone','def drag'),('def step','def bare'),('def bare','beep='),('def snd','def static'),('def swish','# ----------')]:
    i=m.index(a);exec(m[i:m.index(b,i)])
def bugs(d):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*r*t+p),0,1)**3 for f,r,p in((3900,17,0),(4350,13,1),(4700,21,2)))/3
def eng(d,f0=62):
    t=T(d);f=f0*(1+.05*np.sin(2*np.pi*.5*t)+.015*np.sin(2*np.pi*7*t));p=2*np.pi*np.cumsum(f)/SR;return filt(np.sign(np.sin(p))*.5+np.sin(p*2)*.4+np.sin(p*.5)*.5,40,900)*(.8+.2*np.sin(p*.5))
def bell(d,f=98,b=1):
    t=T(d);return sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t*q) for r,a,q in((.5,.6,.35),(1,1,.45),(1.19,.6,.6),(1.5,.45,.8),(2,.7,.9),(2.52,.35*b,1.3),(3.01,.3*b,1.8),(4.17,.22*b,2.6),(5.4,.15*b,4)))*.4
def heart(t0,d,v,bpm=70):
    k=60/bpm;x=0
    while x<d:
        for o,q in((0,1),(.2,.65)):n=T(.25);put(fx,np.sin(2*np.pi*(44+30*np.exp(-n*35))*n)*np.exp(-n*16),t0+x+o,v*q)
        x+=k
def tone(a,b,v,f=3150):put(fx,sin(f,cl(a,b))*.5,at(a),v,.6,.4)  # หูอื้อ
def sub(a,b,v,f=37,fi=1,fo=.6):put(fx,hum(cl(a,b),f),at(a),v,fi,fo)
hush=lambda a,b,v=.012:put(fx,noise(cl(a,b),60,420),at(a),v,.3,.3)
# --- เปิดเรื่อง: เริ่มมีเสียง แล้วขาดทีละอย่าง ---
put(fx,bugs(4.1),at('A1'),.05,.3,.02);snd('dogs',at('A1',.6),.08,3.4,pan=-.5);snd('creakwood',at('A2',.1),.2,2.6,.05,.03)
for i in range(3):snd('hit',at('A3',.05+i*0),.0)
sub('A3','A4',.05,38,.02,.1);tone('A3','A4',.012);hush('A3','A6');sub('A5','A6',.12,34,.05,.05)
snd('riser',at('A6',1.0),.22,3.15,.2,.03);snd('impact',at('A7',.03),.5,None,.003,1.2);snd('susp',at('A7',.4),.07,3,.4,1)
# --- ถนนสวนยาง ---
e=at('B4',1.2);d=e-at('B1');put(fx,bugs(d),at('B1'),.05,.4,.006);d2=at('B6',.9)-at('B1');y=eng(d2);k=np.ones(len(y));k[:int(D('B1')*SR)]=np.linspace(.35,1,int(D('B1')*SR));put(fx,y*k,at('B1'),.12,.3,.006);snd('wind',at('B1'),.10,min(18,d2),.4,.006,hi=1400);snd('owl2',at('B1',1.2),.1,2,pan=.6)
put(fx,filt(np.stack([np.sin(2*np.pi*425*T(1.0))]*2,1),300,3000),at('B2',2.6),.035,.02,.02);snd('impact',e,.06,.5,.002,.3)
tone('B6','B7',.015);sub('B7','B8',.09);hush('B6','D15');heart(at('B7',.3),1.9,.35,95);snd('fgravel',at('B7'),.0)
# --- หมู่บ้านเงียบ ---
sub('C1','C4',.07);sub('C5','C10',.10,34)
put(fx,np.sin(2*np.pi*(700+900*T(.12)*6)*T(.12))*np.exp(-T(.12)*22),at('C3b',.25),.12);snd('drip',at('C3b',.2),.12,1.4,.01,.6)
snd('riser',at('C3b',1.4),.12,2.9,.4,.1);snd('creakwood',at('C4',.05),.12,at('C4')*0+S['C4']['a'][0]['t']-at('C4')+1.4,.1,.005)
snd('breath',at('C6',1.2),.0);snd('ghost',at('C7',.2),.05,3,.8,.8,hi=900)
for i in range(6):put(fx,filt(clunk(),None,220),at('C8',.78+i*.42),.32+.05*i,pan=[.4,.2,0,-.4,-.2,0][i])
swish(at('C9',.1),.10);snd('hit',at('C9',.5),.2,None,.004,.8);heart(at('C9',.5),3.6,.35,105);swish(at('C10',.78),.13);snd('impact',at('C10',1.12),.22,None,.003,1)
# --- บ้านยาย ---
sub('D1','D9',.08,36)
for i in range(4):put(fx,filt(clunk(),None,160),at('D1',.5+i*.75),.16)
snd('creakwood',at('D2',.4),.02,1.8,hi=300)
for x in np.arange(.5,3.2,.5):put(fx,filt(clunk(),None,130),at('D4',x),.07)
snd('susp',at('D5',.6),.07,3.3,.8,.2)
for i in range(5):put(fx,noise(.12,200,900)*np.hanning(int(.12*SR))[:,None],at('D6',1.05+i*.42),.03,pan=.5)
swish(at('D7',.12),.10);snd('hit',at('D7',.45),.22,None,.003,.9);heart(at('D7',.5),6,.26,88);snd('riser',at('D8',.8),.15,2.75,.4,.01)
snd('ghost',at('D8b',.9),.07,2.2,.4,.4,hi=1200);snd('hit',at('D8b',3.12),.18,None,.003,.7);swish(at('D9',.18),.09);put(fx,filt(clunk(),None,500),at('D9',.42),.35)
sub('D10','D15',.12,33);snd('susp',at('D10',.8),.07,5,1,1);snd('breath',at('D11',2.2),.07,2.6,.4,.4,lo=300);heart(at('D11'),7,.32,72)
put(fx,noise(.7,250,1500)*np.linspace(1,0,int(.7*SR))[:,None],at('D14',.25),.10);snd('riser',at('D15',1.0),.12,3.1,.6,.05)
# --- เผยตัว / ไล่ล่า ---
heart(at('E1'),14.4,.5,112);sub('E1','E4',.2,33);tone('E1','E4',.01,2800);snd('monster',at('E2',.4),.13,3,.6,.6,hi=420);snd('riser',at('E3',.2),.24,2.75,.3,.02);snd('impact',at('E3',.6),.12);y=noise(D('E4'),40,300);put(fx,y,at('E4'),.35,.4,.05);snd('riser',at('E4',.1),.3,2.4,.3,.02)
h=at('E3b',S['E3b']['d']-1.15);snd('ghost',at('E3b',.3),.10,3.6,.8,.3,hi=2200);snd('creakwood',at('E3b',.4),.18,2.2,.2,.4,lo=300);snd('whisp',at('E3b',1),.10,3,.6,.02);snd('scream',h,.34,1.25,.002,.15);snd('wscream',h,.20,1.25,.002,.15);snd('monster',h,.32,1.25,.004,.1);snd('impact',h,.6,None,.002,.8);snd('screech',at('F7',.3),.22,.9,.02,.1);snd('mscream',at('F7',.35),.2,.8,.02,.1);snd('riser',at('F4',2.7),.2,1.5,.2,.02);snd('impact',at('F1'),.6,None,.002,1)
def dr(t0,d,v,bpm=148):
    b=60/bpm
    for i in range(int(d/b*2)):
        q=i%8;n=T(.3)
        if q in(0,3,6):put(mu,np.sin(2*np.pi*(48+75*np.exp(-n*32))*n)*np.exp(-n*12),t0+i*b/2,v)
        if q in(4,):put(mu,filt(rs.randn(len(n)),180,1500)*np.exp(-n*20),t0+i*b/2,v*.4)
        put(mu,filt(rs.randn(int(.04*SR)),5000,None)*np.exp(-T(.04)*90),t0+i*b/2,v*.10,pan=.3*(-1)**i)
def pulse(t0,d,f,v,bpm=148):
    b=60/bpm/2
    for i in range(int(d/b)):n=T(b*.9);put(mu,filt(sum(np.sin(2*np.pi*f*k*n)/k for k in range(1,7)),None,700)*np.exp(-n*9),t0+i*b,v*(1.2 if i%4==0 else .8))
dr(at('F1'),cl('F1','F2')-.02,.42);pulse(at('F1'),cl('F1','F2'),49,.12)
for i in range(6):put(fx,filt(clunk(),None,300),at('F2',.38+i*.45),.35)
sub('F2b','F2b',.16,31,.3,.2);heart(at('F2b'),5.3,.5,84);snd('breath',at('F2b',.2),.05,1.2,.1,.02);snd('ghost',at('F2b',1.6),.09,3,.8,.8,hi=1500);snd('riser',at('F2b',4.2),.15,1.2,.3,.01)
dr(at('F3'),cl('F3','F6'),.46);pulse(at('F3'),cl('F3','F4'),49,.13);pulse(at('F5'),cl('F5','F6'),51.9,.15)
for x,v in((0.5,.22),(1.75,.3),(2.85,.42)):swish(at('F4',x),.12);snd('hit',at('F4',x),v,None,.003,.6)
snd('riser',at('F6',.2),.25,3.2,.4,.02);swish(at('F7',.4),.2);snd('impact',at('F7',1.05),.55,None,.003,.7)
# --- ในมุ้ง: เสียงทั้งหมดถูกขังไว้ ---
a=at('G1');d=cl('G1','G5');mf=lambda n,v,pan,off=0,lo=250,hi=1300:put(fx,loop(n,d-off,lo,hi),a+off,v,1.2,.5,pan)
mf('underwater',.10,0,lo=40);mf('crowd',.12,-.5);mf('whisp',.10,.5,.6,300,2600);mf('dogs',.07,.7,1.4);mf('kid',.045,-.8,3);mf('cry',.045,.4,4)
put(fx,filt(np.stack([bugs(d)]*2,1),None,3000),a,.05,1,.5);sub('G1','G6',.12,41);heart(at('G4'),4.4,.24,66)
swish(at('G5',.5),.15);snd('hit',at('G5',.9),.25,None,.003,.8);snd('riser',at('G5',.6),.2,2.4,.4,.02);snd('rip',at('G6',.9),.45,1.3);snd('crowd',at('G6',.9),.14,1.4,.1,.02)
# --- ระฆัง ---
dr(at('H1'),D('H1'),.4);pulse(at('H1'),D('H1'),55,.13);sub('H2','H6',.10,36);tone('H2','H4',.010);heart(at('H2'),8,.4,100)
put(fx,filt(clunk(),None,120),at('H3',.95),.3);snd('monster',at('H4',.4),.12,2.1,.4,.2,hi=500);snd('riser',at('H4',.3),.12,2.2,.4,.05)
put(fx,filt(bell(4,98),None,260),at('H5',1.0),.55,.003,1);snd('impact',at('H5',1.0),.15);snd('riser',at('H6',.3),.32,2.9,.3,.02)
h=at('H7',.62);put(fx,bell(9),h,.85,.002,3);put(fx,bell(9,98.7),h+.02,.4,.002,3,.5);snd('impact',h,.5)
snd('scream',at('H7b'),.28,2,.02,.05);snd('mscream',at('H7b',.2),.2,1.8,.1,.05);snd('monster',at('H7b'),.35,2,.05,.05);snd('screech',at('I7',2.6),.16,1.5,.5,.02);snd('monster',at('H8',.1),.3,2.1,.2,.05,hi=1800);snd('scream2',at('H8',.6),.13,1.5,.5,.02,hi=2600);snd('rip',at('H8',1.9),.45,1);snd('impact',at('H8',2.1),.5);snd('glass',at('H8',2.12),.25)
a=at('H8',2.15);d=at('H10',1.2)-a
for n,v,p,o in(('dogs',.3,-.6,0),('crowd',.26,.3,0),('kid',.12,.7,.3),('laugh',.10,-.7,.5),('bells',.10,.5,.2),('gallop',.0,0,0)):put(fx,loop(n,d-o,120,7000),a+o,v,.03,1.4,p)
for i,(n,v) in enumerate((('doorslam',.4),('glass',.3),('door',.25),('doorslam',.35),('glass',.22),('creakwood',.25),('doorslam',.3))):snd(n,at('H9',.1+i*.42),v,None,pan=[-.6,.5,.2,.6,-.4,0,-.7][i])
put(fx,eng(3.2),at('H9'),.10,.05,.8,.4)
# --- ปมท้าย ---
d=cl('H10','I3');put(fx,bugs(d),at('H10'),.04,1.5,.8);snd('wind',at('H10',.6),.12,12,1,2,hi=900);swish(at('H10',.2),.06);snd('breath',at('I1',.1),.16,3,.1,.5);swish(at('I2',.5),.06);put(fx,noise(.1,1500,6000),at('I2',2.8),.05);snd('hit',at('I2',2.0),.10,None,.01,1);sub('I2','I3',.08,38)
for i in range(6):step(at('I3',.2+i*.42),.07,60,900)
put(fx,noise(D('I4'),500,3200),at('I4'),.022,.01,.02);
for f in(1180,1480,980):put(fx,np.sin(2*np.pi*f*T(.03)),at('I4',.02),.03)
put(fx,sin(1900,.35)*np.linspace(.2,1,int(.35*SR)),at('I4',.0),.05,.02,.05);put(fx,noise(.06,600,4000),at('I4',D('I4')-.12),.12)
sub('I4','I7',.13,35);heart(at('I5'),3.3,.4,92);snd('susp',at('I5',.4),.08,3.6,.8,.8)
for x in np.arange(.1,D('I6')-1.4,1.0):put(fx,clunk()*.35,at('I6',x),.20)
put(fx,clunk(),at('I6',D('I6')-1.35),.6);snd('hit',at('I6',D('I6')-1.35),.2)
snd('riser',at('I7',.3),.3,3.0,.4,.02);snd('hit',at('I7',1.76),.3,None,.003,1);snd('monster',at('I7',1.9),.16,2.2,.3,.05,hi=700);snd('impact',at('I8',.02),.45,None,.002,.7)
# --- ดนตรีแต่งเอง ---
def pad(a,b,f,v,fi=1.5,fo=1.0):put(mu,drone(f,cl(a,b)),at(a),v,fi,fo)
for a,b,f,v,*q in[('A1','A2',55,.10,1,.05),('A7','A7',49,.20,.05),('B1','B4',55,.08),('C2','C4',46.2,.08),('C7','C10',43.7,.13),('D3','D4',51.9,.07),('D5','D8',46.2,.13),('D8b','D8b',43.7,.16,.3),('D10','D13',46.2,.14),('D14','D15',43.7,.15),('E2','E4',41.2,.24,.4,.02),('F2b','F2b',41.2,.12,.5),('F4','F7',49,.14,.2,.1),('G3','G4',65.4,.12),('G3','G4',98,.05),('H4','H6',46.2,.2,.8,.05),('H10','I1',55,.12),('I2','I3',46.2,.13),('I5','I6',43.7,.14),('I8','I8',49,.17,.8,2.5),('I8','I8',73.4,.07,2,2.5)]:pad(a,b,f,v,*(q+[1.5,1.0][len(q):]))
for n,o,f in[('A7',.3,196),('A7',1.6,185),('B2',1,261.6),('B2',3,233.1),('C3b',.6,220),('D3',.6,261.6),('D3',2,246.9),('D10',.3,207.7),('D15',2.2,174.6),('G3',.4,261.6),('G3',1.8,311.1),('G4',.3,293.7),('G4',1.8,261.6),('G4',3.4,392),('H10',.8,261.6),('I1',.5,233.1),('I1',2.2,220),('I2',2.2,185),('I8',.9,196),('I8',2,220),('I8',3.3,261.6),('I8',4.6,246.9),('I8',6,196),('I8',7.4,185)]:piano(at(n,o),f)
# --- เสียงพูด ---
seg=[(at('C6',.95),at('G1'))]
for s in TL['shots']:
    n=s['n']
    for i,a in enumerate(s['a']):
        y=sf.read(f'v/{n}_{i}.wav')[0];y=y/max(1e-6,np.sqrt((y**2)[abs(y)>.01].mean()))*.12;v=a['v']
        if v=='V10':
            y=filt(y,200,3200);put(vo,y,a['t'],.95)
            for dl,q in((.13,.35),(.27,.25),(.44,.16),(.7,.1)):put(vo,y,a['t']+dl,q,pan=.5 if int(dl*100)%2 else -.5)
        elif v=='V11':
            y=np.tanh(filt(y,450,2800)*7)*.16;put(vo,y,a['t'],1)
            for dl,q in((.24,.4),(.5,.2),(.82,.1)):put(vo,y,a['t']+dl,q,pan=.6 if dl<.4 else -.6)
        else:
            put(vo,y,a['t'],1.0 if v=='N01' else 1.1)
            if v=='V01' and n not in('C10','D7','D11'):
                for dl,q in((.12,.08),(.26,.05)):put(vo,filt(y,300,2500),a['t']+dl,q)
e=np.convolve(abs(vo).max(1)[::480],np.ones(24)/24,'same');duck=1-.55*np.clip(e/.06,0,1);k=np.ones(18)/18;duck=np.interp(np.arange(N),np.arange(len(duck))*480,np.convolve(np.pad(duck,9,'edge'),k,'same')[9:-9][:len(duck)])[:,None]
b=fx*duck+mu*(.45+.55*duck)*1.05
b=b/np.maximum(1,(abs(b).max(1)/.62)[:,None]**.6);sf.write('stem_b.wav',b,SR,subtype='FLOAT');sf.write('stem_fx.wav',fx,SR,subtype='FLOAT');m_=vo+b;m_[-int(1.5*SR):]*=np.linspace(1,0,int(1.5*SR))[:,None]
sf.write('mix_raw.wav',m_*.5,SR,subtype='FLOAT')
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
print('peak',abs(m_).max(),N/SR)
for q in 'ABCDEFGHI':
    n=[s['n'] for s in TL['shots'] if s['n'][0]==q];i,j=int(at(n[0])*SR),int((at(n[-1])+D(n[-1]))*SR);print(q,'vo',db(vo[i:j]),'fx',db(fx[i:j]),'mu',db(mu[i:j]),'mix',db(m_[i:j]))
subprocess.run("ffmpeg -y -loglevel error -i mix_raw.wav -af 'aresample=192000,volume=9dB,alimiter=limit=0.75:attack=3:release=120:level=0,aresample=48000' -c:a pcm_s16le mix.wav",shell=True,check=True)
E2=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000);o=[];n=1
for s in TL['shots']:
    for a in s['a']:o.append(f"{n}\n{E2(a['t'])} --> {E2(a['t']+a['d']+.25)}\n"+a['x'].replace('\n',' ')+'\n');n+=1
open('out/EP02_subtitles_th.srt','w').write('\n'.join(o))
