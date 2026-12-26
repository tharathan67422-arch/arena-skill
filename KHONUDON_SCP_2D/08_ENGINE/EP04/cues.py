# เสียงประกอบ EP04
D=lambda n:S[n]['d'];end=lambda n:S[n]['t']+S[n]['d']
def step(t,v=.12,lo=60,hi=900,pan=0):n=T(.16);put(fx,filt(rs.randn(len(n)),lo,hi)*np.exp(-n*32)+.8*np.sin(2*np.pi*70*n)*np.exp(-n*40),t,v,.002,.03,pan)
def steps(n,o,k,gap,v=.1,lo=60,hi=900):[step(at(n,o+i*gap),v,lo,hi,.25*(-1)**i) for i in range(k) if o+i*gap<D(n)]
def wood(t,v=.4,pan=0):put(fx,filt(clunk(),None,700),t,v,pan=pan)
def clank(t,v=.4,f=310):n=T(1.4);put(fx,sum(a*np.sin(2*np.pi*f*r*n)*np.exp(-n*q) for r,a,q in((1,1,5),(2.76,.6,7),(5.4,.4,10),(8.9,.25,15))),t,v*.5,.001,.2);put(fx,clunk(),t,v*.7)
def sizz(t,d,v=.10):put(fx,noise(d,2400,9000)*(.55+.45*np.sin(2*np.pi*13*T(d)+np.sin(2*np.pi*3*T(d))))[:,None],t,v,.05,.25)   # น้ำดำกัด
def goo(t,d=.6,v=.12,f=110):n=T(d);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(2*np.pi*6*n))*(1-.4*n/d))/SR)*np.hanning(len(n))+.3*filt(rs.randn(len(n)),200,900)*np.hanning(len(n)),t,v)
def drip_(t,v=.2,f=1150,pan=0):n=T(.16);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.1*n/.16))/SR)*np.exp(-n*26),t,v,.001,.02,pan)
def suck(t,d,v=.2):put(fx,noise(d,200,3000)*(np.linspace(0,1,int(d*SR))**2.5)[:,None],t,v,.05,.01)   # เสียงดูดเข้า
def water_(t,d,v=.12,lo=400,hi=6000):put(fx,noise(d,lo,hi),t,v,.08,.3)
def crowd_(a,b,v,**k):snd('crowd',at(a),v,cl(a,b),.3,.4,**k)
def crick(a,b,v=.012):put(fx,bugs(cl(a,b)),at(a),v,.5,.4)
def wind_(a,b,v,**k):
    d=cl(a,b);t0=at(a)
    while d>0:snd('wind',t0,v,min(d,20),.6,.6,**k);t0+=19.4;d-=19.4
def rain_(a,b,v,**k):
    d=cl(a,b);t0=at(a)
    while d>0:snd('rain',t0,v,min(d,6.6),.35,.4,**k);t0+=6.25;d-=6.25
