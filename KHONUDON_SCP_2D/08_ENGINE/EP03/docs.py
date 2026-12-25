import os
from script import *
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
W={N:'ผู้บรรยาย',F:'ภพ',D:'หมอ','V03B':'ภพอีกคน'}
G={1:'ABC',2:'DEF',3:'GHI',0:'ABCDEFGHI'}
import json
TL={x['n']:x for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tl.json')))['shots']}
t=0;o=[];mk=[]
for i,m,v,L in S:
    if i in SC:
        mk.append((t,SC[i]));o.append(f'\n## SC{len(mk):02d} {SC[i]}\n\n| ช็อต | เวลา | ยาว (วิ) | ภาพ | เสียงพูด |\n|---|---|---|---|---|')
    d=TL[i]['d'];t=TL[i]['t']
    o.append(f"| {i} | {int(t)//60:02d}:{int(t)%60:02d} | {d:.1f} | {v} | {'<br>'.join(f'{a} {W[a]}: {x}' for a,x in L) or 'ไม่มี'} |");t+=d
T=f'{int(t)//60}:{int(t)%60:02d}'
open(R+'/01_SCRIPT/EP03_FULL_SCRIPT.md','w').write(f'# EP03: โรงพยาบาล ชั้นที่ไม่มีในแผนผัง (บทและช็อต)\n\nยาว {T} นาที · {len(S)} ช็อต · เวลาจากเสียงพากย์จริง · ต้นทางอยู่ใน `08_ENGINE/EP03/script.py`\n'+'\n'.join(o)+'\n')
c=[];n=0
for new,Q in((0,SETS),(1,NEWSETS)):
    for name,v,q,st in Q:
        n+=1;q=q if new else G[q]
        x=[b.replace('เรื่อยๆ','เรื่อยเรื่อย').replace('จริงๆ','จริงจริง') for i,_,_,L in S if (i not in BASE)==bool(new) and i[0] in q for a,b in L if a==v]
        assert x and not any('ๆ' in b for b in x)
        c.append(f'## ชุด {n}: {name}\n\n**Style**\n```\n{st}\n```\n**ข้อความ**\n```\n'+'\n\n'.join(x)+'\n```\n')
tot=sum(len(s[3]) for s in S);assert sum(len(k.split('ข้อความ**\n```\n')[1].split('\n\n'))for k in c)==tot
open(R+'/01_SCRIPT/EP03_AISTUDIO_COPY.md','w').write(f'# EP03: ชุดก๊อปวางสำหรับ Google AI Studio\n\nทั้งหมด {n} ชุด ชุด 1 ถึง 5 คือบทเดิม ชุด 6 ถึง {n} คือบทเพิ่มสำหรับฉบับ 10 นาที วางกล่อง Style และกล่องข้อความแยกช่อง แล้วกด Run หนึ่งชุดได้หนึ่งไฟล์ ส่งกลับมาพร้อมเลขชุด\n\n'+'\n'.join(c))
print(T,round(t),len(S),tot,[f'{int(a)//60}:{int(a)%60:02d} {b}' for a,b in mk])
