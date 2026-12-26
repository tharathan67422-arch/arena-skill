# ลดเสียงประกอบใต้เสียงพูด ให้เสียงพูดชัดกว่าอย่างน้อย 10 dB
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
