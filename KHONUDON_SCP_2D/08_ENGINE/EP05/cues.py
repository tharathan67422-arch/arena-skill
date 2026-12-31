# เสียงประกอบ EP05  ธีม: คลื่นวิทยุ โลหะ ใบข้าวโพดแห้ง และความเงียบ
D=lambda n:S[n]['d'];end=lambda n:S[n]['t']+S[n]['d'];_pz={}
def P(n,i=0):  # เวลาที่คำพูดเริ่มใหม่หลังหยุดครั้งที่ i (สูตรเดียวกับภาพ)
    if n not in _pz:
        o=[];r=sp_=0
        if S[n]['a']:
            a=S[n]['a'][0]
            for j,v in enumerate(TL['env'].get(a['k'],[])):
                if v<.1:r+=1
                else:
                    if sp_ and r>=3:o.append(a['t']-S[n]['t']+j/12)
                    r=0;sp_=1
        _pz[n]=o
    L=_pz[n];return L[i] if i<len(L) else (L[-1] if L else D(n)*.5)
rng=np.random.RandomState(11)
# ---------- เครื่องดนตรีเสียงของตอนนี้ ----------
def corn(t,d,v,pan=0):put(fx,noise(d,1500,7000)*(np.clip(np.sin(2*np.pi*3.1*T(d)+np.sin(5*T(d))),0,1)**2)[:,None],t,v,.05,.1,pan)
def snap(t,v=.2,pan=0):n=T(.18);y=filt(rng.randn(len(n)),900,6500)*np.exp(-n*70);k=int(.03*SR);y[k:]+=.6*(filt(rng.randn(len(n)),1500,8000)*np.exp(-n*90))[:-k];put(fx,y/abs(y).max(),t,v,.001,.03,pan)
def hiss(t,d,v,pan=0):put(fx,noise(d,700,3600)*(.6+.4*np.sign(np.sin(2*np.pi*7*T(d)+3*np.sin(11*T(d)))))[:,None],t,v,.01,.05,pan)
def tune(t,d,v=.05,a=500,b=2300,k=3):n=T(d);f=a+(b-a)*(.5+.5*np.sin(2*np.pi*k*n/d+np.sin(9*n)));put(fx,filt(np.sin(2*np.pi*np.cumsum(f)/SR)*(.5+.5*np.sin(2*np.pi*23*n))+.5*rng.randn(len(n)),350,3400),t,v,.02,.06)
def howl(t,d,v,f=880,up=1.04):n=T(d);u=n/d;y=np.sin(2*np.pi*np.cumsum(f*(1+(up-1)*u)*(1+.004*np.sin(2*np.pi*6*n)))/SR)+.35*np.sin(2*np.pi*np.cumsum(2.01*f*(1+(up-1)*u))/SR);y=rev(y*u**1.6,1.2,.35);put(fx,y/abs(y).max(),t,v,.02,.25)   # ไมค์หอน = ตัวมัน
def neon(t,d,v):n=T(d);put(fx,filt(sum(np.sin(2*np.pi*100*k*n+k)/k for k in range(1,14)),180,5000)*(.75+.25*np.sign(np.sin(2*np.pi*1.7*n)+np.sin(2*np.pi*4.3*n))),t,v,.05,.1)
def slith(t,d,v,pan=0):n=T(d);put(fx,filt(rng.randn(len(n)),140,1300)*(.35+.65*np.sin(2*np.pi*2.3*n+2*np.sin(3*n))**2),t,v*.8,.08,.15,pan)
def mouths(t,d,v,n=5):  # หลายปากกระซิบทับกัน คนละความเร็ว
    y=g('whisp')
    for i in range(n):
        r=.62+.17*i;k=(np.arange(int(d*SR))*r+i*31000).astype(int)%len(y);put(fx,filt(y[k],250,4200),t+i*.03,v*(1-.1*i),.25,.3,-.7+1.4*i/max(1,n-1))
def rod_(t,v=.3,f=520,pan=0):n=T(1.1);y=sum(a*np.sin(2*np.pi*f*r*n+r)*np.exp(-n*q) for r,a,q in((1,1,7),(2.32,.7,9),(4.25,.45,13),(6.63,.3,18)))+.6*filt(rng.randn(len(n)),1200,7000)*np.exp(-n*60);put(fx,y/abs(y).max(),t,v,.001,.15,pan)   # ขาไมค์เหล็ก
def tin_(t,v=.3,f=265,pan=0):n=T(.7);y=sum(a*np.sin(2*np.pi*f*r*n)*np.exp(-n*q) for r,a,q in((1,1,12),(1.47,.8,14),(2.09,.6,18),(2.56,.5,22),(3.9,.3,30)))+.5*_nz(.7,500,3500)*np.exp(-n*45);put(fx,y/abs(y).max(),t,v,.001,.1,pan)   # ปี๊บ
def knock(t,v=.25,k=3,gap=.4,pan=0,lo=None):
    for i in range(k):n=T(.3);put(fx,filt(np.sin(2*np.pi*(170-40*n)*n)*np.exp(-n*32)+.5*_nz(.3,600,2600)*np.exp(-n*80),lo,None),t+i*gap,v,.001,.05,pan)
