import numpy as np,soundfile as sf,difflib
from seg import segs,asr
from script import S
Q={'N1':'ABC','N2':'DEF','N3':'GHI'};SR=48000
L={i:[] for i in range(1,7)}
for n,_,ls in S:
    for j,(v,x,g) in enumerate(ls):
        i={'N01':1+'ABCDEFGHI'.index(n[0])//3,'V01':4,'V10':5,'V11':6}[v];L[i].append((f'{n}_{j}',x))
# จำนวนช่วงเสียงต่อประโยค
C={1:[1,1,2,2,1,2,2,2,1,2,2,1,2,3,2,1,2],2:[2,1,1,3,2,2,2,1,2,1,2,1,2,1,2],3:[2,2,2,2,2,3,2,2,2],4:[2,1,1,1,2,2,2,2,2],5:[2,1],6:[2]}
bad=[]
for i in L:
    y=sf.read(f'real/{i}.wav')[0];G=segs(y,.3)
    if i==1: # แยกสองประโยคที่พูดติดกัน
        k=next(k for k,(a,b) in enumerate(G) if abs(a-23.26)<.2);a,b=G[k];c=None
        E=[(float(np.sqrt((y[int(t*SR):int((t+.06)*SR)]**2).mean())),t) for t in np.arange(a+.9,b-1.0,.01)]
        for e,t in sorted(E)[:60]:
            z=difflib.SequenceMatcher(None,asr(y[int(a*SR):int((t+.03)*SR)]),'ยืนฟังอยู่ข้างหลัง').ratio()
            if c is None or z>c[0]+.01:c=(z,t+.03,e)
        print('split',c);G[k:k+1]=[(a,c[1]),(c[1],b)]
    assert len(L[i])==len(C[i]) and sum(C[i])==len(G),(i,len(L[i]),len(C[i]),sum(C[i]),len(G))
    p=0
    for (k,x),n in zip(L[i],C[i]):
        o=[]
        for q,(a,b) in enumerate(G[p:p+n]):
            z=y[int(a*SR):int(b*SR)].copy();f=int(.012*SR);z[:f]*=np.linspace(0,1,f);z[-f*3:]*=np.linspace(1,0,f*3)
            if q:o.append(np.zeros(int(SR*(.22 if '...' in x else .06))))
            o.append(z)
        p+=n;z=np.concatenate(o);t=asr(z);c=lambda s:s.replace(' ','').replace('.','').replace('ำ','ํา');r=difflib.SequenceMatcher(None,c(t),c(x)).ratio();old=len(sf.read(f'v_guide/{k}.wav')[0])/SR
        sf.write(f'v/{k}.wav',z,SR);print(k,round(r,2),f'{old:.1f}>{len(z)/SR:.1f}',round(float(abs(z).max()),2),'' if r>.8 else t+'  |  '+x)
