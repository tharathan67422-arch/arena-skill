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

from script import S as SR_
IDS=[x[0] for x in SR_];IX={n:i for i,n in enumerate(IDS)}
R_=lambda a,b:IDS[IX[a]:IX[b]+1]
end=lambda n:at(n)+D(n)
def runs(L):  # รวมช็อตที่ติดกันเป็นช่วงเดียว
    L=sorted(set(L),key=IX.get);o=[]
    for n in L:
        if o and IX[n]==IX[o[-1][1]]+1:o[-1][1]=n
        else:o.append([n,n])
    return [(at(a),end(b)-at(a)) for a,b in o]
# --- บรรยากาศประจำมิติ ---
dimA=['A1','A2','A3','C1','C2','C2a','C2b','C2c','C2d','C3','C8a','C8b','C8c','C8d','C8e','C9','J1','J8','D1','D2','D3','D4','D7','D8','D9']+[n for n in IDS if n[0] in'EL' and n not in('E5c','E5d')]+['M1','M2','M3','M5','M5a','M5b','M5c','M5d','O13','H10','I1','I2','I2a','I2b','I8a','I8b','I8c','I9']
dimB=['C4','C5','C6','J2','J3','J4','J5','J6','J7','E5c','E5d','M7','M8','H2','H3']
dimC=['C7','K9','K10','K11','K12','M4','H4','H4a','H4b','H4c','H5','H6','H7']
dimDD=['B1a','B2','B3','B3a','B3b','B3c','B3d','B4','B5','B5a','B5b','O14','O15','H1','H8','H11']
dimM=['F1','F2','F3','F4','F5','F6','F7','F8','F9','F10','F11','F12','G1','G2','G4','G5','G6','G7']
dimZ=['M9','O1','O2','O4','O4a','O5','O6','O7','O8','O9','O10','O11','O12']
dimO=['I2c','I2d','I2e','I2f','I2g','I2h','I3','I4','I5','I6','I7','I8']
for t,d in runs(dimA):put(fx,sin(100,d)*.6+sin(200,d)*.25+sin(400,d)*.06,t,.022,.08,.08);put(fx,noise(d,200,1400),t,.012,.1,.1)
for t,d in runs(dimB):put(fx,loop('wind',d,80,1100),t,.17,.06,.08);put(fx,noise(d,40,300),t,.05,.06,.08);[snd('drip',t+x,.10,1.2,.01,.5,pan=(-.5,.5)[int(x)%2]) for x in np.arange(.4,d-.6,1.7)]
for t,d in runs(dimC):put(fx,hum(d,41),t,.17,.04,.06);put(fx,sin(82,d)*(.6+.4*np.sin(2*np.pi*.9*T(d)))[:,None] if sin(82,d).ndim>1 else sin(82,d)*(.6+.4*np.sin(2*np.pi*.9*T(d))),t,.06,.05,.05)
for t,d in runs(dimDD):put(fx,noise(d,120,900),t,.03,.1,.1);put(fx,sin(50,d)*.7+sin(150,d)*.3,t,.03,.1,.1)
for t,d in runs(dimM):put(fx,noise(d,80,600),t,.022,.1,.1);put(fx,sin(120,d)*.5+sin(60,d)*.5,t,.03,.1,.1)
for t,d in runs(dimZ):put(fx,noise(d,60,420),t,.03,.2,.2);put(fx,hum(d,49),t,.05,.2,.2)
for t,d in runs(dimO):put(fx,noise(d,60,500),t,.018,.2,.2);[put(fx,filt(clunk(),700,None),t+x,.045,pan=.3) for x in np.arange(.3,d-.2,1.0)]
zap=lambda t,v=.14:put(fx,noise(.09,900,7000)*np.exp(-T(.09)*22)[:,None],t,v)
def flick(t,n=4,v=.13):
    for i in range(n):zap(t+i*.07,v*(1-.12*i))
    put(fx,filt(clunk(),None,500),t,.25)
def steps(a,o,n,gap,v=.10,lo=70,hi=1100):
    for i in range(n):step(at(a,o+i*gap),v*(1 if i%2 else .85),lo,hi)
def run_(a,b,v=.12,gap=.23):
    x=at(a);e=end(b);i=0
    while x<e-.1:step(x,v,60,1500);x+=gap;i+=1
def cane(t,v=.5):put(fx,filt(clunk(),None,900),t,v);put(fx,filt(clunk(),900,None),t+.004,v*.35)
def goo(t,d=.5,v=.12,f=180):
    n=T(d);put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.8*np.sin(2*np.pi*3.2*n))*(1+n/d))/SR)*np.hanning(len(n)),t,v)
def happy(t,v=.10):
    for i,f in enumerate((620,830,980)):n=T(.13);put(fx,np.sin(2*np.pi*np.cumsum(f+260*n/.13)/SR)*np.hanning(len(n)),t+i*.12,v)
