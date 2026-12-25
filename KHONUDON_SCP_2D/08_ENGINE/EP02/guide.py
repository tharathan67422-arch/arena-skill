import sys,json,subprocess,os,glob,difflib,re;import numpy as np,soundfile as sf,sherpa_onnx as s
from concurrent.futures import ThreadPoolExecutor
from script import S
V='../vid/';_g=lambda p:glob.glob(p)[0]
cf=lambda:s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=s.OfflineTtsVitsModelConfig(model=V+'tts/vits-mms-tha/model.onnx',tokens=V+'tts/vits-mms-tha/tokens.txt',lexicon='',data_dir='',noise_scale=.6,noise_scale_w=.7),num_threads=2)))
rc=lambda:s.OfflineRecognizer.from_transducer(encoder=_g(V+'asr/encoder*int8.onnx'),decoder=V+'asr/decoder-epoch-12-avg-5.onnx',joiner=_g(V+'asr/joiner*int8.onnx'),tokens=V+'asr/tokens.txt',num_threads=2)
FX={'N01':(.95,.98,'bass=g=3:f=160'),'V01':(1.04,1.0,'treble=g=1'),'V10':(1.22,.80,'lowpass=f=3600,aecho=.9:.6:90:.3'),'V11':(1.04,.86,'highpass=f=450,lowpass=f=2700,acompressor=threshold=.1:ratio=6,aecho=.9:.7:180|360:.4|.22')}
def work(J):
    m,r=cf(),rc();o=[]
    for k,v,t in J:
        p,sp,fl=FX[v];parts=[]
        for j,ph in enumerate(q.strip() for q in t.replace('ำ','ํา').replace('?','').replace('!','').split('...')):
            if j:parts.append(np.zeros(int(16000*.34)))
            if not ph:continue
            b=None
            for q in(1,1,.94,1.06,.9):
                y=np.array(m.generate(ph,speed=sp*q/p).samples);st=r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(4000),y,np.zeros(4000)]).astype('float32'));r.decode_stream(st);z=difflib.SequenceMatcher(None,st.result.text.replace(' ',''),ph.replace(' ','')).ratio()
                if b is None or z>b[0]:b=(z,y)
                if z>.96:break
            parts.append(b[1]);o.append((round(b[0],2),ph))
        y=np.concatenate(parts);sf.write(f'v/{k}r.wav',y,16000);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'v/{k}r.wav','-af',f'asetrate={int(16000*p)},aresample=48000,{fl},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-17:TP=-2','-ar','48000','-ac','1',f'v/{k}.wav'],check=True)
    return o
if __name__=='__main__':
    J=[(f'{n}_{i}',v,(g or x)) for n,_,L in S for i,(v,x,g) in enumerate(L) if not os.path.exists(f'v/{n}_{i}.wav')]
    r=sum(ThreadPoolExecutor(2).map(work,[J[::2],J[1::2]]),[]);print(sorted(r)[:12])