def step(t,v=.12,lo=60,hi=900,pan=0):n=T(.16);put(fx,filt(rng.randn(len(n)),lo,hi)*np.exp(-n*32)+.8*np.sin(2*np.pi*70*n)*np.exp(-n*40),t,v,.002,.03,pan)
def steps(n,o,k,gap,v=.1,lo=60,hi=900):[step(at(n,o+i*gap),v,lo,hi,.25*(-1)**i) for i in range(k) if o+i*gap<D(n)]
def gen(t,d,v,sick=0):n=T(d);f=27*(1+sick*.25*np.sin(2*np.pi*1.4*n)*np.linspace(0,1,len(n)));p=2*np.pi*np.cumsum(f)/SR;put(fx,filt(sum(np.sin(p*k+k*k)/k**.7 for k in range(1,12))*(.7+.3*np.sin(p/2)),35,420),t,v,.4,.4)   # เครื่องปั่นไฟ
def spark(t,v=.2):y=np.zeros(int(.5*SR));[y.__setitem__(slice(o,o+400),y[o:o+400]+rng.randn(400)*np.exp(-np.arange(400)/60)) for o in (rng.rand(14)**1.5*.44*SR).astype(int)];put(fx,filt(y,1800,None)/3,t,v,.001,.05)
def drop(t,v=.18,f=1050,pan=0):n=T(.16);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.1*n/.16))/SR)*np.exp(-n*26),t,v,.001,.02,pan)
def beep(t,v=.06,f=880,d=.09):put(fx,sin(f,d)+.3*sin(f*2,d),t,v,.004,.03)
def rumble(t,d,v):put(fx,noise(d,22,110),t,v,.15,.5)
def choir(t,d,fs,v,fi=1.2,fo=1.5):
    n=T(d);y=np.zeros((len(n),2))
    for j,f in enumerate(fs):
        for s in(-1,1):
            q=2*np.pi*np.cumsum(f*(1+.003*s)*(1+.006*np.sin(2*np.pi*(4.7+.3*j)*n+j)))/SR;w=sum(np.sin(q*k)/k for k in range(1,12));w=filt(w,520,900)*1.2+filt(w,1000,1500)*.6+filt(w,None,400)*.4;y[:,0 if s<0 else 1]+=w
    put(mu,rev(y/abs(y).max(),1.6,.4)[:len(n)],t,v,fi,fo)
def truck(t,d,v):n=T(d);y=filt(sum(np.sin(2*np.pi*f*k*n+k)/k for f in(185,233) for k in range(1,14)),120,2600);y=rev(y*np.minimum(1,n/.06),1.6,.4);put(fx,y/abs(y).max(),t,v,.02,.5)
def wind_(a,b,v,**k):
    d=cl(a,b);t0=at(a)
    while d>0:snd('wind',t0,v,min(d,20),.6,.6,**k);t0+=19.4;d-=19.4
