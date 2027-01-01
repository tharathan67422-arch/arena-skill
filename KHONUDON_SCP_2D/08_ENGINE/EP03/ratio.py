import json,numpy as np,soundfile as sf
b=sf.read('stem_b.wav')[0].mean(1);m=sf.read('mix_raw.wav')[0].mean(1)*2;R=[]
from scipy.signal import butter,sosfilt
q=butter(3,[300,4000],'band',fs=48000,output='sos');b=sosfilt(q,b);m=sosfilt(q,m)
for s in json.load(open('tl.json'))['shots']:
    for a in s['a']:
        i,j=int(a['t']*48000),int((a['t']+a['d'])*48000);v=m[i:j]-b[i:j];R.append((10*np.log10((v**2).mean()/(b[i:j]**2).mean()),s['n'],a['x'][:30]))
R.sort();print('med',R[len(R)//2][0]);[print(round(r,1),n,x) for r,n,x in R[:22]]
