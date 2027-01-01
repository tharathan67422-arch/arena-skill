import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
N=round(json.load(open('tl.json'))['total']*24);K=32
def run(i):
    r=subprocess.run(['node','rf.js','r',str(i*N//K),str((i+1)*N//K),f'out/f_{i:02d}.mp4'],capture_output=True,text=True);print(i,r.stdout.strip()[-200:],r.stderr[-200:],flush=True)
W=[int(x) for x in sys.argv[1:]] or range(K)
list(ThreadPoolExecutor(4).map(run,W));print('RENDER_OK',N)
