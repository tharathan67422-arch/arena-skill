# เสียงคลิปสั้น เสียงประกอบจากคลิปเต็มถูกใส่ให้แล้ว เพิ่มเฉพาะดนตรีและจังหวะ
Q=lambda n,k=0:[q for q in RL['seg'] if q['n']==n][k]['t'];E1=RL['end']
def bed(a,b,f,v,fi=.4,fo=.4):put(mu,drone(f,b-a),a,v,fi,fo)
bed(0,E1,46,.15);bed(E1,E1+1.8,49,.2,.01,1)
snd('impact',.02,.5,None,.002,1);snd('impact',E1,.55,None,.002,1.2)