def crick(a,b,v=.012):put(fx,bugs(cl(a,b)),at(a),v,.5,.4)
# ---------- พื้นบรรยากาศ ----------
crick('A1','A2',.007);wind_('A3','A3',.10);wind_('B1','B8',.10,hi=2600);crick('B2','B5',.009);gen(at('B7'),cl('B7','B8'),.05)
gen(at('C1'),cl('C1','D11')-.1,.07);put(fx,hum(cl('C2','C5'),50),at('C2'),.05,.4,.3);gen(at('E1'),cl('E1','E10'),.04);neon(at('E1'),D('E1'),.05);wind_('E7','E8',.10);gen(at('F1'),cl('F1','F9'),.075);gen(at('F10'),D('F10'),.13,1)
wind_('F12','G3',.07);sub('G4','G10',.10,38);sub('H1','H7',.10,41);neon(at('H8'),cl('H8','H9'),.02);put(fx,hum(cl('J1','J5'),50),at('J1'),.07,.3,.3);wind_('K1','K4h',.11);crick('K4b','K4d',.008);put(fx,hum(cl('K5','L5'),50),at('K5'),.075,.3,.1)
sub('O1','O10',.10,40);crick('Q8b','Q8c',.006);wind_('Q8b','Q8c',.05,hi=1800);wind_('T9','T10',.12)
# ---------- SC01 ----------
howl(at('A0'),.95,.20,740,1.10);mouths(at('A0'),.98,.10,5);sting('sub',at('A0'),.5);sting('scrape',at('A0'),.16)
beep(at('A1',.18),.05,1320,.05);hiss(at('A1',.2),3.5,.022);tune(at('A2',.05),P('A2')-.05,.045);beep(at('A2',P('A2')),.07,990,.12);hiss(at('A2',P('A2')),D('A2')-P('A2'),.03);sting('bell',at('A2',P('A2')),.12)
[step(at('A3',.1+i*.27),.09,60,700,(-.5,.4,0,-.2,.6)[i%5]) for i in range(11)];snd('crowd',at('A3'),.06,D('A3'),.3,.3,hi=900);corn(at('A3'),D('A3'),.035)
climb('breath',at('A4',.6),max(.4,P('A4')-.65),.10);sting('cluster',at('A4',P('A4')),.26);mouths(at('A4',P('A4')),1.2,.05,3)
# ---------- SC02 ----------
sting('gong',at('B1'),.42);snd('crow',at('B1',1.6),.09,2.4,.05,.5,pan=.5);corn(at('B1'),D('B1'),.03);steps('B2',.05,2,.4,.12);put(fx,noise(.5,500,3000),at('B2',.9),.06,.1,.2);[drop(at('B3',.5+i*.32),.08,1300) for i in range(3)];drop(at('B3',1.7),.16,900)
snap(at('B3b',.55),.34);[beep(at('B3b',1.5+i*.28),.05,2100+90*i,.02) for i in range(3)];[snap(at('B3b',1.5+i*.28),.10,(-.3,0,.3)[i]) for i in range(3)]
beep(at('B4',.35),.06,990,.10);hiss(at('B4',.4),D('B4')-.4,.026);sting('wood',at('B4',.35),.16);climb('piano',at('B5',.1),1.1,.12);heart(at('B5',1.2),D('B5')+D('B6')-1.4,.30,70)
snd('lockclk',at('B6',.5),.16,.35,.005,.05);hiss(at('B6'),.5,.03);hiss(at('B6',P('B6')),D('B6')-P('B6'),.045);sting('scrape',at('B6',P('B6')),.13);rumble(at('B7'),D('B7'),.05);beep(at('B7',.5),.03,620,.3)
u=P('B8');snd('creakwood',at('B8',u-.1),.17,1.5,.1,.3,lo=300);rod_(at('B8',u+1.25),.10,300);howl(at('B8',u),1.4,.05,560,1.08)
# ---------- SC03 ----------
[put(fx,bell(1.8,f,.5),at('C1',.35+i*.13),.10) for i,f in enumerate((1175,988))];snd('door',at('C1',.3),.13,1.1,.02,.2);hiss(at('C2'),D('C2'),.012);snd('creakwood',at('C3',.1),.12,1.2,.05,.3,lo=250);sting('glass',at('C3',P('C3')),.10)
swish(at('C5',.15),.07);snd('cry',at('C5',.8),.05,2.0,.3,.5,hi=2200)
snd('rain',at('C6'),.12,D('C6'),.05,.1);gen(at('C6',.7),D('C6')-.75,.22);snd('lockclk',at('C6',.35),.14,.5,.005,.1);rumble(at('C6',2.2),2.2,.16);snd('monster',at('C6',2.6),.12,1.8,.2,.2,hi=600)
[put(fx,sin(1500+170*i,.25)*np.exp(-T(.25)*16),at('C7',.3+i*.42),.06,.001,.05,.3*(i-1)) for i in range(3)];put(fx,noise(.5,500,2500),at('C7',.2),.05,.1,.2)
[drop(at('C8',.3+i*.27),.12,520+30*(i%3)) for i in range(5)];snd('cough',at('C8',1.8),.14,1.3,.02,.2);sting('string',at('C8',3.4),0) if 0 else climb('string',at('C8',3.1),1.7,.07)
snd('door',at('C8b',.3),.11,1.1,.02,.2,hi=2600);neon(at('C8b',.7),D('C8b')-.7,.05);[put(fx,sin(1900,.2)*np.exp(-T(.2)*24),at('C8b',1.4+i*.33),.035,.001,.05,(-.6,-.3,.3,.6)[i%4]) for i in range(6)]
sting('wood',at('C9',.3),.18);swish(at('C9',D('C9')*.62),.09);sting('drum',at('C9',D('C9')*.62+.4),.34);beep(at('C9',D('C9')*.62+.4),.05,440,.4)
snd('creakwood',at('C10',.1),.14,.7,.02,.2,lo=300);hiss(at('C10',.8),D('C10')-.8,.02);sting('strings',at('C11',P('C11')),.22);slith(at('C11',P('C11')),1.6,.14);climb('breath',at('C11',max(0,P('C11')-1.1)),1.05,.10)
# ---------- SC04 ----------
put(fx,noise(.4,300,1800),at('D2',.5),.06,.02,.1);rod_(at('D2',1.1),.12,410);snd('creakwood',at('D4',.3),.09,1.2,.05,.2,lo=400);sting('cluster',at('D4',1.2),.13);howl(at('D5',.5),.8,.045,1180)
u=P('D6');climb('string',at('D6',max(0,u-1.2)),min(1.2,u),.10);[put(fx,filt(clunk(),2600,None),at('D6',u+i*.145),.16,pan=.3*(-1)**i) for i in range(7)];sting('crack',at('D6',u),.18)
howl(at('D7',.1),1.1,.12,620,.9);corn(at('D7'),D('D7'),.09);mouths(at('D7',.5),2.1,.09,4);snd('dogs',at('D7b',.1),.05,1.5,.2,.4,hi=900);sting('sub',at('D7b',1.4),.42);[beep(at('D7b',1.4),.03,2400,.03)]
swish(at('D8',.3),.10);snd('glass',at('D8',.75),0);step(at('D8',.72),.2,80,500);rod_(at('D8',.74),.12,240);sting('drum',at('D9',.35),.22)
[beep(at('D10',i*D('D10')/7),.06+.006*i,660,.08) for i in range(7)];pulse(at('D10'),cl('D10','D11')-.3,46.2,.07,120);snd('breath',at('D11',.2),.14,D('D11')-.4,.1,.3);drop(at('D11',2.4),.12,700)
# ---------- SC05 ----------
steps('E1',.15,7,.45,.10,80,1500);put(fx,noise(.3,600,3000),at('E2',.4),.05,.05,.1);snd('tick',at('E2',.1),.05,2.2,.2,.2);drop(at('E2',1.5),.14,600);sting('water',at('E2',1.5),.10)
snd('book',at('E4',.3),.13,1.3);[put(fx,noise(.13,1800,6000),at('E4',1.7+i*.24),.055,.02,.03,-.4+.1*i) for i in range(9)];sting('gong',at('E4',P('E4',9)),.30);slith(at('E5',.2),D('E5')-.2,.26,-.4);snd('torch',at('E5'),.04,2,.1,.2)
snd('book',at('E5b',.2),.16,1.1);put(fx,noise(.6,1500,5000),at('E5b',.9),.03,.1,.2);[put(fx,noise(.10,1800,5200),at('E5c',.3+i*.19),.06,.02,.03) for i in range(12)];heart(at('E5c',1.2),cl('E5c','E5d')-1.4,.30,76);sting('bell',at('E5d',P('E5d')),.18);drop(at('E5d',1.8),.12,480)
u=P('E6');slith(at('E6',u),1.3,.2);put(fx,np.sin(2*np.pi*np.cumsum(90*(1+.6*np.sin(2*np.pi*2.2*T(.9))))/SR)*np.hanning(len(T(.9))),at('E6',u),.30);sting('gasp',at('E6',u+.1),.22);corn(at('E7'),D('E7'),.05);snd('fgravel',at('E7',.2),.07,2.5,.1,.3)
snd('door',at('E8'),.2,1.2,.01,.2);snd('creakwood',at('E8',.2),.13,1.4,.05,.3);climb('piano',at('E8',.7),max(.5,P('E8')-.75),.16);sting('cluster',at('E8',P('E8')),.34);mouths(at('E8',P('E8',1)),1.6,.035,3)
u=P('E10');[rod_(at('E10',u-.1+i*.22),.16+.03*i,250+40*i,.3*(-1)**i) for i in range(4)];howl(at('E10',u),1.2,.07,480,1.15)
# ---------- SC06 ----------
hiss(at('F1'),cl('F1','F2'),.012);climb('breath',at('F2',max(0,P('F2')-1)),.95,.10);sting('glass',at('F2',P('F2')),.20);swish(at('F3',.8),.05);put(fx,noise(1.1,700,3600),at('F3',.9),.06,.3,.2)
sting('scrape',at('F4',.2),.24);slith(at('F4',.3),2.8,.16);heart(at('F4',.6),cl('F4','F5')-1.2,.42,84);[drop(at('F5',1.2+i*1.5),.09,760) for i in range(4)];hiss(at('F5'),D('F5'),.02)
beep(at('F6',.4),.06,440,.3);snd('creakwood',at('F8',.4),.06,1.6,.2,.3)
[spark(at('F10',.5+i*.55),.15) for i in range(4)];put(fx,filt(clunk(),None,900),at('F11',.55),.5);sting('sub',at('F11',.55),.42);n_=D('F12')
[beep(at('F12',.1+i*n_/10),.07,660-14*i,.08) for i in range(10)];heart(at('F12'),n_,.34,66);snd('breath',at('F12',.3),.06,2.2,.3,.4)
snd('thunder',at('F13',.35),.20,1.4,.005,.4);snd('thunder',at('F13',P('F13')),.26,1.8,.005,.6);sting('strings',at('F13',P('F13')+.02),.18);snd('rain',at('F13'),.09,D('F13'),.3,.2)
# ---------- SC07 ----------
snd('thunder',at('G1',.35),.28,1.6,.002,.5);rumble(at('G1',.4),2,.14);snd('rain',at('G1'),.09,cl('G1','G2'),.1,.2);u=max(.5,P('G2')-.05);climb('roll',at('G2',.0),u,.18);big(at('G2',u),.62,'cluster');howl(at('G2',u),1.5,.16,690,1.12)
u=P('G3');snd('monster',at('G3',.1),.16,2.6,.2,.3,hi=1100);[rod_(at('G3',.3+i*.31),.20,210+60*i,(-1)**i*.5) for i in range(5)];mouths(at('G3',u),D('G3')-u,.12,5);sting('drum',at('G3',u),.42)
snd('glass',at('G4',.35),.5);snd('glass',at('G4',.62),.25,1.2,pan=.5);sting('crack',at('G4',.35),.4);dr(at('G4',.35),D('G4')-.4,.30,138);snd('screech',at('G4',1.0),.09,1.3,.05,.3,hi=4200)
howl(at('G5',.0),.6,.08,930);hiss(at('G5'),D('G5'),.02);sting('bell',at('G5',P('G5')),.16);sting('gasp',at('G6',.15),.26);heart(at('G7',.2),cl('G7','G8')-.5,.30,92);snd('breath',at('G6',1),.06,2.2,.2,.3)
slith(at('G7'),D('G7'),.14);[rod_(at('G7',.4+i*.8),.09,190+20*i,-.6+.6*i) for i in range(3)];[beep(at('G8',.9+i*.19),.035,2300-40*i,.02) for i in range(7)];climb('string',at('G8',1.0),1.2,.10);step(at('G8',2.2),.14,200,1500)
beep(at('G9',.35),.10,990,.12);hiss(at('G9',.4),D('G9')-.4,.06);sting('scrape',at('G9',.36),.10);swish(at('G10',.2),.14);rod_(at('G10',.46),.4,180);big(at('G10',.46),.6,'scrape');howl(at('G10',.5),1.8,.16,560,1.3)
# ---------- SC08 ----------
t0=at('H1');dr(t0,cl('H1','H6'),.40,150);pulse(t0,cl('H1','H6'),46.2,.10,150);snd('frunf',at('H1'),.22,2.5,.02,.1);[slith(at('H1',.2+i*.7),.6,.30,(-.7,.7,-.4)[i]) for i in range(3)];snd('breath',at('H1',.2),.14,2.2,.05,.1)
snd('lockclk',at('H2',.45),.16,.35,.005,.05);snd('laugh',at('H2',P('H2')-.1),.15,1.3,.02,.2,lo=500,hi=3000);hiss(at('H2'),D('H2'),.05);[step(at('H3',1.0+i*.21),.13,500,3500,.3*(-1)**i) for i in range(2)];beep(at('H3',P('H3')),.08,1180,.4);hiss(at('H3',P('H3')),D('H3')-P('H3'),.07)
sting('scrape',at('H4',.55),.26);snd('bodyfall',at('H4',.75),.30);slith(at('H4',.9),2.0,.34);snd('pain',at('H4',.8),.10,1.2,.02,.3);step(at('H5',.45),.30,80,900);step(at('H5',P('H5')+.3),.30,80,900);snd('creakwood',at('H5',.6),.12,2,.05,.2)
sting('crack',at('H6',.75),.44);spark(at('H6',.76),.40);spark(at('H6',1.1),.22);snd('doorslam',at('H7',.35),.34,1.2);[tin_(at('H7',.5+i*.17),.14,240+22*i,-.5+.3*i) for i in range(5)];snd('breath',at('H7',1.2),.13,1.4,.05,.2)
knock(at('H7b',.25),.20,3,.45,.6);[knock(at('H7b',2.5+i),.13,2,.28,.6) for i in range(1)];climb('piano',at('H7c',0),max(.4,P('H7c')-.05),.13);sting('cluster',at('H7c',P('H7c')),.22);steps('H7d',.35,2,.5,.15,60,1400);snd('torch',at('H7d',1.2),.04,1.8,.1,.3)
[snap(at('H7e',1.8+i*.25),.07) for i in range(3)];swish(at('H7f',.6),.05);[tin_(at('H7g',.75+i*.4),.16,520,.2) for i in range(3)]
u=max(.6,min(P('H8',1)-.45,D('H8')-1.8));hiss(at('H8'),u+.42,.07);tune(at('H8'),u+.42,.05);tin_(at('H8',u+.42),.42);tin_(at('H8',u+.62),.16,300)
a_,b_=P('H9',0),P('H9',2);o_=max(a_-.25,.4);z_=a_+(b_-a_)*.55;hiss(at('H9',o_+.15),max(.2,z_-o_),.06);tin_(at('H9',z_+.35),.26,280);tin_(at('H10',.7),.24,300);[beep(at('H10',1.0+i*.36),.035,1500,.03) for i in range(4)]
[(rumble(at('H11',P('H11')+i*1.2566+.25),.5,.3),snd('impact',at('H11',P('H11')+i*1.2566+.28),.26,.9)) for i in range(2)];slith(at('H11'),D('H11'),.08);tone('H12','H12',.012,2500)
# ---------- SC09 ----------
slith(at('J1'),D('J1'),.20);howl(at('J1',.1),1.3,.06,430,1.1);snd('creakwood',at('J1',.6),.12,2,.1,.3);[beep(at('J2',.15+i*.88),.08,620,.1) for i in range(3)];snd('breath',at('J2',.3),.10,2.2,.1,.3)
sting('wood',at('J3',.3),.10);snd('cry',at('J4',.2),.035,3,.5,.8,hi=1800);steps('J5',1.1,3,.35,.09,70,1300);[put(fx,noise(.32,900,4200),at('J7',.4+i*1.15),.07,.05,.1,-.3+.3*i) for i in range(3)];snd('lockclk',at('J8',.4),.18,.6,.005,.1);pulse(at('J7'),cl('J7','J8b'),41.2,.07,96)
[tin_(at('J8b',.35+i*.6),.13+.03*i,250-12*i) for i in range(3)];dr(at('J8b',.4),D('J8b')-.45,.22,110)
# ---------- SC10 ----------
howl(at('K1',.75),.5,.07,1250,1.02);[snd('mscream',at('K1',1.15),.05,1.4,.02,.4,lo=500,hi=2400)];rumble(at('K1'),D('K1'),.05);snd('dogs',at('K1',2.4),.04,1,.1,.3,hi=1200)
snd('glass',at('K2',.35),.46);sting('drum',at('K2',.35),.5);snd('monster',at('K2',.5),.26,2.2,.03,.2);[rod_(at('K2',.55+i*.17),.22,170+22*(i%4),.5*(-1)**i) for i in range(12)]
dr(at('K2',.35),end('K4')-at('K2',.35)-.1,.44,156);pulse(at('K2',.35),end('K4')-at('K2',.35)-.1,49,.11,156);corn(at('K3'),cl('K3','K4'),.17);[snap(at('K3',.1+i*.21),.13,.6*(-1)**i) for i in range(12)];snd('frung',at('K3'),.2,2.7,.02,.1);snd('breath',at('K3'),.18,2.6,.05,.1)
[snap(at('K4',.1+i*.19),.22,-.2+.03*i) for i in range(15)];[rod_(at('K4',.2+i*.3),.12,200,-.3) for i in range(9)]
snd('breath',at('K4b',.1),.10,1.1,.02,.3);heart(at('K4b',.5),2.2,.30,96);snap(at('K4b',2.0),.09,-.7);corn(at('K4c'),D('K4c'),.018,-.5);howl(at('K4c',P('K4c')-.1),1.2,.028,980)
climb('breath',at('K4d',.2),max(.5,P('K4d')-.3),.13);sting('gong',at('K4d',P('K4d')),.24);[knock(at('K4e',x-.02),.34,1) for x in(.35,.75,1.15)];tone('K4e','K4e',.008,1800)
u=P('K4f')-.2;snd('creakwood',at('K4f',u),.26,D('K4f')-u,.2,.1,lo=250);climb('string',at('K4f',u),D('K4f')-u,.20);[snap(at('K4f',u+.15+i*.24),.18) for i in range(9)]
snd('whoosh',at('K4g',.85),.26,.5);big(at('K4g',1.15),.66,'crack');snd('impact',at('K4g',1.15),.40,1.6);[snap(at('K4g',1.2+i*.09),.2,.5*(-1)**i) for i in range(5)];snd('bodyfall',at('K4g',1.5),.24);u=P('K4h');swish(at('K4h',u-.2),.13);rod_(at('K4h',u+.05),.26,230);howl(at('K4h',u),1.0,.07,640,.85)
[(spark(at('K5',i*.95+.5),.26),snd('lockclk',at('K5',i*.95+.47),.12,.2,.003,.05)) for i in range(4)];heart(at('K6'),D('K6')+D('K7')-.4,.30,104);slith(at('K6',.3),2.4,.09)
swish(at('K7',.9),.05);snd('doorslam',at('K8',.72),.5,1.6);sting('sub',at('K8',.75),.40);snd('lockclk',at('K8',1.12),.30,.7,.003,.1)
[put(fx,filt(clunk(),None,240),at('K9',.12+i*.349),.42,pan=.2*(-1)**i) for i in range(10)];snd('underwater',at('K9'),.12,D('K9'),.1,.2);slith(at('K10',.3),2.6,.24);[rod_(at('K10',.5+i*.55),.13,260+30*i) for i in range(4)];climb('string',at('K10',1.0),1.4,.14);sting('cluster',at('K10',2.42),.28);mouths(at('K10',2.3),.95,.12,5)
# ---------- SC11 ----------
snd('frunf',at('L1'),.2,.9,.01,.2);snd('breath',at('L1',.6),.14,1.6,.05,.2);[put(fx,filt(clunk(),None,240),at('L1',.3+i*.4),.3) for i in range(6)];beep(at('L2',.7),.10,520,.28);sting('drum',at('L2',.7),.26);hiss(at('L2',.8),D('L2')-.9,.03)
dr(at('L1'),cl('L1','L2'),.28,132);u=P('L4',0);climb('roll',at('L4',0),max(.3,u-.1),.2);howl(at('L4',u),2.4,.14,1040,1.06);sting('sub',at('L4',u),.5)
u=P('L5');put(fx,filt(clunk(),700,None),at('L5',u-.1),.6);sting('wood',at('L5',u-.1),.42);tone('L5','L5',.010,3150)
hiss(at('L6',.1),D('L6')-.2,.035);snd('underwater',at('L6'),.10,D('L6'),.1,.3);howl(at('L6',P('L6')),1.4,.09,1040,1.06);steps('L6',.2,3,.45,.10,60,1500);sting('bell',at('L7',P('L7')),.22)
snd('doorslam',at('L7b',.1),.10,1.4,.3,.4,hi=700);snd('creakwood',at('L7b',.2),.22,1.5,.1,.3,hi=1800);u=P('L7b');sting('glass',at('L7b',u-.3),.22);steps('L7b',u-.1,5,.18,.16);snd('whisp',at('L7b',.8),.06,2.6,.3,.4)
put(fx,rev(noise(3.4,300,2600)*np.linspace(0,1,int(3.4*SR))[:,None]**1.6,.8,.3)[:int(3.5*SR)],at('L8',.2),.16,.2,.1);tune(at('L8',.3),3.2,.05,300,1800,5);[swish(at('L8',.6+i*.75),.11) for i in range(4)]
u=min(P('L9'),1.4);[snd('lockclk',at('L9',.3+i*.18),.14,.12,.002,.03) for i in range(1,5)];[tune(at('L9',u+i*.22),.17,.08,500+200*i,900+260*i,1) for i in range(5)];hiss(at('L9',u),1.2,.04)
howl(at('L10',.0),.6,.05,700);snd('fgravel',at('L10',1.6),.09,4,.6,.4);snd('dogs',at('L10',.8),.05,3.5,.2,.6,hi=1100,pan=.5)
sting('bell',at('L11',P('L11')),.16);step(at('L11',3.4),.16);slith(at('L12'),D('L12'),.20);mouths(at('L12'),D('L12'),.16,6);climb('breath',at('L12',.8),2.3,.2)
# ---------- SC12 ----------
mouths(at('O1'),D('O1'),.15,6);snd('underwater',at('O1'),.18,D('O1'),.1,.3);sub('O1','O1',.10,52)
[knock(at('O1b',x-.02),.42,1) for x in(1.0,1.4,1.8)];[put(fx,filt(clunk(),None,300),at('O1c',.1+i*.16),.26) for i in range(3)];sting('drum',at('O1c',.62),.32);slith(at('O2',.05),2.4,.30);[beep(at('O2',.5+i*.5),.04,1700,.02) for i in range(4)]
[put(fx,noise(.24,400,2600)*np.hanning(int(.24*SR))[:,None],at('O3',.05+i*.27),.13,pan=.2*(-1)**i) for i in range(7)];climb('roll',at('O3',1.2),D('O3')+max(.7,P('O4')-.05)-1.25,.24)
u=max(.7,P('O4')-.05)
for i,o in enumerate((u,u+.4)):snd('glass',at('O4',o),.5,1.8,.001,.3,pan=-.2+.4*i);sting(('crack','drum')[i],at('O4',o),.46);put(fx,filt(clunk(),None,900),at('O4',o),.5)
dr(at('O4',u+.4),end('O7')-at('O4',u+.4)-.1,.46,150);pulse(at('O4',u+.4),end('O7')-at('O4',u+.4)-.1,51.9,.12,150);snd('whoosh',at('O5',.15),.22,1.1);[swish(at('O5',.3+i*.42),.10) for i in range(5)];step(at('O5',1.75),.2,100,1500)
tin_(at('O6',.98),.65,225);snd('impact',at('O6',.98),.3,.9);snd('monster',at('O6',1.0),.30,1.7,.01,.2,hi=520);howl(at('O6',.0),.98,.14,760,1.25)
snd('whoosh',at('O7',.55),.24,.5);snd('bodyfall',at('O7',1.2),.4);rod_(at('O7',.9),.5,170);snd('impact',at('O7',.92),.36,1.2);[rod_(at('O7',1.5+i*.24),.2,210+30*i,.5*(-1)**i) for i in range(5)];snd('monster',at('O7',.1),.22,2.5,.05,.2,hi=480)
u=P('O8');slith(at('O8',u),D('O8')-u,.2);[put(fx,np.sin(2*np.pi*58*T(.3))*np.exp(-T(.3)*12),at('O8',.4+i*.476),.35) for i in range(5)];sting('strings',at('O8',u),.10)
heart(at('O9'),cl('O9','O10')-.3,.28,72);put(fx,noise(.4,2200,7000),at('O9',2.35),.05,.05,.1);snd('cry',at('O10',.2),.06,2.2,.2,.5,hi=2400)
u=min(D('O11')-.35,P('O11')+.75);heart(at('O11'),u-.1,.42,58);snd('lockclk',at('O11',u-.04),.42,.22,.002,.04);put(fx,filt(clunk(),None,900),at('O11',u),.4,.001,.2)
# ---------- SC13 เงียบสนิทจริง: ไม่มีเสียงพื้น มีแค่เสียงเล็กๆ ที่อาจทำให้ตาย ----------
rod_(at('P3',1.3),.030,240,-.5);drop(at('P4c',1.7),.05,1200)
[put(fx,sin(2900+260*i,.12)*np.exp(-T(.12)*40),at('P5',.5+i*.62),.030,.001,.03) for i in range(4)];put(fx,noise(.07,300,1800),at('P6',.52),.16,.002,.04);[drop(at('P6',1.1+i*.5),.09,620) for i in range(3)]
rod_(at('P7',.62),.12,150);snd('chains',at('P7',.7),.26,1.6,.02,.3);[step(at('P7',.95+i*.07),.26,60,700,.4*(-1)**i) for i in range(9)];tin_(at('P7',1.45),.55,235);tin_(at('P7',1.85),.25,250);tin_(at('P7',2.1),.12,262);sting('sub',at('P7',1.43),.5)
mouths(at('P8',.1),4.2,.07,6);snd('crowd',at('P8',.3),.07,4,.8,1,lo=300,hi=2600);corn(at('P8',1.8),2.7,.05)
# ---------- SC14 ----------
def birds_(t,v,n=5):
    for i in range(n):q=T(.11+.05*rng.rand());f=2500+900*rng.rand();put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.18*np.sin(2*np.pi*(9+6*rng.rand())*q)))/SR)*np.hanning(len(q)),t+rng.rand()*3.2,v,pan=rng.rand()*1.4-.7)
