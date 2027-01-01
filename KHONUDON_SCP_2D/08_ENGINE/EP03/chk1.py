import sys,json,soundfile as sf,difflib,os
from concurrent.futures import ThreadPoolExecutor
E=os.environ['E'];sys.path.insert(0,E)
from seg import asr
c=lambda s:s.replace(' ','').replace('.','').replace('ำ','ํา')
y=sf.read(E+'/'+sys.argv[1])[0].mean(1);d=json.load(open(E+'/'+sys.argv[2]));k,n=int(sys.argv[3]),int(sys.argv[4]);low=[]
L=[a for s in d.get('shots') or d['seg'] for a in s['a']][k::n]
for a in L:
    t=asr(y[int(max(0,a['t']-.1)*48000):int((a['t']+a['d']+.15)*48000)]);r=difflib.SequenceMatcher(None,c(t),c(a['x'])).ratio()
    if r<.72:low.append((a['k'],round(r,2),a['x'],t))
print(len(L),*low,sep='\n')