def beep(t,f=1000,v=.05,d=.08):put(fx,sin(f,d),t,v,.004,.02)
# --- SC01 ---
sub('A1','A5',.09,38,.1,.05);tone('A1','A1',.010);snd('creakwood',at('A2',.2),.08,1.8,.1,.3);snd('riser',at('A3',.1),.16,2.6,.3,.05);0
put(fx,noise(2.0,180,1500)*np.linspace(.3,1,int(2*SR))[:,None],at('A3'),.05,.2,.02);snd('hit',at('A3',2.0),.3,None,.003,.8);snd('breath',at('A4',.2),.12,2.4,.2,.4);snd('riser',at('A4a',.1),.2,D('A4a')-.12,.3,.01)
snd('impact',at('A5',.02),.55,None,.002,1.4)
for x in(.8,1.45,2.15):flick(at('A5',x),4,.16)
# --- SC02 ---
snd('rain',at('B1'),.22,D('B1')+.3,.3,.3,hi=5000);snd('thunder',at('B1',.2),.16,3.4,.02,.8);snd('rain',at('B1a'),.09,D('B1a')+D('B1b'),.1,.3,hi=1800)
put(fx,noise(1.6,1500,5000),at('B1a',.2),.03,.02,.1);[put(fx,filt(clunk(),700,None),at('B1a',x),.12) for x in(.25,.45,.68,.95,1.3,1.75)];steps('B1b',.1,6,.5,.09)
def keys_(a,o,n):
    for i in range(n):put(fx,filt(clunk(),900,None),at(a,o+i*.13+.03*(i%3)),.10,pan=.2*(-1)**i)
keys_('B3',.1,11)
for i in range(8):beep(at('B3',.4+i*.11),600+i*70,.03,.05)
snd('hit',at('B3',1.75),.12,None,.005,.8);beep(at('B3',1.75),320,.07,.4);flick(at('B3a',.1),2,.05);sub('B3a','B4',.10,37,.8,.2);snd('susp',at('B3b',.3),.10,3.2,.6,.4);swish(at('B3c',.12),.12);snd('hit',at('B3d',.03),.34,None,.003,.9);flick(at('B3d',.05),4,.12);snd('ghost',at('B3d',.1),.08,1.6,.05,.1);keys_('B4',.1,3);put(fx,clunk(),at('B4',2.33),.4);put(fx,sin(1200,.3)*np.exp(-T(.3)*12) if sin(1200,.3).ndim==1 else sin(1200,.3)*np.exp(-T(.3)*12)[:,None],at('B4',2.35),.06)
heart(at('B5',.6),2.2,.3,88)
for i in range(10):snd('door',at('B5a',.25+i*.28),.09+.012*i,.7,.005,.2,pan=.7*(-1)**i)
snd('riser',at('B5a',.4),.14,D('B5a')-.42,.4,.01);run_('B5b','B5b',.13);snd('doorslam',at('B5b',1.75),.35,None,.003,.4)
steps('B6',0,4,.38,.10);put(fx,noise(.9,150,1200),at('B6',1.7),.05,.05,.1);snd('hit',at('B6',2.58),.25,None,.003,.5)
d=at('B7')-at('B6',2.6);put(fx,hum(d,52),at('B6',2.6),.14,.2,.2);put(fx,noise(d,80,500),at('B6',2.6),.05,.3,.2);snd('susp',at('B6a',1.4),.10,3.4,.5,.4);snd('ghost',at('B6a',2.8),.06,1.8,.6,.3,hi=1500)
for x in(.7,1.5,2.2):flick(at('B6b',x),2,.07)
snd('wind',at('B6c'),.25,D('B6c'),.1,.1);snd('chains',at('B6c',.2),.10,2,.2,.3);snd('hit',at('B7',.05),.25,None,.003,.6);beep(at('B7',.72),880,.10,.5);sub('B7','B7',.12,35)
# --- SC03 ---
beep(at('C1',.12),1320,.06,.25);beep(at('C1',.4),990,.06,.4);put(fx,noise(1.1,150,1400),at('C1',.25),.05,.05,.2)
steps('C2',.1,8,.42,.12)
def ring(t,d,v=.10):
    n=T(d);put(fx,(np.sin(2*np.pi*1180*n)+np.sin(2*np.pi*1480*n))*.5*(np.sin(2*np.pi*22*n)>0),t,v,.004,.03)
for x in(.05,.9,1.75,2.6):
    if x<D('C2a')-.2:ring(at('C2a',x),min(.6,D('C2a')-x))