def whis(n,v=.05):snd('whisp',at(n,.05),v,min(4.8,D(n)-.1),.3,.4,hi=4200)   # ลมใต้เสียงหน้ากาก
def boom(t,v=.5):snd('impact',t,v,None,.002,1.2)
def hitx(t,v=.3):snd('hit',t,v,None,.003,.8)
def rise(n,o,v=.2,to=None):d=(to if to is not None else D(n)-.02)-o;snd('riser',at(n,o),v,min(d,3.9),.3,.01)
def fire_(a,b,v):snd('fire',at(a),v,cl(a,b),.2,.6)
# --- พื้นบรรยากาศ ---
crick('A1','A4');wind_('B1','B8',.09);crick('B9','B12',.008);wind_('C1','C3',.08,hi=1500);crick('C4','C11',.013);crick('D1','D7',.010);sub('D8','D11',.10,41);crick('E1','E2',.012);put(fx,hum(cl('E3','E12'),43),at('E3'),.09,1,1)
wind_('F1','F9',.12);put(fx,hum(cl('F10','F14'),50),at('F10'),.08,.5,.3);crowd_('G1','G2',.10);crick('G3','G5',.010);sub('G5','G10',.12,38);sub('H1','H11',.11,40);sub('J1','J10',.16,35)
put(fx,hum(cl('K1','M4b'),50),at('K1'),.085,.6,.4);put(fx,hum(cl('M5','M11'),36),at('M5'),.12,.2,.3);sub('O1','O14',.13,36);sub('P1','P14c',.13,38);rain_('Q1','Q13',.20,hi=7000);wind_('T1','T1',.12);put(fx,hum(cl('T2','T7'),43),at('T2'),.09,.4,.4)
# --- SC01 เปิดเรื่อง ---
snd('candle',at('A1'),.06,8,.2,.5);[put(fx,filt(clunk(),1800,None),at('A1',x),.06,pan=(-.5,.4)[i%2]) for i,x in enumerate(np.arange(.2,cl('A1','A2'),.63))]
[drip_(at('A2',.05+i*.36),.10,760+40*i) for i in range(6)];hitx(at('A3',.05),.26);sizz(at('A3',.2),D('A3')-.3,.06);drip_(at('A3',1.0),.2);heart(at('A2'),cl('A2','A4'),.34,72);hitx(at('A4',.03),.2);snd('susp',at('A4',.2),.08,D('A4')-.2,.4,.2);rise('A5',.0,.22,1.05);boom(at('A5',1.02),.55);snd('ghost',at('A5',1.0),.07,1.8,.02,.4,hi=1600)
snd('underwater',at('A6'),.18,D('A6'),.1,.3);boom(at('A6',.05),.4);goo(at('A6',1.6),1.4,.2,80);drip_(at('A6',.4),.25)
# --- SC02 ---
snd('sail',at('B1'),.05,3,.4,.4);snd('crow',at('B1',.7),.10,2.5,.05,.5,pan=.5);[put(fx,filt(clunk(),None,260),at('B2',x),.26) for x in np.arange(1.7,D('B2')-.1,.21)];put(fx,hum(1.6,60),at('B2',1.7),.18,.02,.7);put(fx,sin(880,.2),at('B2',.5),.05,.01,.05)
drip_(at('B3',1.6),.2);drip_(at('B3',2.2),.16);swish(at('B4',.1),.05);snd('hit',at('B4',.5),.14,None,.01,1);snd('sail',at('B4',.2),.06,2,.2,.3);[wood(at('B6',x),.22) for x in(.1,.35)];snd('mob',at('B6',.1),.09,2.4,.1,.4,hi=1800);swish(at('B8',.1),.07)
snd('door',at('B9',.1),.16,1.2,.02,.2);steps('B9',.2,4,.36,.07);water_(at('B10',.3),1.7,.05,300,3000);[drip_(at('B10',.6+i*.37),.13,900) for i in range(4)];snd('breath',at('B10',1.95),.10,.8,.05,.2);crowd_('B11','B12',.10);put(fx,noise(.6,1800,6000),at('B12',.9),.05,.05,.05);[put(fx,filt(clunk(),2200,None),at('B12',1.0+.13*i),.10) for i in range(6)]
# --- SC03 ---
snd('fgravel',at('C1'),.12,2.7,.1,.3);put(fx,hum(D('C2'),62),at('C2'),.20,.2,.3);snd('sail',at('C2'),.05,2.5,.2,.3);swish(at('C3',.05),.05);[swish(at('C4',i*D('C4')/3),.035) for i in range(3)];water_(at('C5',.6),.8,.05);crowd_('C5','C5',.06);water_(at('C6',.9),D('C6')-1,.08,700,7000);[drip_(at('C6',1.2+i*.31),.09,1000,.3) for i in range(5)];water_(at('C8',.9),1.6,.07,900,7000)
snd('susp',at('C9',.3),.06,2.6,.6,.4);[put(fx,filt(clunk(),3000,None),at('C10',x),.16) for x in np.arange(.1,D('C10')-.1,.42)];swish(at('C11',.08),.14);hitx(at('C11',.42),.2);snd('creakwood',at('C11',.9),.14,1.4,.1,.3)
# --- SC04 นับจาน ---
water_(at('D1'),D('D1'),.03,200,1500);[clank(at('D1',.4+i*1.15),.10,520) for i in range(2)]
[put(fx,filt(clunk(),1500,None),at('D2',i*.192),.13,pan=.4*(-1)**i) for i in range(15)];[put(fx,filt(clunk(),1700,None),at('D3',.2+i*.31),.09,pan=.5*(-1)**i) for i in range(8)];hum_=0
[put(fx,filt(clunk(),1700,None),at('D4',.2+i*.37),.06,pan=.5*(-1)**i) for i in range(6)];hitx(at('D4',1.6),.12);[put(fx,filt(clunk(),1400,None),at('D5',.3+x),.2) for x in(.7,1.7,2.6)];heart(at('D5',1.0),D('D5')+D('D6')-1.2,.42,84);hitx(at('D5',at_v('D5',0)+2.1) if 0 else at('D5',2.7),.24)
sizz(at('D6'),D('D6'),.09);drip_(at('D6',.8),.2);drip_(at('D6',1.9),.2);snd('kid',at('D7',.1),.03,1,.1,.3,hi=2000);snd('creakwood',at('D8',.3),.16,2.4,.3,.4);snd('candle',at('D8'),.06,8,.3,.5);snd('torch',at('D9',1.2),.12,1.6,.1,.5);put(fx,bell(3,196,.6),at('D9',.2),.05)
hitx(at('D10',.05),.26);sizz(at('D10',.2),2.3,.08);snd('rip',at('D10',.35),.10,.7);steps('D11',.05,4,.3,.10);snd('floorcreak',at('D11',1.2),.2,1,.02,.2)
# --- SC05 ---
snd('owl2',at('E1',.4),.06,3,.3,.5,pan=-.5);snd('breath',at('E1',.5),.05,3,.4,.5);snd('floorcreak',at('E2',.7),.22,1.2,.05,.2);snd('susp2',at('E2',.6),.10,D('E2')-.6,.4,.3);heart(at('E2'),cl('E2','E4'),.34,66);whis('E3',.07);swish(at('E4',.2),.05);steps('E4',.2,5,.5,.05)
snd('creakwood',at('E5',.4),.10,3,.4,.4);hitx(at('E5',2.7),.2);whis('E6',.05);snd('floorcreak',at('E6',.05),.12,.8,.02,.2);heart(at('E6'),cl('E6','E8'),.42,88)
put(fx,sin(60,.2),at('E8',.9),.1,.01,.05);suck(at('E8',1.0),.5,.14);boom(at('E8',1.5),.5);sizz(at('E9',.1),2.5,.06);goo(at('E9',.3),1.6,.12,95);put(fx,noise(.25,300,2500),at('E10',.0),.10,.01,.05);hitx(at('E10',.02),.26);[swish(at('E11',.3+i*.8),.045) for i in range(4)];put(fx,bell(4,294,.4),at('E11',.3),.045);[drip_(at('E12',.3+i*.9),.14,880) for i in range(3)]
# --- SC06 ตลาด ---
snd('fgravel',at('F1'),.12,3.9,.2,.4);steps('F1',.1,8,.47,.05);[put(fx,filt(clunk(),900,None),at('F2',x),.10) for x in np.arange(.1,2.6,.45)];snd('creakwood',at('F2'),.10,2.6,.1,.2);put(fx,filt(clunk(),None,800),at('F3',.15),.3);snd('breath',at('F3',.2),.10,.9,.05,.2)
snd('sail',at('F4'),.18,4.4,.3,.4);snd('creakwood',at('F4',.6),.12,3.4,.3,.4);clank(at('F5',.7),.16,740);snd('screech',at('F5',.55),.04,.6,.02,.2);hitx(at('F5',.9),.16);steps('F6',.1,5,.55,.09);snd('sail',at('F6',.4),.18,1.5,.05,.3);snd('chains',at('F7',.1),.20,1.4,.05,.3);sizz(at('F7',.1),1.5,.06);hitx(at('F7',1.0),.18)
steps('F9',.2,6,.36,.12);snd('door',at('F9',.7),.2,1.2,.02,.2);snd('creakwood',at('F10',.2),.08,2,.3,.4);swish(at('F11',.3),.04);snd('susp',at('F11',.8),.10,D('F11')-.8+D('F12'),.6,.3);heart(at('F11',.8),cl('F11','F13')-1.0,.42,80);snd('breath',at('F12',.4),.10,2,.3,.3)
suck(at('F13',.1),.72,.16);boom(at('F13',.86),.6);snd('ghost',at('F13',.86),.13,2,.01,.3,hi=1800);[put(fx,filt(clunk(),900,3000),at('F14',.36+i*.045),.3,pan=(i-2)*.25) for i in range(5)];hitx(at('F14',.36),.34);goo(at('F14',.6),1.6,.2,75)
dr(at('F15'),end('F17')-at('F15')-2.2,.40,150);pulse(at('F15'),end('F17')-at('F15')-2.2,49,.11,150);steps('F15',.05,14,.19,.12);[snd('sail',at('F15',x),.2,.9,.01,.2) for x in(.3,1.2,2.0)];wood(at('F15',.6),.4,-.4);wood(at('F15',1.7),.4,.4)
[[step(at('F16',.25+i*.98),.16,50,700,p) for p in(-.6,-.2,.2,.6)] for i in range(4)];snd('monster',at('F16',.8),.05,2.8,.6,.5,hi=500);sizz(at('F17',.2),1.0,.09);put(fx,bell(3.2,392,.3),at('F17',.5),.05);snd('breath',at('F17',1.0),.12,1.9,.1,.3)
# --- SC07 ---
snd('kid',at('G1',.3),.06,2.6,.1,.4);snd('bodyfall',at('G1',1.0),.12);swish(at('G2',.2),.03);steps('G4',.1,6,.42,.06);drip_(at('G5',.4),.2,800);drip_(at('G5',1.5),.16,700);suck(at('G5',.7),1.0,.10);hitx(at('G5',1.75),.32);heart(at('G5',1.0),cl('G5','G6')-1.1,.45,92);goo(at('G6',.2),2.2,.26,70);snd('underwater',at('G6'),.18,D('G6'),.2,.3)
sizz(at('G7',.05),1.6,.13);clank(at('G7',1.95),.5,420);clank(at('G7',2.2),.2,430);sizz(at('G8'),D('G8'),.14);snd('creakwood',at('G8',.3),.12,2.2,.1,.3);[put(fx,filt(clunk(),2500,None),at('G8',1.4+i*.3),.2) for i in range(4)];drip_(at('G9',.6),.2);snd('susp2',at('G9',.8),.07,2.8,.5,.4)
[put(fx,noise(.13,1800,6000),at('G10',.15+i*.2),.06,.02,.03) for i in range(6)];put(fx,noise(.35,2200,7000),at('G10',1.8),.09,.02,.05);hitx(at('G10',2.3),.24)
# --- SC08 ---
snd('mob',at('H1'),.15,D('H1'),.1,.3,hi=2400);heart(at('H1'),cl('H1','H3'),.34,86);whis('H2',.07);snd('floorcreak',at('H2',1.2),.24,.8,.01,.2);hitx(at('H2',1.2),.24);snd('mob',at('H4'),.24,cl('H4','H5'),.1,.02);snd('bodyfall',at('H4',.75),.3);wood(at('H4',.55),.5);whis('H5',.07);dr(at('H4'),cl('H4','H5')-.05,.30,132)
n=T(2.4);put(fx,(np.sin(2*np.pi*(62+90*np.exp(-n*22))*n)*np.exp(-n*3)+.25*filt(rs.randn(len(n)),80,900)*np.exp(-n*14)),at('H6',.36),.95,.001,.5)
steps('H7',.1,5,.3,.05,200,1800);snd('susp',at('H7',.6),.08,D('H7')+D('H8')-.8,.8,.2);snd('creakwood',at('H8',.7),.34,1.5,.05,.1);hitx(at('H8',2.1),.26);heart(at('H8'),cl('H8','H10'),.40,84);drip_(at('H9',1.0),.14);drip_(at('H10',.4),.18);swish(at('H10',1.33),.10)
drip_(at('H11',.52),.5,700);boom(at('H11',.55),.4);sizz(at('H11',.55),2.0,.15);put(fx,noise(.4,300,2600),at('H11',.62),.08,.01,.1)
# --- SC09 เงียบสนิทก่อนเผย ---
drip_(at('J1',1.05),.26,820);snd('breath',at('J1',.1),.12,1,.1,.2);snd('creakwood',at('J1',1.4),.26,1.3,.1,.02);suck(at('J1',2.2),.58,.2)
boom(at('J2',.02),.85);snd('scream2',at('J2',.02),.14,1.4,.002,.5,hi=3500);snd('monster',at('J2',.05),.22,2.6,.01,.6);snd('shock',at('J2',.02),.2);snd('creakwood',at('J2',1.4),.2,2.4,.1,.2);heart(at('J2',.8),D('J2')-.8,.5,104);whis('J3',.07);sizz(at('J3',.2),4,.03)
snd('wscream',at('J4',.05),.2,2,.01,.4);snd('mob',at('J4'),.3,cl('J4','J5'),.02,.6);fire_('J4','J5',.34);snd('glass',at('J4',.1),.3);dr(at('J4'),cl('J4','J7'),.42,150);pulse(at('J4'),cl('J4','J7'),46,.11,150);steps('J4',.02,16,.15,.14);[put(fx,noise(.18,150,1600),at('J5',.25+i*.45),.22,.01,.08) for i in range(5)];water_(at('J5',1.5),1.1,.07,2500,8000)
[put(fx,filt(clunk(),700,3500),at('J6',.1+i*.17),.24*(1 if i%3 else 1.4),pan=.3*(-1)**i) for i in range(21)];snd('growl',at('J6',2.2),.2);goo(at('J7',.1),.8,.24,70);[wood(at('J7',.72+i*.05),.7,(i-1.5)*.4) for i in range(4)];sizz(at('J7',.75),1.9,.14);boom(at('J7',.72),.5)
whis('J8',.07);hitx(at('J8',.05),.2);swish(at('J9',1.12),.12);hitx(at('J9',1.4),.3);heart(at('J9'),D('J9'),.45,96);put(fx,noise(.6,200,2200),at('J10',.15),.12,.03,.1);clank(at('J10',1.75),.45,190);snd('screech',at('J10',1.1),.05,.6,.02,.1);wind_('J10','J10',.1,hi=700)
# --- SC10 ---
[clank(at('K1',.1+i*.65),.17,230) for i in range(6)];snd('breath',at('K1',.3),.10,3,.3,.4);flick_=[(.4,'K2'),(1.3,'K2'),(2.1,'K2'),(.6,'K3'),(1.8,'K3')];[put(fx,sin(120,.09)+.6*noise(.09,2000,7000)[:,0],at(n,x),.10,.002,.02) for x,n in flick_];steps('K2',.1,7,.42,.10,80,1400);steps('K4',.1,11,.45,.08,80,1400);snd('creakwood',at('K4',1.2),.10,3,.4,.4);snd('ghost',at('K4',2.5),.03,2.3,.6,.5,hi=900)
snd('book',at('K5',.1),.16,1.4);hitx(at('K5',1.9),.18);snd('chains',at('K6',.4),.06,2,.2,.4);drip_(at('K7',1.7),.3,900);snd('susp2',at('K8',.5),.09,2.5,.6,.3);boom(at('K8',.1),.28);snd('tick',at('K9'),.2,1.65,.02,.03);hitx(at('K9',1.7),.26);snd('book',at('K9',1.7),.2,1.2);heart(at('K9',2.2),end('K10')-at('K9',2.2),.42,86);swish(at('K10',.58),.12)
# --- SC11 ---
clank(at('L2',.41),.95,170);snd('doorslam',at('L2',.4),.6,None,.002,.6);boom(at('L2',.41),.5);snd('unlock',at('L2',1.5),.4,.9);snd('lockclk',at('L2',1.85),.5);[clank(at('L3',i*.85+.01),.6,175) for i in range(4) if i*.85<D('L3')];heart(at('L4'),cl('L4','L5'),.28,62);steps('L6',.1,9,.42,.12,60,1200);steps('L6',.28,9,.42,.03,60,600)
put(fx,sin(60,.5)*np.linspace(1,0,int(.5*SR)),at('L7',.0),.16);wood(at('L7',.62),.4);[goo(at('L7',.5+i*.24),.4,.14,120-7*i) for i in range(9)];suck(at('L7',1.2),1.5,.12);snd('ghost',at('L8',.05),.09,3.4,.4,.4,hi=1500);whis('L8',.07);heart(at('L7',.6),cl('L7','L8')-.8,.44,90)
# --- SC12 หนี ---
wood(at('M1',.25),.4);dr(at('M1',.5),end('M4')-at('M1',.5),.46,156);pulse(at('M1',.5),end('M4')-at('M1',.5),46.2,.13,156);steps('M1',.8,11,.17,.16,60,1400);steps('M2',.05,16,.175,.17,60,1400);snd('breath',at('M2'),.16,2.7,.05,.1);[clank(at('M2',.35+i*.5),.5-.04*i,150+9*i) for i in range(5)]
[wood(at('M3',.05+i*.21),.5,(-.5,.5,-.2,.2)[i%4]) for i in range(13)];snd('monster',at('M3',.3),.3,2.3,.05,.2);sizz(at('M3'),D('M3'),.13);sizz(at('M4'),1.4,.18);boom(at('M4',.56),.45);clank(at('M4',.6),.5,140);snd('wscream',at('M4',.58),.09,.8,.02,.3)
snd('creakwood',at('M4b'),.22,1.5,.05,.05);heart(at('M4b'),D('M4b'),.6,132);rise('M4b',.0,.26,1.48);[put(fx,noise(.12,700,3500),at('M4b',.3+i*.3),.12,.01,.04) for i in range(4)];wood(at('M4b',1.5),.9);hitx(at('M4b',1.5),.36);snd('breath',at('M4b',1.65),.16,.7,.03,.1)
put(fx,filt(clunk(),1500,None),at('M5',1.52),.4);snd('breath',at('M5',1.8),.12,1.6,.1,.3);heart(at('M5',1.4),end('M7')-at('M5',1.4),.52,74);[step(at('M6',.15+i*.56),.22,60,900,-.5+.2*i) for i in range(6)];drip_(at('M6',1.84),.45,760);sizz(at('M6',1.86),1.4,.10);snd('creakwood',at('M7',.9),.12,1.8,.3,.4);whis('M7',.08)
whis('M8',.08);heart(at('M8'),cl('M8','M11'),.36,60);snd('breath',at('M8',1.6),.10,1.8,.2,.3);put(fx,noise(1.4,500,2600),at('M10',.5),.04,.3,.3);snd('floorcreak',at('M10',1.6),.14,.9,.02,.2);goo(at('M11',.2),2.6,.10,80);whis('M11',.08);rise('M11',1.4,.14)
# --- SC13 ---
snd('bodyfall',at('O1',.95),.5);goo(at('O1',.4),1.8,.22,80);rise('O2',.0,.34);suck(at('O2',1.4),1.15,.24);heart(at('O2'),D('O2'),.5,120);boom(at('O3',.25),.75);snd('monster',at('O3',.3),.22,2.4,.02,.3);snd('mscream',at('O3',.28),.16,1.2,.01,.3,hi=2600);sizz(at('O3',.4),1.6,.12)
snd('underwater',at('O4'),.32,D('O4'),.1,.3);snd('mbox1',at('O4',.3),.07,3.6,.4,.6,hi=2600);[step(at('O5',.3+i*.6),.2,50,800) for i in range(4)];[put(fx,filt(clunk(),800,3000),at('O5',.8+i*.3),.12) for i in range(5)];whis('O5',.07);wood(at('O6',.05),.7);boom(at('O6',.05),.4);sizz(at('O6',.7),2,.16);snd('breath',at('O6',.3),.16,2.4,.05,.2);dr(at('O6'),D('O6'),.36,140)
heart(at('O7'),cl('O7','O10'),.48,82);put(fx,noise(.12,300,8000),at('O8',0),.2,.001,.1)
for i in range(3):
    put(fx,filt(sin(155,.5),None,900)*(np.sin(2*np.pi*28*T(.5))>0),at('O8',i*.95),.20,.01,.03);put(fx,filt(clunk(),900,None),at('O8',.55+i*.95),.3)
