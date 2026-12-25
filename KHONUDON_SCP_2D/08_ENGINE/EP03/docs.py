import os
from script import *
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
W={N:'ผู้บรรยาย',F:'ภพ',D:'หมอ'}
t=0;o=[];mk=[]
for k,n in SC:
    mk.append((t,n));o.append(f'\n## SC0{ord(k)-64} {n}\n\n| ช็อต | เวลา | ยาว (วิ) | ภาพ | เสียงพูด |\n|---|---|---|---|---|')
    for i,m,v,L in S:
        if i[0]!=k:continue
        d=max(m,sum(len(x)*.068+.9 for _,x in L))
        o.append(f"| {i} | {int(t)//60:02d}:{int(t)%60:02d} | {d:.1f} | {v} | {'<br>'.join(f'{a} {W[a]}: {x}' for a,x in L) or 'ไม่มี'} |");t+=d
T=f'{int(t)//60}:{int(t)%60:02d}'
open(R+'/01_SCRIPT/EP03_FULL_SCRIPT.md','w').write(f'# EP03: โรงพยาบาล ชั้นที่ไม่มีในแผนผัง (บทและช็อต)\n\nยาวประมาณ {T} นาที · {len(S)} ช็อต · เวลาเป็นค่าประมาณจนกว่าจะได้เสียงจริง · ต้นทางอยู่ใน `08_ENGINE/EP03/script.py`\n'+'\n'.join(o)+'\n')
c=[]
for j,(n,v,q,st) in enumerate(SETS,1):
    x=[b.replace('เรื่อยๆ','เรื่อยเรื่อย').replace('จริงๆ','จริงจริง') for i,_,_,L in S if i[0] in q for a,b in L if a==v]
    assert not any('ๆ' in b for b in x)
    c.append(f'## ชุด {j}: {n}\n\n**Style**\n```\n{st}\n```\n**ข้อความ**\n```\n'+'\n\n'.join(x)+'\n```\n')
open(R+'/01_SCRIPT/EP03_AISTUDIO_COPY.md','w').write('# EP03: ชุดก๊อปวางสำหรับ Google AI Studio\n\nทั้งหมด 5 ชุด วางกล่อง Style และกล่องข้อความแยกช่อง แล้วกด Run หนึ่งชุดได้หนึ่งไฟล์ ส่งกลับมาพร้อมเลขชุด\n\n'+'\n'.join(c))
print(T,len(S),sum(len(s[3]) for s in S),[f'{int(a)//60}:{int(a)%60:02d} {b}' for a,b in mk])
