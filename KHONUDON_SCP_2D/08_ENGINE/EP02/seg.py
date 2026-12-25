import soundfile as sf,numpy as np,sherpa_onnx as s,glob,json
from scipy.signal import resample_poly
V='../vid/';g=lambda p:glob.glob(p)[0]
r=s.OfflineRecognizer.from_transducer(encoder=g(V+'asr/encoder*int8.onnx'),decoder=V+'asr/decoder-epoch-12-avg-5.onnx',joiner=g(V+'asr/joiner*int8.onnx'),tokens=V+'asr/tokens.txt',num_threads=4)
def asr(y):
    z=resample_poly(y,1,3);st=r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(4000),z,np.zeros(4000)]).astype('float32'));r.decode_stream(st);return st.result.text
def segs(y,gap):
    h=480;e=np.sqrt(np.array([(y[i:i+h]**2).mean() for i in range(0,len(y)-h,h)]));th=max(.004,np.percentile(e,95)*.035);on=np.where(e>th)[0];o=[]
    for k in on:
        if o and (k-o[-1][1])*.01<gap:o[-1][1]=k
        else:o.append([k,k])
    return [(max(0,a*.01-.06),b*.01+.12) for a,b in o if b-a>8]
if __name__=='__main__':
    for i in range(1,7):
        y=sf.read(f'real/{i}.wav')[0];S=segs(y,.3);print('==',i,round(len(y)/48000,1),'n',len(S));p=0
        for a,b in S:print(f"{a:.2f}-{b:.2f} gap{a-p:.2f}",asr(y[int(a*48000):int(b*48000)]));p=b