put(fx,clunk(),at('C2b',.32),.35);snd('breath',at('C2c',.3),.22,min(3.2,D('C2c')-.3),.3,.3,lo=250,hi=3200);snd('ghost',at('C2d',.2),.07,2.2,.4,.3,hi=1800);sub('C2c','C2d',.14,34)
for i in range(4):flick(at('C3',1.15+i*.18),2,.12)
snd('impact',at('C4',.02),.42,None,.003,1);snd('creakwood',at('C4',.8),.14,2,.2,.4);snd('riser',at('C5',.0),.12,1.2,.05,.1);snd('hit',at('C5',.03),.3,None,.003,.6);heart(at('C5'),4,.32,100)
put(fx,noise(2,300,2400)*np.linspace(.2,1,int(2*SR))[:,None],at('C6'),.06,.1,.02);[put(fx,filt(clunk(),1200,None),at('C6',x),.09) for x in np.arange(.1,2,.17)];snd('hit',at('C6',2.0),.28,None,.003,.6)
for i in range(3):flick(at('C7',.35+i*.18),2,.12)
snd('impact',at('C7',.95),.46,None,.003,1);snd('monster',at('C7',1.1),.08,1.6,.4,.4,hi=500)
for x in(1.05,2.1,3.1):flick(at('C8',x),3,.10)
steps('C8a',0,9,.43,.10);put(fx,noise(.8,1500,5000),at('C8b',.7),.05,.05,.05);snd('susp2',at('C8c',.9),.10,D('C8c')-.9,.6,.3);snd('hit',at('C8c',1.6),.2,None,.01,1)
[put(fx,filt(clunk(),800,None),at('C8e',x),.16,pan=(-.4,0,.5)[i%3]) for i,x in enumerate(np.arange(.05,D('C8e')-.05,.31))];steps('C9',.1,9,.33,.08)
# --- SC04 กระจก ---
steps('J1',0,8,.44,.10);steps('J1',.18,8,.44,.035,60,500);snd('ghost',at('J2',1.6),.05,1.4,.3,.3,hi=1300);flick(at('J3',.7),4,.14);snd('hit',at('J3',1.0),.34,None,.003,1);snd('susp',at('J3',1.1),.09,2.6,.4,.6);heart(at('J4'),end('J6')-at('J4'),.26,76)
put(fx,filt(clunk(),None,700),at('J6',.6),.35);snd('riser',at('J7',.2),.22,1.55,.3,.01);flick(at('J7',1.75),4,.14);snd('impact',at('J7',1.78),.45,None,.002,.8);snd('ghost',at('J7',1.5),.12,1.3,.05,.3);sub('J7','J8',.12,35);snd('riser',at('J8',.4),.12,D('J8')-.42,.5,.02)
# --- SC05 ก้อนสีส้ม ---
for i in range(5):goo(at('D1',.3+i*.6),.6,.11,120+20*i)
goo(at('D2',.05),1.4,.16,95);snd('underwater',at('D1',.2),.12,5.5,.4,.4,hi=900);heart(at('D3'),end('D4')-at('D3'),.4,112);goo(at('D4',.3),1.3,.15,130);snd('riser',at('D4',.4),.2,D('D4')-.42,.4,.01)
dr(at('D5'),end('D6')-at('D5'),.36);pulse(at('D5'),end('D6')-at('D5'),49,.11);run_('D5','D6',.10)
for n in('D5','D6'):
    for x in np.arange(.55,D(n)-.1,.55):flick(at(n,x),2,.11)
