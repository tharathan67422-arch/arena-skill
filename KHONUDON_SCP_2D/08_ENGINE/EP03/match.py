import json,difflib
from lines import sets
S=sets();c=lambda s:s.replace(' ','').replace('.','').replace('ำ','ํา')
for i in range(1,12):
    d,o=json.load(open(f'work/tr{i}.json'));t=c(''.join(x[2] for x in o));r=[(round(difflib.SequenceMatcher(None,t,c(''.join(b for _,b in q)),autojunk=False).ratio(),2),k+1) for k,q in enumerate(S)]
    print(i,round(d,1),'segs',len(o),'best',sorted(r)[::-1][:2],t[:50])
print([len(q) for q in S])
