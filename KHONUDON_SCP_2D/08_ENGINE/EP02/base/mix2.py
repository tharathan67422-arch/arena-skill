import json,numpy as np,subprocess,io,soundfile as sf,glob
from scipy.signal import butter,sosfilt
SR=48000;TL=json.load(open('tl2.json'));N=int((TL['total']+.0)*SR);rs=np.random.RandomState(4)
S={s['n']:s for s in TL['shots']};at=lambda n,o=0:S[n]['t']+o
LIB=glob.glob('/root/.claude/plugins/synced/*/legendblock-sound-library/skills/legendblock-sound-library/sfx')[0]
def load(n):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{LIB}/{n}.mp3','-ar','48000','-ac','2','-f','wav','-'],capture_output=True).stdout
    y=sf.read(io.BytesIO(r))[0];return y/max(1e-6,abs(y).max())
C={};g=lambda n:C.setdefault(n,load(n))
def filt(y,lo=None,hi=None):
    if lo:y=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),y,axis=0)
    if hi:y=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),y,axis=0)
    return y
fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros((N,2))
def put(b,y,t,v=1,fi=.005,fo=.05,pan=0):
    y=np.array(y,float);y=np.stack([y,y],1) if y.ndim==1 else y.copy();i=int(t*SR);n=len(y);a=min(n//4,int(fi*SR));z=min(n//2,int(fo*SR))
    if a:y[:a]*=np.linspace(0,1,a)[:,None]
    if z:y[-z:]*=np.linspace(1,0,z)[:,None]
    y[:,0]*=1-max(0,pan);y[:,1]*=1+min(0,pan);e=min(N,i+n)
    if i<N:b[i:e]+=y[:e-i]*v
def loop(n,d,lo=None,hi=None):
    y=g(n);x=int(.4*SR);n2=int(d*SR);o=np.zeros((n2+len(y),2));p=0;w=np.linspace(0,1,x)[:,None]
    while p<n2:
        k=y.copy();k[:x]*=w;k[-x:]*=1-w;o[p:p+len(k)]+=k;p+=len(k)-x
    return filt(o[:n2],lo,hi)
def noise(d,lo,hi):y=filt(rs.randn(int(d*SR),2),lo,hi);return y/abs(y).max()
T=lambda d:np.arange(int(d*SR))/SR
def sin(f,d):return np.sin(2*np.pi*f*T(d))
def clunk():t=T(.5);return np.sin(2*np.pi*(70+90*np.exp(-t*30))*t)*np.exp(-t*11)+.5*filt(rs.randn(len(t)),900,4000)*np.exp(-t*60)
def cl(a,b):return S[b]['t']+S[b]['d']-S[a]['t']
def hum(d,f=46):t=T(d);v=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*.7*t)+.008*np.sin(2*np.pi*5.3*t)))/SR;return filt(sum(np.sin(v*k+k)/k**1.1 for k in range(1,9)),30,420)*.45
# ฝน: นอกตึกชัด ในตึกอู้
for a,b,v,lo,hi in[('run2','call',.27,200,9000),('noans','noans',.17,150,3500),('seat','seat',.25,200,9000),('prev','prev',.18,120,2500),('lobby','kneel',.10,90,1100),('ankle','marks',.05,90,800),('wrapcu','wide',.085,90,1000),('rad1','ask',.07,90,900),('freeze','rbreath',.035,90,700),('door','door',.16,120,2600),('mimic','knob',.05,90,800),('stairs','stair2',.03,90,600),('end2','end2',.07,90,900)]:put(fx,loop('rain',cl(a,b)+.25,lo,hi),at(a),v,.2,.25)
def drag(d,v,t0,pan=0):
    y=noise(d,120,1500);tt=T(d);e=np.clip(np.sin(2*np.pi*tt/1.45),0,1)**.7*(.7+.3*np.sin(2*np.pi*13*tt));put(fx,y*e[:len(y),None],t0,v,.3,.3,pan)