goo(at('D6',.4),.5,.12,150);goo(at('D6',1.6),.5,.12,170)
# --- SC06 ตึกเด็ก ---
run_('K1','K1',.10,.26);snd('doorslam',at('K1',1.76),.45,None,.003,.5);snd('breath',at('K1',1.9),.12,1.2,.05,.2)
KD=runs(R_('K2','K8a'));put(fx,noise(KD[0][1],80,600),KD[0][0],.016,.4,.2);snd('mbox1',at('K8a',.45),.30,D('K8a')-.4,.02,.02);snd('kid',at('K2',.8),.05,2.4,.4,.5,pan=-.6,hi=2600);steps('K2',.1,5,.55,.08)
[snd('floorcreak',at('K3',.05+i*.71),.15,.6,.02,.15) for i in range(3)];snd('hit',at('K3',1.9),.12,None,.01,.7)
for i in range(6):put(fx,filt(clunk(),None,300),at('K4',.1+i*.34),.16*(1-i*.1),pan=.6-.2*i)
snd('kid',at('K5',.4),.04,3,.5,.6,pan=.5,hi=2200);snd('susp2',at('K6',1.4),.10,D('K6')-1.4,.4,.3);snd('hit',at('K6',2.3),.18,None,.01,1);swish(at('K7',.4),.05)
snd('creakwood',at('K8',1.45),.22,.9,.03,.1);snd('riser',at('K8',.3),.14,1.3,.3,.01);snd('hit',at('K8',2.0),.24,None,.003,.8);snd('lockclk',at('K8a',.3),.25)
flick(at('K9',.05),5,.16);snd('impact',at('K9',.36),.48,None,.003,1);snd('chains',at('K9',.5),.2,D('K9')-.5,.05,.2);snd('mbox1',at('K9',.0),.10,.5,.005,.1)
for i in range(4):step(at('K10',.3+i*.95),.09,50,500);put(fx,noise(.5,120,900)*np.hanning(int(.5*SR))[:,None],at('K10',.5+i*.95),.05)
heart(at('K10'),D('K10')+.8,.42,96);snd('impact',at('K11',.86),.62,None,.002,.8);snd('scream',at('K11',.86),.3,1.5,.002,.2);snd('monster',at('K11',.86),.26,1.5,.003,.2);run_('K12','K12',.12);snd('doorslam',at('K12',1.27),.4,None,.003,.4);dr(at('K12'),D('K12'),.36)
# --- SC07 ---
put(fx,noise(1.2,400,3000)*np.hanning(int(1.2*SR))[:,None],at('D7',.8),.12);snd('whisp',at('D7',.8),.12,2.4,.4,.2);snd('riser',at('D7',.2),.2,D('D7')-.22,.4,.02);snd('hit',at('D8',.36),.34,None,.003,.5);snd('hit',at('D8',.96),.3,None,.003,.5);snd('monster',at('D8',.4),.16,2,.05,.2,hi=1200);heart(at('D8'),D('D8'),.45,122)
cane(at('D9',.62),.95);snd('impact',at('D9',.62),.62,None,.002,1.6);put(fx,bell(3,130),at('D9',.62),.16,.002,1.4)
# --- SC08 ---
[cane(at('E1',x),.32) for x in(.25,1.15,2.05)];sub('E1','E4',.12,36);snd('susp',at('E1',.5),.08,3.5,.6,.8);snd('whisp',at('E2',.2),.08,3,.3,.5,hi=2200)
put(fx,noise(1.2,200,1800),at('E2',.2),.03,.2,.3)
for x in np.arange(.15,D('E5')-.1,.9):cane(at('E5',x),.22);step(at('E5',x+.4),.08)
snd('door',at('E5',.4),.12,1.4,.02,.3,pan=-.5);snd('door',at('E5',1.5),.12,1.4,.02,.3,pan=.5)
for x in np.arange(.15,D('E5a')-.1,.75):cane(at('E5a',x),.16);step(at('E5a',x+.35),.06)
snd('ghost',at('E5b',.4),.06,2.4,.6,.6,hi=1100);swish(at('E5c',.8),.12);snd('impact',at('E5c',1.02),.6,None,.002,1.2);snd('thunder',at('E5c',.95),.25,2.2,.02,.6);snd('creakwood',at('E5c',.25),.25,.8,.02,.1);[put(fx,filt(clunk(),None,900),at('E5c',1.1+.13*i),.24*(.86**i),pan=.6*(-1)**i) for i in range(9)]
snd('susp2',at('E6',1.0),.11,D('E6')-1,.3,.4);snd('hit',at('E6',1.5),.16,None,.01,1);put(fx,noise(D('E9')-.5,2200,7000)*(.5+.5*np.sin(2*np.pi*4*T(D('E9')-.5)))[:,None],at('E9',.2),.03,.05,.05)
for i in range(9):put(fx,filt(clunk(),None,240),at('E10',.18+i*.37),.42);goo(at('E10',.18+i*.37),.2,.05,150)
put(fx,noise(1.1,900,5000)*np.hanning(int(1.1*SR))[:,None],at('E11',.15),.14);snd('hit',at('E11',1.25),.2,None,.004,.8)
# --- SC09 ---
[cane(at('L1',x),.18) for x in np.arange(.3,D('L1')-.1,1.0)];snd('creakwood',at('L2',.6),.10,2.4,.4,.5);snd('susp',at('L2',.3),.08,3,.6,.6);beep(at('L3',.55),1046,.10,.22);beep(at('L3',.8),784,.10,.4);snd('floorcreak',at('L3',1.5),.16,.8,.02,.2)
snd('riser',at('L4',.4),.16,2.0,.3,.1);snd('bodyfall',at('L4',3.05),.5,None,.003,.4);snd('hit',at('L4',3.07),.2);snd('bodyfall',at('L4',3.07),.2);swish(at('L6',.3),.05);swish(at('L6',1.2),.05);snd('monster',at('L7',.8),.12,2.4,.5,.3,hi=600);snd('creakwood',at('L7',.9),.24,2,.1,.2);snd('riser',at('L7',.6),.2,D('L7')-.62,.4,.01);snd('hit',at('L8',.05),.18,None,.003,.6);heart(at('L8'),end('L10')-at('L8'),.3,86);snd('impact',at('L9',.03),.24,None,.004,1);snd('creakwood',at('L10',.3),.26,1.4,.05,.2);sub('L9','L10',.13,34)
# --- SC10 ---
snd('door',at('F1',.02),.25,1.0,.01,.3)
for i in range(7):put(fx,clunk(),at('F1',1+i*.22),.28);beep(at('F1',1+i*.22),110,.05,.1)
swish(at('F2',1.0),.07);snd('sword',at('F2',.2),.05,.8,.01,.4);snd('susp2',at('F3',.4),.10,3.8,.6,.5);snd('hit',at('F3',2.6),.18,None,.01,1);snd('doorslam',at('F4',.45),.5,None,.003,.5);snd('lockclk',at('F4',1.0),.4);snd('unlock',at('F4',1.15),.25)
sub('F5','F12',.16,33,.5,.6);snd('riser',at('F5',.05),.22,1.0,.2,.01);snd('impact',at('F5',.78),.5,None,.003,1.4);snd('hit',at('F6',.03),.34,None,.003,.6);heart(at('F6'),end('F7')-at('F6'),.4,104);snd('breath',at('F7',1.8),.10,2,.4,.3);put(fx,noise(1.3,900,5000)*np.hanning(int(1.3*SR))[:,None],at('F8',.2),.13);snd('ghost',at('F8',1.4),.06,2,.4,.5,hi=1300);snd('riser',at('F10',.1),.28,D('F10')-.12,.3,.01)
put(fx,noise(1.8,200,1600)*np.linspace(.3,1,int(1.8*SR))[:,None],at('F11',.3),.07,.1,.05);snd('hit',at('F11',1.85),.22,None,.004,.4);snd('hit',at('F11',2.2),.22,None,.004,.4);heart(at('F11'),end('F12')-at('F11'),.36,92);snd('susp',at('F12',.3),.09,3,.6,.5)
# --- SC11 ---
[put(fx,filt(clunk(),None,500),at('G1',x),.45) for x in(.15,.35,.55,.75)];snd('impact',at('G1',1.0),.5,None,.002,.8);snd('glass',at('G1',1.02),.22);goo(at('G1',1.0),1.2,.2,90);goo(at('G2',.2),.6,.2,110);snd('hit',at('G2',.4),.4,None,.003,.6);snd('riser',at('G2',.6),.12,2.4,.4,.2)
[snd('hit',at('G3',x),.16,None,.003,.4) for x in(0,.75,1.5,2.35)];put(fx,noise(D('G4'),300,2600)*np.linspace(.2,1,int(D('G4')*SR))[:,None],at('G4'),.06,.2,.1);goo(at('G4',.3),2,.09,85);sub('G4','G4',.14,36)
for i,f in enumerate((523.3,659.3,784,1046.5,1318.5)):n=T(2.2);put(fx,np.sin(2*np.pi*f*n)*np.exp(-n*1.8),at('G4a',.6+i*.17),.045,pan=.3*(-1)**i)
run_('G6','G6',.0,.25);[step(at('G6',i*.23),.12,60,1400) for i in range(6)];run_('G7','G7',.13);snd('shock',at('G7',1.8),.35,1,.005,.2);dr(at('G7'),D('G7'),.40);pulse(at('G7'),D('G7'),49,.11);snd('riser',at('G7',.2),.16,1.6,.3,.01)
# --- SC12 ---
snd('glass',at('M1',.02),.45);dr(at('M1'),end('M5')-at('M1'),.42);pulse(at('M1'),end('M5')-at('M1'),49,.12);run_('M1','M2',.11);snd('whisp',at('M2'),.18,D('M2')+D('M3'),.2,.5);snd('mob',at('M2'),.14,D('M2')+D('M3'),.2,.4,hi=1500)
[snd('door',at('M2',x),.13,.9,.01,.2,pan=p) for x,p in((.2,-.7),(.8,.7),(1.5,-.6),(2.3,.6))]
[cane(at('M3',x),.5) for x in np.arange(.3,D('M3')-.1,.9)]
[flick(at('M4',x),3,.15) for x in(.55,1.2,1.85)];[cane(at('M4',x),.6) for x in(.05,.7,1.35)];snd('impact',at('M4',1.97),.5,None,.003,.8)
put(fx,noise(1.7,200,1600)*np.linspace(.1,1,int(1.7*SR))[:,None],at('M5'),.09,.1,.05);swish(at('M5',1.2),.16);step(at('M5',1.95),.3,40,900);run_('M5','M5',.08)
[put(fx,clunk(),at('M5a',.08+i*.21),.26) for i in range(9)];beep(at('M5a',2.05),1320,.08,.3);put(fx,noise(.8,150,1400),at('M5b',.15),.06,.05,.1);snd('riser',at('M5b',.1),.2,1.25,.2,.01);snd('impact',at('M5b',1.36),.62,None,.002,1.2);sub('M5b','M5c',.16,32);put(fx,noise(.6,150,1400),at('M5d',.02),.08,.02,.05);cane(at('M5d',.6),.8);snd('hit',at('M5d',.6),.35,None,.003,.6);[step(at('M5d',.7+i*.22),.12,60,1500) for i in range(8)]
flick(at('M6',.1),3,.15);snd('impact',at('M6',.24),.55,None,.003,1.2);[put(fx,filt(clunk(),None,900),at('M6',.3+.16*i),.24*(.88**i),pan=.6*(-1)**i) for i in range(12)];snd('wind',at('M6',.7),.3,D('M6')-.7+D('M7'),.2,.4);heart(at('M6',.8),4.5,.42,108);goo(at('M7',.4),1.6,.15,120);snd('creakwood',at('M7',.8),.12,1.8,.1,.3);happy(at('M8',.2),.07);snd('door',at('M9',.05),.22,1.0,.01,.3);snd('doorslam',at('M9',2.35),.16,.5,.01,.3,hi=900)
# --- SC14 ห้องเย็น: เสียงน้อยที่สุด ---
put(fx,noise(1.4,200,2000),at('O2',.6),.05,.1,.05);put(fx,filt(clunk(),None,500),at('O2',2.25),.5)
hush('O3','O3',.008);snd('breath',at('O3',1.6),.05,1.6,.3,.3,lo=300);heart(at('O3',.2),end('O6')-at('O3',.2),.24,64)
for i in range(4):cane(at('O4',.02+i/1.15),.42+.05*i);step(at('O4',.45+i/1.15),.07,50,700)
snd('drip',at('O4a',.95),.40,1.2,.005,.4);put(fx,noise(.05,2500,8000),at('O4a',1.0),.12)
for i,x in enumerate((.25,1.3,2.35)):put(fx,noise(.45,150,2200),at('O5',x),.10+.03*i,.02,.05);put(fx,clunk(),at('O5',x+.42),.35+.1*i);snd('hit',at('O5',x+.42),.10+.05*i,None,.004,.4)
snd('hit',at('O6',.2),.28,None,.004,1);snd('breath',at('O6',1.2),.14,1.4,.2,.2);[goo(at('O7',.2+i*.4),.35,.09,150+15*i) for i in range(4)];snd('doorslam',at('O7',1.76),.5,None,.003,.5);[cane(at('O7',x),.3) for x in(2.3,3.0,3.6)]
snd('susp',at('O8',1.2),.10,3.2,.3,.4);snd('hit',at('O8',2.1),.30,None,.003,1);sub('O8','O12',.09,37,1,.6);snd('ghost',at('O10',2.1),.05,1.8,.5,.5,hi=1500);snd('ghost',at('O12',2.1),.05,1.2,.4,.3,hi=1500);run_('O13','O13',.12,.21);dr(at('O13'),D('O13'),.32);put(fx,hum(end('H1')-at('O14'),50),at('O14'),.10,.3,.2)
for x in(.2,.55,.9):put(fx,filt(clunk(),None,700),at('O15',x),.8);snd('hit',at('O15',x),.14,None,.003,.3)
# --- SC15 ---
snd('door',at('H1',.2),.18,1,.02,.2);snd('riser',at('H1',1.4),.10,D('H1')-1.42,.5,.02)
def lever(t):put(fx,clunk(),t,.7);snd('impact',t+.03,.5,None,.002,1);snd('shock',t+.02,.3,.7,.003,.2);flick(t+.05,4,.15)
lever(at('H2',.9));lever(at('H4',.5));dr(at('H3'),end('H4c')-at('H3'),.42);pulse(at('H3'),end('H4c')-at('H3'),51.9,.12)
put(fx,noise(1.4,200,1800)*np.linspace(1,.2,int(1.4*SR))[:,None],at('H3'),.12,.02,.1);snd('monster',at('H4',.6),.16,2.2,.05,.3,hi=900)
for x in(.35,.95,1.55):put(fx,clunk(),at('H4a',x),.7);snd('shock',at('H4a',x),.28,.35,.003,.1)
snd('mob',at('H4b'),.24,D('H4b')+D('H4c'),.1,.3);snd('whisp',at('H4b'),.2,D('H4b')+D('H4c'),.1,.3);snd('hit',at('H4c',.2),.3,None,.003,.5);[put(fx,filt(clunk(),None,300),at('H4c',.5+i*.3),.35) for i in range(8)];goo(at('H4c',.05),.7,.18,90)
sub('H5','H6',.16,31);heart(at('H5'),end('H6')-at('H5'),.5,76);snd('susp',at('H5',.1),.12,2.7,.3,.3);[snd('hit',at('H5a',x),.18,None,.003,.7) for x in(0,1.0,2.0,2.85)];snd('impact',at('H6',1.36),.3,None,.003,.8)
swish(at('H7',.5),.2);snd('rip',at('H7',.55),.35,.9);snd('riser',at('H7',.5),.34,1.95,.3,.01);lever(at('H7',2.42));flick(at('H8',1.0),3,.12);put(fx,sin(60,1.4)*.6,at('H8',1.0),.08,.05,.6);snd('breath',at('H8',1.5),.12,1.4,.1,.4)
tone('H9','H9',.012,2400);put(fx,noise(D('H9'),100,700),at('H9'),.014,.3,.3);[snd('bodyfall',at('H10',1.9+.17*i),.12*(.93**i),None,.004,.3,pan=.6*(-1)**i) for i in range(8)]
# --- SC16 ---
happy(at('I1',.4),.10);happy(at('I2',1.7),.08);goo(at('I2a',.5),.8,.06,200);happy(at('I2a',1.6),.10);happy(at('I2a',2.7),.09);snd('creakwood',at('I2b',.4),.18,1.8,.1,.3);snd('floorcreak',at('I2c',.4),.12,.8,.02,.2);snd('susp',at('I2d',.4),.08,3.6,.8,.6)
put(fx,noise(.8,400,3500)*np.hanning(int(.8*SR))[:,None],at('I2e',1.4),.16);snd('hit',at('I2e',2.0),.32,None,.004,1.4)
st=at('I2f',.6);ed_=end('I2h')-st;put(fx,noise(ed_,500,3600),st,.030,.02,.3);y=filt(rs.randn(int(1.4*SR)),500,3800)*np.linspace(1,.3,int(1.4*SR));put(fx,y,at('I2g',.7),.07);[beep(at('I2g',.7+i*.23),700+i*190,.03,.12) for i in range(6)];[beep(at('I2g',2.2+x),853,.05,.35) for x in(0,.5,1.0)];put(fx,noise(D('I2h')-.4,400,2600)*(.4+.6*(np.sin(2*np.pi*3.3*T(D('I2h')-.4))>0))[:,None],at('I2h',.2),.03)
sub('I2g','I6',.09,36,1,.6);snd('book',at('I3',.1),.2);snd('hit',at('I3',2.4),.14,None,.01,.9);snd('book',at('I4',.1),.25);snd('book',at('I4',1.8),.35);snd('hit',at('I5',1.56),.32,None,.003,.8);snd('book',at('I6',.1),.3);snd('hit',at('I6',2.6),.24,None,.008,1.2);snd('rip',at('I7',.92),.6,.9);heart(at('I8'),D('I8'),.3,70)
beep(at('I8a',.1),1320,.05,.25);steps('I8a',.2,6,.5,.09);put(fx,noise(1.8,150,1200),at('I8b',.3),.04,.1,.1);snd('hit',at('I8b',2.35),.18,None,.004,.5);snd('susp2',at('I8b',1.2),.10,D('I8b')+D('I8c')-1.3,.4,.4);put(fx,hum(D('I8c')+D('I9'),52),at('I8c'),.11,.2,.1);heart(at('I8c'),end('I9')-at('I8c'),.36,84)
[flick(at('I9',x),2,.08) for x in(1.2,1.8,2.4)];snd('riser',at('I9',.4),.32,D('I9')-.42,.4,.01);snd('impact',at('I10',.02),.6,None,.002,2);snd('rain',at('I10'),.14,D('I10')-.1,.2,1.4,hi=4000);cane(at('I10',1.2),.35)
def pad(a,b,f,v,fi=1.5,fo=1.0):put(mu,drone(f,cl(a,b)),at(a),v,fi,fo)

