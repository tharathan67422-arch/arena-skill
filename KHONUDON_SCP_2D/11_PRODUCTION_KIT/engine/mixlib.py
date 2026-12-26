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
