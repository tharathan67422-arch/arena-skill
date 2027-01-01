import json
from reel import R,END
TL=json.load(open('tl.json'));S={s['n']:s for s in TL['shots']};t=0;o=[]
for n,a,d,x0,x1,z0,z1,v in R:
    s=S[n];a=a if a>=0 else s['d']+a;d=(max(q['t']+q['d'] for q in s['a'])-s['t']+.22-a) if d==99 else d;a=min(a,s['d']-.05);d=round(min(d,s['d']-a)*24)/24
    o.append(dict(n=n,src=s['t']+a,t=t,d=d,x=[x0,x1],z=[z0,z1],a=[dict(k=q['k'],v=q['v'],x=q['x'],t=t+q['t']-s['t']-a,d=q['d']) for q in s['a']] if v else []));t+=d
for q in o:
    for a in q['a']:
        if a['t']<q['t']-.01 or a['t']+a['d']>q['t']+q['d']+.12:print('ล้น',q['n'],round(a['t']-q['t'],2),round(a['t']+a['d']-q['t']-q['d'],2))
json.dump(dict(total=t+END,end=t,seg=o),open('reel.json','w'),ensure_ascii=False);print(round(t+END,2))
