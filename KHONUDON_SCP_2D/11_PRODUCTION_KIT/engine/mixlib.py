# เครื่องมือผสมเสียง ถูก exec จาก kit.py หลังตั้ง TLX (ไทม์ไลน์) และ LIBX (โฟลเดอร์เสียง)
import json,numpy as np,subprocess,io,soundfile as sf,glob
from scipy.signal import butter,sosfilt
SR=48000;TL=TLX;N=int((TL['total']+.0)*SR);rs=np.random.RandomState(4)
S={s['n']:s for s in TL['shots']};at=lambda n,o=0:S[n]['t']+o
LIB=LIBX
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

def drone(f,d,det=.4):t=T(d);return np.stack([sum(np.sin(2*np.pi*(f*k+s*det*k*.5)*t+k)/k**1.5 for k in(1,2,3,5))*(.75+.25*np.sin(2*np.pi*.11*t+s)) for s in(-1,1)],1)*.4
def pad(a,b,f,v,fi=1.5,fo=1.2):put(mu,drone(f,cl(a,b)),at(a),v,fi,fo)
def piano(t0,f,v=.09):t=T(3.5);put(mu,sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.7*k))/k**1.3 for k in range(1,7)),t0,v,.003,.5)

def snd(n,t,v,sec=None,fi=.05,fo=.4,pan=0,lo=None,hi=None):
    y=g(n);y=y[:int(sec*SR)] if sec else y;put(fx,filt(y,lo,hi),t,v,fi,fo,pan)

def swish(t,v=.055):put(fx,noise(.4,900,4200)*np.hanning(int(.4*SR))[:,None],t,v)

def bugs(d):t=T(d);return sum(np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*r*t+p),0,1)**3 for f,r,p in((3900,17,0),(4350,13,1),(4700,21,2)))/3

def bell(d,f=98,b=1):
    t=T(d);return sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t*q) for r,a,q in((.5,.6,.35),(1,1,.45),(1.19,.6,.6),(1.5,.45,.8),(2,.7,.9),(2.52,.35*b,1.3),(3.01,.3*b,1.8),(4.17,.22*b,2.6),(5.4,.15*b,4)))*.4

def heart(t0,d,v,bpm=70):
    k=60/bpm;x=0
    while x<d:
        for o,q in((0,1),(.2,.65)):n=T(.25);put(fx,np.sin(2*np.pi*(44+30*np.exp(-n*35))*n)*np.exp(-n*16),t0+x+o,v*q)
        x+=k

def tone(a,b,v,f=3150):put(fx,sin(f,cl(a,b))*.5,at(a),v,.6,.4)  # หูอื้อ

def sub(a,b,v,f=37,fi=1,fo=.6):put(fx,hum(cl(a,b),f),at(a),v,fi,fo)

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

# ---------- ชุดเสียงเน้นจังหวะ (สังเคราะห์เอง): กระแทกตรงเวลา จบใน 1 ถึง 3 วินาที ห้ามใช้ตัวเดิมซ้ำติดกัน ----------
from scipy.signal import fftconvolve as _fc
_ir={}
def rev(y,d=1.6,w=.35,lo=120,hi=5000):  # ห้องก้อง
    y=np.stack([y,y],1) if y.ndim==1 else y;k=(d,lo,hi)
    if k not in _ir:r=np.random.RandomState(7);h=filt(r.randn(int(d*SR),2),lo,hi)*np.exp(-T(d)*5/d)[:,None];_ir[k]=h/np.sqrt((h**2).sum(0))
    o=np.zeros((len(y)+int(d*SR),2));o[:len(y)]+=y;o[:len(y)+int(d*SR)-1]+=w*np.stack([_fc(y[:,c],_ir[k][:,c]) for c in(0,1)],1);return o
