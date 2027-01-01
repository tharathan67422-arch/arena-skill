import json,soundfile as sf,numpy as np
from script import S
t=0;o=[];env={}
for n,D,L in S:
    q=t+(.45 if n not in('F1','I4','I7','I6') else .2);
    if n in('E2',):q=t+1.5
    if n in('A6','D14','H3','H9'):q=t+.8
    A=[]
    for i,(v,x,g) in enumerate(L):
        k=f'{n}_{i}';y,_=sf.read(f'v/{k}.wav');d=len(y)/48000;e=[float(np.sqrt((y[j:j+4000]**2).mean())) for j in range(0,len(y),4000)];env[k]=[round(z/max(e),2) for z in e];A.append(dict(k=k,t=round(q,3),d=round(d,3),x=x,v=v));q+=d+.25
    D=max(D,(q-t+.05) if A else 0);D=round(D*24)/24;o.append(dict(n=n,t=round(t,4),d=round(D,4),a=A));t+=D
json.dump(dict(total=t,shots=o,env=env),open('tl.json','w'),ensure_ascii=False);print(round(t,2),len(o))