for a,b,f,v,*q in [('A1','A4a',55,.10,1,.05),('A5','A5',49,.22,.03,.6),('B1','B2',55,.10),('B3a','B4',46.2,.13),('B5','B5a',43.7,.14),('B6a','B7',41.2,.15),('C1','C2a',65.4,.06),('C2c','C2d',43.7,.15),('C4','C5',46.2,.14),('C7','C7',41.2,.18,.1),('C8b','C8e',49,.11),('J1','J2',51.9,.10),('J3','J7',43.7,.16),('J8','J8',46.2,.12),('D1','D2',46.2,.15),('D3','D4',43.7,.2),('K2','K7',55,.07),('K8','K8a',46.2,.12),('K9','K10',41.2,.18,.05,.3),('D7','D8',43.7,.18,.4,.05),('E1','E4',51.9,.12),('E5','E5b',55,.10),('E5d','E5d',65.4,.08),('E6','E7',46.2,.14),('E9','E11',43.7,.13),('L1','L3',49,.13),('L4','L7',43.7,.17),('L8','L10',41.2,.16),('F1','F4',46.2,.13),('F5','F10',41.2,.22,.8,.2),('F11','F12',43.7,.16),('G2','G3',49,.12),('G4a','G5',65.4,.13,.6,1),('G4a','G5',98,.05,.6,1),('M5b','M5c',41.2,.2,.1,.2),('M6','M7',43.7,.16),('O1','O2',46.2,.09),('O8','O12',46.2,.13),('O14','H1',43.7,.12),('H5','H6',38.9,.24,.3,.1),('H9','H9',73.4,.05,1,1),('H10','H11',65.4,.12),('H10','H11',98,.05),('I1','I2a',65.4,.12),('I1','I2a',82.4,.05),('I2c','I2e',46.2,.12),('I2g','I6',43.7,.14),('I7','I8',49,.12),('I8b','I9',41.2,.19,.6,.02),('I10','I10',49,.18,.3,2.5)]:pad(a,b,f,v,*(q+[1.2,.8][len(q):]))
for n,o,f in [('A5',.4,196),('A5',1.7,185),('B2',.8,261.6),('B2',2.4,233.1),('C2',.6,261.6),('C2',2.0,246.9),('C8c',.9,220),('C8d',.4,207.7),('J3',1.1,207.7),('J5',.4,196),('J6',.7,233.1),('J6',2.0,220),('K2',.7,392),('K2',1.9,370),('K5',.5,349.2),('K5',2.0,392),('K6',2.3,185),('E3',.4,261.6),('E5',.4,261.6),('E5',2.2,293.7),('E5d',.4,311.1),('E5d',1.6,293.7),('E6',1.5,185),('E8',.5,220),('F9',.3,261.6),('F9',1.8,246.9),('F12',.4,207.7),('F12',2.0,196),('G3',2.4,261.6),('G4a',.7,261.6),('G4a',1.4,329.6),('G4a',2.2,392),('G5',.4,349.2),('G5',1.4,329.6),('G6',1.9,293.7),('M8',.5,329.6),('M8',1.4,392),('O9',.5,233.1),('O10',.5,220),('O10',2.4,196),('O11',.5,261.6),('O12',.6,246.9),('O12',2.0,196),('H9',.5,246.9),('H9',2.2,233.1),('H10',.5,261.6),('H10',2.0,329.6),('H10',3.4,293.7),('H11',.7,349.2),('H11',2.2,261.6),('I1',.6,392),('I1',1.9,329.6),('I2',.5,440),('I2a',.3,392),('I2a',1.4,523.3),('I2a',2.6,440),('I4',.5,207.7),('I6',2.6,185),('I7',2.0,220),('I8',1.0,196),('I10',.6,196),('I10',1.8,220),('I10',3.0,261.6),('I10',4.2,185)]:piano(at(n,o),f)
# --- เสียงพูด ---
for s in TL['shots']:
    n=s['n']
    for i,a in enumerate(s['a']):
        y=sf.read(f'v/{n}_{i}.wav')[0];y=y/max(1e-6,np.sqrt((y**2)[abs(y)>.01].mean()))*.12;v=a['v']
        if v=='V03B':
            y=filt(y,170,4200);put(vo,y,a['t'],1.0)
            for dl,q in((.28,.28),(.46,.14)):put(vo,y,a['t']+dl,q,pan=.5 if dl<.4 else -.5)
        elif n=='C2d':
            y=np.tanh(filt(y,400,2900)*6)*.15;put(vo,y,a['t'],1);put(vo,y,a['t']+.21,.2,pan=.4)
        elif n=='O15':
            put(vo,filt(y,90,1500),a['t'],1.25)
        elif v=='V12':
            put(vo,y,a['t'],1.08)
            for dl,q in((.09,.10),(.19,.07)):put(vo,filt(y,120,1800),a['t']+dl,q,pan=.4*(1 if dl<.1 else -1))
        else:
            put(vo,y,a['t'],1.0 if v=='N01' else 1.08)
