import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
N=round(json.load(open('reel.json'))['total']*24);K=16
def run(i):
    r=subprocess.run(['node','rfr.js','r',str(i*N//K),str((i+1)*N//K),f'out/r_{i:02d}.mp4'],capture_output=True,text=True);print(i,r.stdout.strip()[-200:],r.stderr[-200:],flush=True);return r.returncode==0 and 'done' in r.stdout and 'ERR' not in r.stdout
ok=list(ThreadPoolExecutor(4).map(run,range(K)));print('RENDER_OK' if all(ok) else 'RENDER_FAILED',N);sys.exit(not all(ok))
