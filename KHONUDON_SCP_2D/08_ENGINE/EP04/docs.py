import os,re,json
from script import *
R_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
W={N:'ผู้บรรยาย',M:'มีน',U:'คนอุดร',D:'เดช',K:'หน้ากาก',L:'หลวงตา',P:'ป้าแดง',R:'วิทยุ',F:'ภพ'}
assert len({s[0] for s in S})==len(S)
TLD={x['n']:x['d'] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tl.json')))['shots']}  # ความยาวจากเสียงจริง
t=0;o=[];mk=[]
for i,m,v,Q,fx in S:
    if i in SC:mk.append((t,SC[i]));o.append(f'\n## SC{len(mk):02d} {SC[i]}\n\n| ช็อต | เวลา | ยาว (วิ) | ภาพ | เสียงพูด | เสียงประกอบ |\n|---|---|---|---|---|---|')
    d=TLD[i]
    o.append(f"| {i} | {int(t)//60:02d}:{int(t)%60:02d} | {d:.1f} | {v} | {'<br>'.join(f'{a} {W[a]}: {x}' for a,x in Q) or 'ไม่มี'} | {fx} |");t+=d
T=f'{int(t)//60}:{int(t)%60:02d}'
open(R_+'/01_SCRIPT/EP04_FULL_SCRIPT.md','w').write(f'# EP04: สถานที่กักกันที่ถูกทิ้ง (บทและช็อต)\n\nยาว {T} นาที · {len(S)} ช็อต · เวลาจากเสียงจริง · ต้นทางอยู่ใน `08_ENGINE/EP04/script.py` · ช็อต T2 ใช้เสียงเดิมจาก EP03 B1b\n'+'\n'.join(o)+'\n')
c=[];cnt=0
for n,(name,v,g,st) in enumerate(SETS,1):
    x=[b for i,_,_,Q,_ in S if i not in REUSE and (g=='*' or i[0] in g) for a,b in Q if a==v]
    assert x and not any(re.search('[ๆ0-9]',b) for b in x);cnt+=len(x)
    c.append(f'## ชุด {n}: {name}\n\n**Style**\n```\n{st}\n```\n**ข้อความ**\n```\n'+'\n\n'.join(x)+'\n```\n')
tot=sum(len(s[3]) for s in S)-len(REUSE);assert cnt==tot,(cnt,tot)
open(R_+'/01_SCRIPT/EP04_AISTUDIO_COPY.md','w').write(f'# EP04: ชุดก๊อปวางสำหรับ Google AI Studio\n\nทั้งหมด {len(SETS)} ชุด วางกล่อง Style และกล่องข้อความแยกช่อง แล้วกด Run หนึ่งชุดได้หนึ่งไฟล์ ส่งกลับมาพร้อมเลขชุด\n\n'+'\n'.join(c))
print(T,len(S),tot,'ไม่มีเสียงพูด',sum(not s[3] for s in S),[f'{int(a)//60}:{int(a)%60:02d} {b}' for a,b in mk])
