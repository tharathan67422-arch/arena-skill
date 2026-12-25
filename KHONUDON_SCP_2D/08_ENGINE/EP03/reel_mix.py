import json,re
src=open('mix.py').read();i=src.index('from script import');exec(src[:i])
RL=json.load(open('reel.json'));B=sf.read('stem_fx.wav')[0];N=int(RL['total']*SR);fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros((N,2))
for q in RL['seg']:
    a=int(q['src']*SR);n=int((q['d']+.06)*SR);put(fx,B[a:a+n],q['t'],.9,.012,.07)
E1=RL['end'];Q=lambda n,k=0:[q for q in RL['seg'] if q['n']==n][k]['t']
def pad(a,b,f,v,fi=.6,fo=.3):put(mu,drone(f,b-a),a,v,fi,fo)
pad(1.4,Q('C4'),49,.10);pad(Q('C4'),Q('D7'),46.2,.14);pad(Q('D7'),Q('E1'),43.7,.18);pad(Q('E1'),Q('F1'),51.9,.12);pad(Q('F1'),Q('F5',1),46.2,.14);pad(Q('F5',1),E1,41.2,.24);pad(E1,E1+1.8,49,.2,.01,1)
heart(Q('F3'),E1-Q('F3'),.36,92)
for q,p in zip(RL['seg'],RL['seg'][1:]):
    if p['n'] in('D1','E1','E6','F1'):swish(p['t']-.12,.09)
snd('impact',.02,.5,None,.002,1);snd('impact',1.38,.35,None,.002,.8);snd('riser',Q('G1'),.3,1.3,.1,.01);snd('impact',E1,.55,None,.002,1.2)
for t0,f in((1.6,196),(3,185),(Q('C4')+.4,220),(Q('D1')+.3,207.7),(Q('E1')+.5,261.6),(Q('E5c')+.6,293.7),(Q('E6')+1.4,185),(Q('F3')+.5,207.7),(E1+.1,196)):piano(t0,f)
TL['shots']=RL['seg']
for q in RL['seg']:
    for a in q['a']:
        y=sf.read(f"v/{a['k']}.wav")[0];y=y/max(1e-6,np.sqrt((y**2)[abs(y)>.01].mean()))*.12;put(vo,y,a['t'],1.0 if a['v']=='N01' else 1.08)
        if a['v']=='V12':
            for dl,z in((.09,.10),(.19,.07)):put(vo,filt(y,120,1800),a['t']+dl,z,pan=.4*(1 if dl<.1 else -1))
src=open('mix.py').read();i=src.index("e=np.convolve");j=src.index("sf.write('stem_b.wav'");exec(src[i:j]);m_=vo+b;m_[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
sf.write('reel_raw.wav',m_*.5,SR,subtype='FLOAT')
subprocess.run("ffmpeg -y -loglevel error -i reel_raw.wav -af 'aresample=192000,volume=9.5dB,alimiter=limit=0.72:attack=3:release=120:level=0,aresample=48000' -c:a pcm_s16le reel.wav",shell=True,check=True)