for n in('Q1','Q2','Q3','Q5','Q7','Q8b','Q8c'):birds_(at(n),.028)
snd('breath',at('Q2',.8),.06,2.2,.3,.6,hi=2500);snd('cry',at('Q3',1.6),.045,2.6,.4,.7,hi=2200);step(at('Q4',1.75),.12,60,500);put(fx,noise(1.5,300,1900)*np.hanning(int(1.5*SR))[:,None],at('Q5',.4),.07);snd('book',at('Q7',.1),.10,1.1)
[drop(at('Q8b',.4+i*.23),.06,700+30*i,-.3) for i in range(8)];tin_(at('Q8b',2.6),.10,270);snd('sail',at('Q8c'),.05,2.8,.4,.6)
# ---------- SC15 ----------
gen(at('T1'),D('T1')+D('T2')+D('T3'),.06,1.2);[beep(at('T1',.3+i*.7),.03,520,.12) for i in range(4)];hiss(at('T3',.1),D('T3')-.2,.02);howl(at('T3',P('T3')-.3),.5,.03,1250)
put(fx,filt(clunk(),None,700),at('T4',.68),.42);n_=T(1.2);put(fx,filt(np.sin(2*np.pi*np.cumsum(60*(1-.75*n_/1.2))/SR)*np.exp(-n_*2.2),30,300),at('T4',.68),.4)
snd('rain',at('T5'),.10,D('T5'),.1,.2,hi=4000);[put(fx,filt(np.sign(sin(165,.32))*.6+.3*noise(.32,200,900)[:,0],80,1100),at('T5',.32+i*.55),.13,.01,.05) for i in range(2)]
heart(at('T6',.5),.9,.4,60);snd('rain',at('T6b'),.13,D('T6b'),.05,.3);steps('T6b',P('T6b')+.2,4,.42,.12,60,1600)
u=P('T7');[tin_(at('T7',u+i*.13),.10+.012*i,320,.2*(-1)**i) for i in range(10)];hiss(at('T7',u),D('T7')-u,.05);beep(at('T7',u),.06,990,.12);snd('creakwood',at('T8',.05),.09,.8,.02,.2,lo=500);hiss(at('T8'),D('T8'),.026)
rumble(at('T9'),D('T9'),.10);howl(at('T9',P('T9')),1.6,.03,392,1.5);[rod_(at('T10',.75+i*.1),.05,900) for i in range(2)];truck(at('T10',.95),1.75,.24);rumble(at('T10',.75),2,.18);truck(at('T11',.02),1.5,.34);rumble(at('T11'),1.55,.30);climb('roll',at('T11',.3),1.25,.24);sting('sub',at('T11',1.6),.5);hiss(at('T11',1.75),2.6,.030);tune(at('T11',2.2),1.4,.03)
# ---------- ดนตรี (แต่งเอง) ----------
for a,b,f,v,*q in [('A1','A4',46.2,.13,1,.2),('B1','B3',49,.12,.05,.8),('B3b','B3b',65.4,.05),('B4','B6',43.7,.14),('B7','B8',46.2,.14),('C1','C2',55,.08),('C3','C5',65.4,.07),('C6','C6',41.2,.17,.05,.1),('C7','C8b',55,.07),('C9','C11',43.7,.15),('D1','D5',49,.09),('D6','D7b',41.2,.17,.2,.4),('D8','D11',46.2,.12),('E1','E2',46.2,.11),('E4','E5',43.7,.14),('E5b','E5d',49,.14),('E6','E8',41.2,.16),('E10','E10',38.9,.2,.2,.1),
  ('F1','F2',46.2,.12),('F3','F4',41.2,.17),('F5','F9',49,.11),('F10','F11',43.7,.15,.4,.1),('F13','G2',41.2,.18,.6,.2),('G3','G3',38.9,.22,.05,.2),('G5','G9',43.7,.14),('G10','H1',41.2,.18,.05,.3),('H7','H7f',46.2,.10),('H8','H10',55,.07),('H11','H12',43.7,.13),('J1','J2b',43.7,.15),('J3','J5',58.3,.08),('J7','J8b',49,.10),('K1','K1',46.2,.13),('K4b','K4e',38.9,.16,.1,.5),('K4f','K4h',41.2,.2,.3,.2),('K5','K7',46.2,.13),('K8','K10',43.7,.17),
  ('L1','L4',46.2,.13),('L5','L6',38.9,.18,.1),('L7','L7b',43.7,.17),('L8','L8',49,.15),('L9','L11',41.2,.15),('L12','O2',38.9,.2,.3,.3),('O3','O3',46.2,.15),('O8','O8b',41.2,.18),('O9','O11',49,.11,.5,.02),('T4','T6b',46.2,.11),('T7','T8',43.7,.15),('T9','T10',41.2,.17),('T11','T11',49,.18,.1,2)]:pad(a,b,f,v,*(q or (.8,.7)))
