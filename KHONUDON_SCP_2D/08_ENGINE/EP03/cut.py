import json,difflib,sys,numpy as np,soundfile as sf
from lines import sets
c=lambda s:s.replace(' ','').replace('.','').replace('ำ','ํา').replace('๗','เจ็ด').replace('๘','แปด').replace('๒','สอง').replace('๓','สาม')
sim=lambda a,b:difflib.SequenceMatcher(None,c(a),c(b),autojunk=False).ratio() if a else 0
SR=48000;out={}
for i,L in enumerate(sets(),1):
    d,G=json.load(open(f'work/tr{i}.json'));G=[g for g in G if not(i==3 and abs(g[0]-3.75)<.1 or i==11 and abs(g[0]-14.08)<.1)];n,m=len(G),len(L);B=[[(-1e9,0)]*(m+1) for _ in range(n+1)];B[0][0]=(0,0)
    for a in range(n+1):
        for b in range(m):
            if B[a][b][0]<-1e8:continue
            for k in range(1,8):
                if a+k>n:break
                x=''.join(g[2] for g in G[a:a+k]);v=B[a][b][0]+sim(x,L[b][1])*(len(L[b][1])**.5)
                if v>B[a+k][b+1][0]:B[a+k][b+1]=(v,a)
    a=n;R=[]
    for b in range(m,0,-1):p=B[a][b][1];R.append((p,a));a=p
    y=sf.read(f'real/{i}.wav')[0]
    for (k,x),(p,q) in zip(L,R[::-1]):
        o=[];t=' '.join(g[2] for g in G[p:q])
        for j,(s,e,_) in enumerate(G[p:q]):
            z=y[int(s*SR):int(e*SR)].copy();f=int(.012*SR);z[:f]*=np.linspace(0,1,f);z[-3*f:]*=np.linspace(1,0,3*f)
            if j:o.append(np.zeros(int(SR*(min(.3,s-G[p+j-1][1]) if '...' in x else .06))))
            o.append(z)
        z=np.concatenate(o);sf.write(f'v/{k}.wav',z,SR);r=sim(t,x);out[k]=len(z)/SR
        if r<.88 or len(z)/SR>5.5:print(i,k,round(r,2),f'{G[p][0]:.2f}-{G[q-1][1]:.2f}',round(len(z)/SR,1),t,' | ',x)
json.dump(out,open('work/dur.json','w'));print(len(out),round(sum(out.values()),1))