e=np.convolve(abs(vo).max(1)[::480],np.ones(24)/24,'same');duck=1-.55*np.clip(e/.06,0,1);k=np.ones(18)/18;duck=np.interp(np.arange(N),np.arange(len(duck))*480,np.convolve(np.pad(duck,9,'edge'),k,'same')[9:-9][:len(duck)])[:,None]
b=fx*duck+mu*(.45+.55*duck)*1.05
b=b/np.maximum(1,(abs(b).max(1)/.62)[:,None]**.6);
from scipy.signal import butter as _bt,sosfilt as _sf
_q=_bt(3,[300,4000],'band',fs=SR,output='sos');_g=np.ones(N)
for s in TL['shots']:
    for a in s['a']:
        i,j=int(a['t']*SR),int((a['t']+a['d'])*SR);z=10*np.log10((_sf(_q,vo[i:j].mean(1))**2).mean()/((_sf(_q,b[i:j].mean(1))**2).mean()+1e-9))
        if z<10:q=10**((z-10)/20);f=int(.12*SR);i0=max(0,i-f);j0=min(N,j+f);w=np.full(j0-i0,q);w[:f]=np.linspace(1,q,f);w[-f:]=np.linspace(q,1,f);_g[i0:j0]=np.minimum(_g[i0:j0],w)