_nz=lambda d,lo,hi,s=1:filt(np.random.RandomState(s).randn(int(d*SR)),lo,hi)
def _pn(f,d=2.4,b=1):t=T(d);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(.9+.8*k))/k**(1.2/b) for k in range(1,9))
def _saw(f,t,n=14):return sum(np.sin(2*np.pi*f*k*t+k)/k for k in range(1,n))
def _st(k):
    if k=='gong':t=T(3);y=sum(a*np.sin(2*np.pi*78*r*t+3*np.exp(-t*3)*np.sin(2*np.pi*r*31*t))*np.exp(-t*q) for r,a,q in((1,1,1.1),(1.52,.6,1.4),(2.03,.5,1.8),(2.74,.35,2.4),(3.9,.2,3.4)))
    elif k=='drum':t=T(1.1);y=np.sin(2*np.pi*(58*t+4.2*(1-np.exp(-t*26))))*np.exp(-t*5.5)+.35*_nz(1.1,300,2600)*np.exp(-t*45)
    elif k=='wood':t=T(.5);y=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in((190,1,20),(412,.7,28),(905,.4,42)))+.5*_nz(.5,900,5000)*np.exp(-t*90)
    elif k=='cluster':y=_pn(55)+_pn(58.3)*.9+_pn(77.8)*.6+_pn(116.5)*.4
    elif k=='strings':t=T(1.3);y=filt(sum(_saw(f*(1+.006*np.sin(2*np.pi*(6+i)*t)),t) for i,f in enumerate((311,329.6,349.2,466))),200,3800)*(np.minimum(1,t/.012)*np.exp(-t*3.4))*(.75+.25*np.sin(2*np.pi*13*t))
    elif k=='scrape':t=T(1.7);y=sum(np.sin(2*np.pi*np.cumsum(f*(1+.025*np.sin(2*np.pi*3.1*t+i)-.05*t))/SR)*a for i,(f,a) in enumerate(((610,1),(873,.7),(1395,.5),(2210,.25))))*np.minimum(1,t/.05)*np.exp(-t*2.3)*(.6+.4*np.sin(2*np.pi*27*t))
    elif k=='glass':t=T(2.4);y=sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*q)*a for f,a,q in((1244,1,2.2),(1318,.8,2.4),(2093,.4,3.5),(3310,.2,5)))*np.minimum(1,t/.004)
    elif k=='water':t=T(1.3);y=np.sin(2*np.pi*(62*t+2.6*np.exp(-t*9)*-1))*np.exp(-t*4)+.8*np.sin(2*np.pi*np.cumsum(420*(1+1.3*np.minimum(1,t/.1)))/SR)*np.exp(-t*16)+.2*_nz(1.3,400,3000)*np.exp(-t*9)
    elif k=='bell':t=T(3);y=sum(a*np.sin(2*np.pi*196*r*t+r)*np.exp(-t*q) for r,a,q in((.5,.5,.8),(1,1,1),(1.19,.6,1.3),(1.5,.4,1.7),(2,.6,2),(2.76,.3,3)))
    elif k=='gasp':t=T(.62);y=_nz(.62,500,5200)*(t/.62)**1.6*(.8+.2*np.sin(2*np.pi*34*t));z=T(.3);y=np.concatenate([y,.5*np.sin(2*np.pi*60*z)*np.exp(-z*14)])
    elif k=='crack':t=T(.8);r=np.random.RandomState(5);y=.7*np.sin(2*np.pi*70*t)*np.exp(-t*9);[y.__iadd__(np.roll(_nz(.8,900,9000,i+2)*np.exp(-t*(70+20*i)),0)*(1-.15*i)*0) for i in range(1)];[y.__setitem__(slice(o,None),y[o:]+(_nz(.8,700,8000,i+2)*np.exp(-t*95)*(.9-.13*i))[:len(y)-o]) for i,o in enumerate((r.rand(6)**1.6*.34*SR).astype(int))]
    elif k=='sub':t=T(1.8);y=np.sin(2*np.pi*(36*t+3.4*(1-np.exp(-t*6))))*np.exp(-t*2.1)+.25*np.sin(2*np.pi*(72*t+6.8*(1-np.exp(-t*6))))*np.exp(-t*3)
    w=dict(wood=.5,strings=.4,scrape=.45,glass=.5,cluster=.25,drum=.3,crack=.45,gasp=.3).get(k,.22);y=rev(y,1.8,w);return y/abs(y).max()
_S={}
def sting(k,t,v=.3,pan=0):put(fx,_S.setdefault(k,_st(k)),t,v,.001,.4,pan)
def big(t,v=.6,k='strings'):sting('sub',t,v);sting('drum',t,v*.8);sting(k,t,v*.38)   # ใช้เฉพาะจุดใหญ่ของตอน
def climb(k,t,d,v=.2):  # เสียงไต่ก่อนจุดแรง: piano, string, roll, breath
    n=T(d);u=n/d
    if k=='piano':y=rev(_pn(110,d)+_pn(116.5,d)*.8+_pn(164.8,d)*.5,.8,.3)[:len(n)][::-1]
    elif k=='string':y=filt(_saw(196*2**(u*1.1),0*n+np.cumsum(0*n)+n,2)*0+sum(np.sin(2*np.pi*np.cumsum(f*2**(u*.9))*h/SR)/h for f in(196,207.6) for h in range(1,9)),180,3600)*u**1.5*(.7+.3*np.sin(2*np.pi*(5*n+6*n*u)))
    elif k=='roll':
        y=np.zeros(len(n));x=0;z=T(.2);h=np.sin(2*np.pi*(72*z+1.5*(1-np.exp(-z*40))))*np.exp(-z*17)
        while x<d-.03:i=int(x*SR);e=min(len(y),i+len(h));y[i:e]+=h[:e-i]*(.2+.8*(x/d)**1.4);x+=.24-.185*(x/d)
    else:y=_nz(d,350,4200,3)*u**1.8*(.75+.25*np.sin(2*np.pi*(3+7*u)*n))
    put(fx,y/abs(y).max(),t,v,.03,.012)
