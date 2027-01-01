import json,soundfile as sf,numpy as np
from script import S
t=0;o=[];env={}
for n,D,_,L in S:
    q=t+.35
    if n in('A4a','E1','F5','H9','J5','O9'):q=t+.6
    A=[]
    for i,(v,x) in enumerate(L):
        k=f'{n}_{i}';y,_=sf.read(f'v/{k}.wav');d=len(y)/48000;e=[float(np.sqrt((y[j:j+4000]**2).mean())) for j in range(0,len(y),4000)];env[k]=[round(z/max(e),2) for z in e];A.append(dict(k=k,t=round(q,3),d=round(d,3),x=x.replace('เรื่อยเรื่อย','เรื่อยๆ').replace('เร็วเร็ว','เร็วๆ').replace('แน่นแน่น','แน่นๆ').replace('ศูนย์สาม',' 03'),v=v));q+=d+.25
    D=max(D,(q-t+.05) if A else 0);D=round(D*24)/24;o.append(dict(n=n,t=round(t,4),d=round(D,4),a=A));t+=D
json.dump(dict(total=t,shots=o,env=env),open('tl.json','w'),ensure_ascii=False);print(round(t,2),len(o))