for n,o,f in [('A1',.6,220),('A3',.3,207.7),('B1',2.4,196),('B3',1.8,220),('B3b',.3,261.6),('B3b',1.4,329.6),('B8',.3,185),('C3',.4,261.6),('C4',.5,329.6),('C5',.3,392),('C5',1.6,523.3),('C5',2.4,493.9),('C7',.5,329.6),('C8b',2.8,185),('D1',.4,220),('D4',.4,207.7),('E2',1.0,174.6),('E5b',.4,220),('E5b',2.0,261.6),('E5c',.3,196),('E7',.4,174.6),
  ('F5',.4,220),('F5',1.8,261.6),('F5',3.2,329.6),('F5',4.6,311.1),('F6',.4,293.7),('F8',.5,261.6),('F8',1.9,246.9),('F9',.4,220),('F9',1.7,329.6),('F9',3.0,293.7),('H7e',.4,261.6),('H7e',1.7,329.6),('H7e',3.0,392),('H7f',.4,349.2),('H7f',1.8,329.6),('H9',1.4,392),('H12',.6,174.6),('J2b',.5,220),('J3',.4,261.6),('J4',.4,329.6),('J4',1.7,392),('J4',3.0,440),('J5',.4,392),('K7',.4,220),('K7',1.5,196),
  ('L7',.4,207.7),('L7',2.0,174.6),('L11',.4,196),('L11',1.6,174.6),('L11',2.9,155.6),('O9',.4,220),('O9',1.8,261.6),('O10',.4,329.6),('O10',1.5,311.1),('O11',.3,261.6),('O11',1.3,246.9),
  ('T2',.5,329.6),('T3',.4,293.7),('T3',2.0,261.6),('T4',.9,220),('T5',2.0,207.7),('T6',.4,196),('T8',.4,261.6),('T8',2.0,233.1),('T9',.4,207.7),('T9',2.0,277.2),('T11',2.0,220),('T11',3.0,207.7)]:piano(at(n,o),f,.10)