[snd('icecrack',at('O9',.35+i*.75),.32,.6,.002,.2) for i in range(4)];snd('icecrack',at('O10',.2),.24,1.4,.002,.4);goo(at('O10',.4),1.4,.16,100);rise('O11',.0,.24,.95);snd('rip',at('O11',.72),.4,.9);boom(at('O11',.95),.65);snd('monster',at('O11',.95),.26,1.6,.01,.4)
dr(at('O12'),cl('O12','O13'),.46,156);pulse(at('O12'),cl('O12','O13'),46.2,.13,156);steps('O12',.02,16,.17,.16,60,1400);goo(at('O12',.2),2.4,.26,62);snd('monster',at('O12',.8),.2,1.9,.2,.2);clank(at('O13',.05),.6,175);hitx(at('O13',.55),.2);snd('unlock',at('O14',.02),.4,.7);clank(at('O14',.5),.5,170);wood(at('O14',1.45),.6)
# --- SC14 ---
clank(at('P1',.24),.8,120);boom(at('P1',.6),.7);snd('monster',at('P1',.5),.36,2.4,.03,.3);goo(at('P1',.2),1.8,.3,55);snd('mob',at('P1',.5),.16,2.3,.1,.3);dr(at('P1'),cl('P1','P5'),.46,150);pulse(at('P1'),cl('P1','P5'),46.2,.13,150)
swish(at('P2',.6),.16);clank(at('P2',.98),1.0,210);boom(at('P2',.98),.4);[clank(at('P2',1.3+i*.28),.35,215) for i in range(5)];sizz(at('P3'),D('P3'),.22);snd('screech',at('P3',.4),.10,1,.02,.2);boom(at('P3',.6),.5);snd('growl',at('P3',.7),.3)
wood(at('P4',.5),.6);wood(at('P4',.7),1.0);[wood(at('P4',1.0+i*.185),.45,.4*(-1)**i) for i in range(9)];snd('icecrack',at('P5',.0),.4,.9,.002,.2);suck(at('P5',.1),.6,.2);boom(at('P5',.76),.7);snd('monster',at('P5',.76),.3,1.7,.01,.2);snd('bodyfall',at('P5',1.05),.6);wood(at('P5',1.05),1);snd('pain',at('P5',1.06),.16)
heart(at('P5b'),cl('P5b','P6'),.55,118);steps('P5b',.1,10,.26,.05,250,2600);sizz(at('P5b'),D('P5b'),.14);snd('kid',at('P5b',.3),.05,2,.1,.3);rise('P5b',.3,.2);whis('P6',.07);goo(at('P6',.8),2.4,.13,90);heart(at('P7'),D('P7'),.30,64)
[put(fx,noise(.16,500,3000),at('P8',.1+i*.17),.10,.01,.05) for i in range(5)];boom(at('P8',1.28),.55);snd('scream',at('P8',1.3),.2,1.4,.01,.3);snd('icecrack',at('P8',1.3),.4,1.3,.002,.2);swish(at('P9',.1),.08);[drip_(at('P9',1.6+i*.5),.16,1000) for i in range(2)];[snd('breath',at('P10',i*D('P10')/4),.09,.7,.05,.15) for i in range(4)];water_(at('P11',.6),.6,.04)
snd('creakwood',at('P12',.1),.2,1.6,.1,.3);water_(at('P12',.5),4.3,.10,150,1300);snd('underwater',at('P12',.4),.3,4.4,.4,.2);[drip_(at('P12',2.3+i*.31),.14,600+70*(i%4),.5*(-1)**i) for i in range(8)];suck(at('P12',4.0),.98,.26)
boom(at('P13',.02),.9);snd('seawaves',at('P13'),.4,1.6,.005,.4);water_(at('P13'),1.4,.3,200,7000);snd('monster',at('P13',.1),.26,1.4,.01,.3);snd('scream2',at('P13',.15),.10,1.2,.02,.3);wood(at('P13',1.7),.9);clank(at('P13',1.7),.2,900)
boom(at('P14',.33),.8);wood(at('P14',.33),1);[wood(at('P14',.5+i*.12),.4,.5*(-1)**i) for i in range(12)];snd('mob',at('P14',.4),.14,2.5,.1,.1);heart(at('P14'),end('P14c')-at('P14')-1.25,.55,138)
[wood(at('P14b',x),.9) for x in(.3,.62,.95)];boom(at('P14b',.95),.5);snd('monster',at('P14b',.8),.34,1.8,.05,.1);snd('creakwood',at('P14b',.9),.25,1.6,.05,.05);put(fx,noise(1.5,120,900),at('P14b',1.0),.16,.1,.05);rise('P14b',.2,.32);snd('monster',at('P14c',.0),.34,1.2,.02,.05);[wood(at('P14c',.08+i*.19),.5,.4*(-1)**i) for i in range(4)];suck(at('P14c',.35),.86,.3)
boom(at('P14c',1.4),1.0);wood(at('P14c',1.4),1.1);n=T(1.1);put(fx,np.sin(2*np.pi*(46+60*np.exp(-n*18))*n)*np.exp(-n*4),at('P14c',1.4),.8,.001,.2)
[swish(at('P15',.25+i*.5),.05) for i in range(4)];[wood(at('P15',.3+i*.9),.22*(.6**i)) for i in range(4)];put(fx,bell(5.5,196,.7),at('P15',.4),.10);snd('breath',at('P16',1.2),.09,1.6,.3,.4)
# --- SC15 ---
snd('thunder',at('Q1',.05),.22,4,.1,1);crowd_('Q1','Q2',.16);snd('kid',at('Q1',.8),.08,2.2,.1,.3);snd('kid',at('Q2',.3),.10,2.4,.1,.3);[clank(at('Q1',.3+i*.41),.09,600+90*(i%3)) for i in range(6)];water_(at('Q3',.5),.4,.03);snd('susp',at('Q4',1.7),.09,D('Q4')-1.7+D('Q5'),.8,.4);hitx(at('Q4',2.0),.16)
put(fx,noise(.9,900,4200),at('Q6',.0),.14,.01,.2);put(fx,noise(D('Q6'),1100,3600),at('Q6'),.022,.1,.2);[put(fx,sin(1046,.09),at('Q6',x),.10,.004,.02) for x in(.2,.36,D('Q6')-.25)];put(fx,hum(cl('Q7','Q9'),41),at('Q7'),.26,.4,.2);crowd_('Q7','Q8',.12);snd('riser',at('Q8',.2),.14,D('Q8')-.25,.4,.02);hitx(at('Q9',.05),.24);snd('creakwood',at('Q9',.4),.12,2.6,.1,.3);[put(fx,noise(.3,300,1800),at('Q9',.3+i*1.05),.05,.05,.1) for i in range(3)]
clank(at('Q10',.02),.6,130);snd('doorslam',at('Q10',.02),.4);put(fx,hum(cl('Q10','Q11'),46)*np.linspace(1,.25,int(cl('Q10','Q11')*SR)),at('Q10'),.34,.1,.5);snd('kid',at('Q10',.4),.05,1.2,.1,.3,hi=1500);steps('Q11',.02,9,.19,.16,100,2500);snd('bodyfall',at('Q11',1.7),.4);water_(at('Q11',1.7),.4,.12);heart(at('Q11'),D('Q11'),.4,120);snd('thunder',at('Q12',1.5),.18,3,.3,1);wind_('Q13','Q13',.12)
# --- SC16 ---
snd('creakwood',at('T1',.2),.2,2.6,.1,.3);clank(at('T1',1.5),.12,300);[drip_(at('T1',.4+i*.7),.12,900) for i in range(4)];steps('T2',.1,6,.5,.09);goo(at('T2',2.4),.5,.07,220);snd('book',at('T3',.35),.2,1.4);hitx(at('T3',2.4),.24);put(fx,noise(.5,1800,6000),at('T3',2.4),.05,.02,.05);[goo(at('T4',.1+i*.25),.22,.10,240+20*(i%3)) for i in range(9)]
[drip_(at('T5',i*D('T5')/27),.10,700+16*i) for i in range(24)];boom(at('T5',D('T5')*23/27),.4);heart(at('T5',2.6),end('T6')-at('T5',2.6),.42,78);sizz(at('T6',.4),2.4,.10);snd('creakwood',at('T6',.3),.16,2.4,.2,.2);whis('T7',.09);suck(at('T7',2.5),1.05,.2);boom(at('T8',.02),.5);put(fx,noise(5.4,900,3400)*(.4+.6*(np.sin(2*np.pi*.9*T(5.4))>0))[:,None],at('T8',.3),.018,.3,.6);[put(fx,sin(853,.3),at('T8',1+i*1.3),.035,.02,.05) for i in range(3)]
# --- ดนตรี (แต่งเอง) ---
for a,b,f,v,*q in [('A1','A4',46.2,.12,1,.2),('A5','A5',41.2,.22,.3,.3),('A6','A6',49,.24,.05,.8),('B1','B4',55,.08),('B9','B12',65.4,.055),('C1','C3',58.3,.07),('C9','C11',46.2,.12),('D4','D6',46.2,.14),('D8','D11',43.7,.13),('E2','E4',43.7,.13),('E5','E9',41.2,.17),('E10','E12',49,.09),('F4','F9',46.2,.12),('F10','F14',41.2,.17,.6,.2),('G5','G6',43.7,.16),('G7','G10',49,.12),('H1','H5',43.7,.15),('H7','H11',41.2,.16),('J2','J3',41.2,.24,.02,.6),('J6','J8',43.7,.18),('J9','J10',49,.14),('K1','K4',43.7,.12),('K5','K10',46.2,.12),('L1','L3',41.2,.17,.1),('L4','L6',49,.10),('L7','L8',38.9,.2),('M3','M4b',41.2,.18,.1,.2),('M7','M11',38.9,.15),('O1','O3',41.2,.2),('O4','O4',58.3,.12,.3,.4),('O5','O7',41.2,.17),('O9','O10',49,.15),('P1','P5b',41.2,.18,.2,.3),('P6','P8',43.7,.16),('P9','P11',55,.10),('P12','P12',65.4,.16,.6,.02),('P14','P14c',41.2,.2,.1,.02),('Q1','Q3',65.4,.06),('Q4','Q6',46.2,.13),('Q8','Q11',43.7,.17),('Q12','Q13',49,.13),('T1','T4',46.2,.09),('T5','T7',41.2,.17),('T8','T8',49,.18,.1,2)]:pad(a,b,f,v,*(q or (.8,.7)))
for n,o,f in [('A3',.3,220),('A4',.8,207.7),('A6',.5,261.6),('A6',1.9,246.9),('B4',.6,196),('B9',.5,261.6),('B9',1.6,329.6),('B10',1.0,392),('C3',.4,220),('C7',.3,261.6),('C8',1.2,329.6),('C8',2.2,392),('D6',.3,185),('D10',.3,174.6),('E9',.4,196),('E11',.5,261.6),('E11',2.2,311.1),('F10',.5,220),('F17',.8,329.6),('G1',.5,392),('G2',.6,329.6),('G3',.4,440),('G10',2.3,174.6),('H9',.4,196),('K5',.6,207.7),('K10',1.0,185),('L4',.4,220),('L5',.5,207.7),('L5',2.2,174.6),('L6',1.2,164.8),('M9',.4,220),('M10',.6,207.7),('O4',.5,392),('O4',1.8,349.2),('O7',1.7,220),('O9',.5,196),('O10',.4,261.6),('O10',1.6,329.6),('O10',2.8,392),('O14',1.5,329.6),('O14',2.2,392),('P7',.3,220),('P7',1.8,261.6),('P10',.3,196),('P11',.4,329.6),('P11',1.6,392),('P12',.6,261.6),('P12',1.5,329.6),('P12',2.4,392),('P12',3.3,523.3),('P15',.4,261.6),('P15',1.4,329.6),('P15',2.4,392),('P16',.3,523.3),('Q1',.4,523.3),('Q1',1.4,659.3),('Q2',.5,587.3),('Q2',1.6,523.3),('Q3',.5,392),('Q3',1.8,329.6),('Q12',.4,207.7),('Q13',.5,196),('Q13',2.2,261.6),('T3',2.5,207.7),('T8',.3,261.6),('T8',2.0,233.1)]:piano(at(n,o),f,.10)
[put(mu,bell(6,130.8,.5),at('P16',.2),.12)]
# คุมจุดกระแทกไม่ให้แตก: จำกัดพลังเฉลี่ยของเสียงประกอบ เหลือหัวเสียงคมไว้
for bus,cap in((fx,.20),(mu,.16)):
    h_=480;e_=np.sqrt(np.convolve((bus[:len(bus)//h_*h_]**2).max(1).reshape(-1,h_).mean(1),np.ones(9)/9,'same'));g_=np.minimum(1,cap/np.maximum(e_,1e-6));g_=np.convolve(np.pad(g_,3,'edge'),np.ones(7)/7,'valid');bus*=np.interp(np.arange(len(bus)),np.arange(len(g_))*h_+h_/2,g_)[:,None]