def step(t0,v,lo=70,hi=2600,wet=0,pan=0):
    n=T(.22);y=np.sin(2*np.pi*(lo+60*np.exp(-n*50))*n)*np.exp(-n*32)+.55*filt(rs.randn(len(n)),500,hi)*np.exp(-n*45);put(fx,y,t0,v,.001,.03,pan)
    if wet:put(fx,noise(.18,1200,5200)*np.exp(-T(.18)*18)[:,None],t0+.01,wet,.004,.05,pan)
def room(y,t0,v,pan=0):
    put(fx,y,t0,v,.002,.05,pan)
    for dl,q in((.09,.45),(.19,.3),(.34,.18),(.55,.1)):put(fx,filt(np.stack([y,y],1),120,1500),t0+dl,v*q,.01,.05,-pan if q<.3 else pan)
drag(1.7,.4,at('prev',.1),-.4);put(fx,g('riser')[:int(2.1*SR)],at('prev'),.2,.1,.1)
d=S['run2']['d']
for i in range(int(d/.36)):step(at('run2',.1+i*.36),.26,wet=.09,pan=.1);step(at('run2',.26+i*.38),.15,55,1500,.05,-.2)
put(fx,g('breath')[:int(2.2*SR)],at('run2',.2),.13,.1,.5);put(fx,g('frunf'),at('run2'),.16,.05,.4)
put(fx,g('heart')[:int(3*SR)],at('noans'),.22,.3,.6)
t=T(.8);put(fx,sum(np.sin(2*np.pi*f*t) for f in(210,317))*np.hanning(len(t)),at('seat',.5),.035);put(fx,clunk()*.5,at('seat',1.5),.12)
put(fx,g('door'),at('lobby',.05),.30)
for i in range(4):step(at('lobby',.3+i*.42),.2,60,1400)
put(fx,g('creakwood')[:int(1.5*SR)],at('kneel',.05),.14,.1,.5,.2);put(fx,g('unlock')[:int(.35*SR)],at('kneel',.35),.12);put(fx,g('breath')[:int(2.5*SR)],at('kneel',3),.10,.4,.6,.3)
put(fx,g('drip')[:int(4.5*SR)],at('ankle',.3),.12,.3,.6,.3);put(fx,g('heart')[:int(5*SR)],at('marks',.3),.38,.4,.6);put(fx,g('hit'),at('marks',.15),.12,.05,1.5)
for x in(.15,.8,1.45):put(fx,noise(.4,900,4200)*np.hanning(int(.4*SR))[:,None],at('wrapcu',x),.055)
put(fx,g('breath')[:int(1*SR)],at('wrapcu',.8),.14,.05,.3);put(fx,noise(.12,1500,7000),at('torch',1.7),.05);put(fx,clunk()*.4,at('torch',2.6),.1)
put(fx,noise(S['choose']['d'],2500,6000),at('choose'),.006,.4,.4)
# วิทยุ
beep=lambda f:sin(f,.12)*.5
put(fx,noise(.7,700,4200),at('rad1'),.10,.003,.1);put(fx,beep(1180),at('rad1',.55),.10)
put(fx,noise(cl('rad1','inj03'),700,3600),at('rad1',.6),.02,.1,.1);put(fx,noise(.25,900,4200),at('ask'),.06);put(fx,beep(880),at('ask',S['ask']['a'][0]['d']+.35),.07)
d=cl('freeze','rbreath');put(fx,noise(d,700,3000),at('freeze'),.010,.2,.1)
for i in range(3):
    x=at('rbreath',.35+i*1.65);n=T(1.35);put(fx,filt(rs.randn(len(n),2),450,2100)*(np.sin(np.pi*n/1.35)**2)[:,None],x,.05)
put(fx,beep(300)*.6,at('door',.05),.02)
put(fx,noise(cl('mimic','reach')-1.3,700,3000),at('mimic'),.018,.02,.01);put(fx,g('heart')[:int(6*SR)],at('mimic',1.4),.4,.3,.8);put(fx,g('ghost')[:int(2.6*SR)],at('mimic',.2),.07,.6,1)
put(fx,clunk(),at('reach',S['reach']['d']-1.3),.22);put(fx,noise(.06,1500,6000),at('reach',S['reach']['d']-1.3),.09)
for x in(1.05,1.2,1.35,1.5):put(fx,noise(.02,1800,7000),at('knob',x),.08)
put(fx,clunk()*.5,at('knob',1.68),.2);put(fx,clunk()*.4,at('knob',2.6),.12)
# ก้าวเท้าเปล่าบนบันได
def bare(t0,v):
    n=T(.3);room(np.sin(2*np.pi*(58+50*np.exp(-n*40))*n)*np.exp(-n*20)+.5*filt(rs.randn(len(n)),250,1300)*np.exp(-n*35),t0,v,.45)