b=b*_g[:,None]
sf.write('stem_b.wav',b,SR,subtype='FLOAT');sf.write('stem_fx.wav',fx,SR,subtype='FLOAT');m_=vo+b;m_[-int(1.5*SR):]*=np.linspace(1,0,int(1.5*SR))[:,None]
sf.write('mix_raw.wav',m_*.5,SR,subtype='FLOAT')
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
print('peak',abs(m_).max(),N/SR)
for q in 'ABCJDKELFGMOHI':
    n=[s['n'] for s in TL['shots'] if s['n'][0]==q];i,j=int(at(n[0])*SR),int((at(n[-1])+D(n[-1]))*SR);print(q,'vo',db(vo[i:j]),'fx',db(fx[i:j]),'mu',db(mu[i:j]),'mix',db(m_[i:j]))
subprocess.run("ffmpeg -y -loglevel error -i mix_raw.wav -af 'aresample=192000,volume=9dB,alimiter=limit=0.75:attack=3:release=120:level=0,aresample=48000' -c:a pcm_s16le mix.wav",shell=True,check=True)
E2=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000);o=[];n=1
for s in TL['shots']:
    for a in s['a']:o.append(f"{n}\n{E2(a['t'])} --> {E2(a['t']+a['d']+.25)}\n"+a['x'].replace('\n',' ')+'\n');n+=1
open('out/EP03_subtitles_th.srt','w').write('\n'.join(o))