# ทำนองลาพี่ชัย: เปียโนเดี่ยวกับเสียงร้องประสานเบา
q0=at('P8',.4);choir(q0,D('P8')+D('Q1')*.6,(220,277.2,329.6,440),.16,1.6,1.6)
for i,(o,f) in enumerate([(0,440),(1.1,554.4),(2.2,659.3),(3.2,587.3),(4.3,554.4),(5.6,440),(6.9,493.9),(8.1,554.4),(9.4,440),(10.6,370),(12.0,415.3),(13.3,440),(14.9,554.4),(16.2,659.3),(17.5,739.99),(18.8,659.3),(20.1,554.4),(21.4,493.9)]):
    t=at('P8',.6)+o
    piano(t,f,.10);piano(t+.02,(220,185,146.8,164.8)[(i//3)%4],.05) if i%3==0 else 0
for i,(a,d,fs) in enumerate([('Q2',D('Q2'),(185,220,277.2)),('Q3',D('Q3'),(146.8,220,293.7)),('Q4',D('Q4'),(164.8,207.7)),('Q5',D('Q5'),(220,277.2,329.6)),('Q7',D('Q7'),(185,277.2)),('Q8b',D('Q8b')+D('Q8c'),(146.8,220))]):choir(at(a),d+.8,fs,.075,.9,1.1)
for n,o,f in [('Q5',.6,440),('Q5',2.0,370),('Q5',3.3,329.6),('Q7',.8,440),('Q7',2.2,415.3),('Q7',3.6,370),('Q8b',.6,440),('Q8b',1.8,554.4),('Q8b',3.2,493.9),('Q8c',.4,440),('Q8c',1.7,329.6)]:piano(at(n,o),f,.095)
# คุมจุดกระแทกไม่ให้แตก
for bus,cap in((fx,.17),(mu,.16)):
    h_=480;e_=np.sqrt(np.convolve((bus[:len(bus)//h_*h_]**2).max(1).reshape(-1,h_).mean(1),np.ones(9)/9,'same'));g_=np.minimum(1,cap/np.maximum(e_,1e-6));g_=np.convolve(np.pad(g_,3,'edge'),np.ones(7)/7,'valid');bus*=np.interp(np.arange(len(bus)),np.arange(len(g_))*h_+h_/2,g_)[:,None]