bare(at('stairs',1.4),.55);bare(at('stair2',.9),.75);put(fx,g('creakwood')[:int(1.2*SR)],at('stair2',.95),.12,.05,.5,.5)
put(fx,g('impact'),at('end2',.12),.5);put(fx,g('cboom'),at('end2',.12),.4)
def drone(f,d,det=.4):t=T(d);return np.stack([sum(np.sin(2*np.pi*(f*k+s*det*k*.5)*t+k)/k**1.5 for k in(1,2,3,5))*(.75+.25*np.sin(2*np.pi*.11*t+s)) for s in(-1,1)],1)*.4
def pad(a,b,f,v,fi=1.5,fo=1.2):put(mu,drone(f,cl(a,b)),at(a),v,fi,fo)

pad('prev','call',49,.2,.2);pad('noans','seat',46.2,.17,.6);pad('lobby','kneel',55,.11);pad('ankle','marks',46.2,.2);pad('marks','marks',69.3,.08,2);pad('wrapcu','choose',51.9,.13);pad('wide','listen',49,.12);pad('inj03','ask',55,.10);pad('freeze','rbreath',43.7,.2,.5,.2);pad('mimic','offnow',46.2,.22,.2);pad('mimic','offnow',65.4,.09,1);pad('reach','knob',49,.13);pad('end2','end2',49,.14,.2)
def piano(f,t0,v=.09):t=T(3.5);put(mu,sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.7*k))/k**1.3 for k in range(1,7)),t0,v,.003,.5)
for t0,f in[(at('noans',.1),207.7),(at('seat',.6),220),(at('seat',3),185),(at('lobby',4.2),233.1),(at('kneel',1),261.6),(at('kneel',3.6),246.9),(at('warn',.4),207.7),(at('torch',.4),220),(at('torch',3),196),(at('choose',3.6),185),(at('inj03',2.6),233.1),(at('knob',2.9),196),(at('end2',.6),196),(at('end2',1.8),185)]:piano(f,t0)
for s in TL['shots']:
    for a in s['a']:
        y=sf.read('v3/'+a['k'].replace('#','_')+'.wav')[0];q0={'N01':1,'V05':.8,'V08':.8}.get(a['v'],1.0);put(vo,y,a['t'],q0,.004,.02,.12 if a['v']in('V05','V08') else 0)
        if a['v']!='N01' and s['t']>=at('lobby'):
            for dl,q in((.055,.14),(.11,.09),(.19,.055)):put(vo,filt(y,250,3000),a['t']+dl,q,pan=.4 if q<.1 else -.4)
e=np.convolve(abs(vo).max(1)[::480],np.ones(24)/24,'same');duck=1-.55*np.clip(e/.06,0,1);k=np.ones(18)/18;duck=np.interp(np.arange(N),np.arange(len(duck))*480,np.convolve(np.pad(duck,9,'edge'),k,'same')[9:-9])[:,None]
m=vo*1.0+fx*duck*1.05+mu*(.45+.55*duck)
o=int(.15*SR);m[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None];print('peak',abs(m).max());sf.write('mix2_raw.wav',m*.5/ max(.5,abs(m).max()*.5),SR,subtype='FLOAT')
subprocess.run('ffmpeg -y -loglevel error -i mix2_raw.wav -af loudnorm=I=-15:TP=-1.5:LRA=13 -ar 48000 -c:a pcm_s16le mix2.wav',shell=True,check=True)
for n,b in(('vo',vo),('fx',fx*duck),('mu',mu)):
    for a,z in((0,30),(30,62),(62,92),(92,119)):print(n,a,round(20*np.log10(np.sqrt((b[a*SR:z*SR]**2).mean())+1e-9),1),end=' | ')
    print()
