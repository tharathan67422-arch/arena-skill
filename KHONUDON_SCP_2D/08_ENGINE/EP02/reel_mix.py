import json,re
src=open('mix.py').read();i=src.index('# --- เปิดเรื่อง');exec(src[:i])
RL=json.load(open('reel.json'));B=sf.read('stem_fx.wav')[0];BB=sf.read('stem_b.wav')[0];N=int(RL['total']*SR);fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros((N,2))
for q in RL['seg']:
    a=int(q['src']*SR);n=int((q['d']+.06)*SR);put(fx,B[a:a+n],q['t'],.9,.012,.07)
E1=RL['end'];Q=lambda n,k=0:[q for q in RL['seg'] if q['n']==n][k]['t']
def dn(a,b,f,v,fi=.6,fo=.3):put(mu,drone(f,b-a),a,v,fi,fo)
dn(1.2,Q('B8'),49,.10);dn(Q('B8'),Q('D5'),46.2,.13);dn(Q('D5'),Q('E2'),43.7,.17);dn(Q('E2'),Q('F1'),41.2,.24,.4,.05);dn(Q('I4'),E1,43.7,.18);dn(E1,E1+1.7,49,.2,.01,1)
heart(Q('D10'),Q('E3b',1)-Q('D10')+4,.38,84)
def hits(t0,d,bpm=148):
    b=60/bpm/2
    for i in range(int(d/b)):
        n=T(.28)
        if i%8 in(0,3,6):put(mu,np.sin(2*np.pi*(48+75*np.exp(-n*32))*n)*np.exp(-n*12),t0+i*b,.45)
        put(mu,filt(sum(np.sin(2*np.pi*49*k*n[:int(b*SR)])/k for k in range(1,7)),None,700)*np.exp(-n[:int(b*SR)]*9),t0+i*b,.13)
hits(Q('F1'),Q('H7')-Q('F1'))
for q,p in zip(RL['seg'],RL['seg'][1:]):
    if p['n'] in('A3','B8','C8','D5','D12'):swish(p['t']-.12,.09)
snd('impact',1.15,.5,None,.002,.8);snd('riser',Q('D14'),.16,2.2,.3,.02);snd('impact',E1,.5,None,.002,1)
for t0,f in((1.4,196),(2.7,185),(Q('C1'),220),(Q('C3b')+.6,207.7),(Q('D10')+.3,207.7),(Q('I5')+.5,185),(E1+.1,196)):piano(t0,f)
for q in RL['seg']:
    for a in q['a']:
        y=sf.read(f"v/{a['k']}.wav")[0];y=y/max(1e-6,np.sqrt((y**2)[abs(y)>.01].mean()))*.12
        if a['v']=='V11':
            y=np.tanh(filt(y,450,2800)*7)*.16;put(vo,y,a['t'],1)
            for dl,g_ in((.24,.4),(.5,.2)):put(vo,y,a['t']+dl,g_,pan=.6 if dl<.4 else -.6)
        else:put(vo,y,a['t'],1.0)
src=open('mix.py').read();i=src.index("e=np.convolve");j=src.index("sf.write('"+"stem_b.wav'");exec(src[i:src.rindex(chr(10),0,j)] if 0 else src[i:j]);m_=vo+b;m_[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
sf.write('reel_raw.wav',m_*.5,SR,subtype='FLOAT')
subprocess.run("ffmpeg -y -loglevel error -i reel_raw.wav -af 'aresample=192000,volume=9.5dB,alimiter=limit=0.72:attack=3:release=120:level=0,aresample=48000' -c:a pcm_s16le reel.wav",shell=True,check=True)
