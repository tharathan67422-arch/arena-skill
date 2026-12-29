import os,re,json
from script import *
H=os.path.dirname(os.path.abspath(__file__));R_=os.path.join(H,'..','..');J=os.path.join(H,'tl.json')
assert len({s[0] for s in S})==len(S)
real=os.path.exists(J)
if real:TLD={x['n']:x['d'] for x in json.load(open(J))['shots']}
else:TLD={i:max(m,.35+.3+.083*sum(len(b) for _,b in Q)) if Q else m for i,m,_,Q,_ in S}  # ประมาณจากความเร็วพูดจริงใน EP04
t=0;o=[];mk=[]
for i,m,v,Q,fx in S:
    if i in SC:mk.append((t,SC[i]));o.append(f'\n## SC{len(mk):02d} {SC[i]}\n\n| ช็อต | เวลา | ยาว (วิ) | ภาพ | เสียงพูด | เสียงประกอบ |\n|---|---|---|---|---|---|')
    d=TLD[i];o.append(f"| {i} | {int(t)//60:02d}:{int(t)%60:02d} | {d:.1f} | {v} | {'<br>'.join(f'{a} {WHO[a]}: {x}' for a,x in Q) or 'ไม่มี'} | {fx} |");t+=d
T=f'{int(t)//60}:{int(t)%60:02d}'
open(R_+'/01_SCRIPT/EP05_FULL_SCRIPT.md','w').write(f'# EP05: สัญญาณวิทยุหมายเลข 03 (บทและช็อต)\n\nยาว{"" if real else "ประมาณ"} {T} นาที · {len(S)} ช็อต · {"เวลาจากเสียงจริง" if real else "เวลาเป็นค่าประมาณ จะเปลี่ยนตามเสียงที่อัด"} · ต้นทางอยู่ใน `08_ENGINE/EP05/script.py`\n\nช็อตที่ใช้เสียงซ้ำ: '+' · '.join(f'{k} {v}' for k,v in REUSE.items())+'\n'+'\n'.join(o)+'\n')
c=[];cnt=0
for n,(name,v,g,st) in enumerate(SETS,1):
    x=[b for i,_,_,Q,_ in S if i not in REUSE and (g=='*' or i[0] in g) for a,b in Q if a==v]
    assert x and not any(re.search('[ๆ0-9]',b) for b in x);cnt+=len(x);print(n,name,len(x))
    c.append(f'## ชุด {n}: {name}\n\n**Style**\n```\n{st}\n```\n**ข้อความ**\n```\n'+'\n\n'.join(x)+'\n```\n')
tot=sum(len(s[3]) for s in S if s[0] not in REUSE);assert cnt==tot,(cnt,tot)
open(R_+'/01_SCRIPT/EP05_AISTUDIO_COPY.md','w').write(f'# EP05: ชุดก๊อปวางสำหรับ Google AI Studio\n\nทั้งหมด {len(SETS)} ชุด วางกล่อง Style และกล่องข้อความแยกช่อง แล้วกด Run หนึ่งชุดได้หนึ่งไฟล์ ส่งกลับมาพร้อมเลขชุด\n\n'+'\n'.join(c))
print(T,len(S),tot,'ไม่มีเสียงพูด',sum(not s[3] for s in S),[f'{int(a)//60}:{int(a)%60:02d} {b}' for a,b in mk])
