import sys,subprocess
n,*a=sys.argv[1:]
P=[subprocess.Popen(['node','rf.js','s',*a[i::3]],stdout=subprocess.PIPE,text=True) for i in range(3) if a[i::3]]
for p in P:
    for l in p.communicate()[0].splitlines():
        print(l) if 'FAIL' in l or 'ERR' in l or 'CON' in l else 0
c=['ffmpeg','-y','-loglevel','error'];N=len(a);cols=int(__import__('os').environ.get('C','4'));lay=[];f=''
for i,x in enumerate(a):
    s,k=x.split(':');c+=['-i',f'work/f_{s}_{k}.jpg'];f+=f'[{i}]scale=480:270[v{i}];';lay.append(f'{i%cols*484}_{i//cols*274}')
f+=''.join(f'[v{i}]' for i in range(N))+f'xstack=inputs={N}:layout='+'|'.join(lay)+':fill=black'
subprocess.run(c+['-filter_complex',f,'-frames:v','1',f'work/S_{n}.jpg'],check=False,stderr=subprocess.DEVNULL)
