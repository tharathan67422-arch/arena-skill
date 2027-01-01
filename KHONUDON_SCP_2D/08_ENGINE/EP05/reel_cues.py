Q=lambda n,k=0:[q for q in RL['seg'] if q['n']==n][k]['t'];E1=RL['end']
def bed(a,b,f,v,fi=.4,fo=.4):put(mu,drone(f,b-a),a,v,fi,fo)
bed(0,Q('F4'),46,.14);bed(Q('F4'),Q('G2'),43.7,.16);bed(Q('G2'),E1,41.2,.18);bed(E1,E1+1.8,49,.2,.01,1)
big(.02,.45,'scrape');pulse(Q('F13'),Q('H7b')-Q('F13'),46.2,.09,132)
for n,k in(('C11','glass'),('E5b','bell'),('G5','cluster'),('H7c','gong')):sting(k,Q(n)+.05,.18)
climb('string',max(0,E1-1.6),1.55,.26);sting('sub',E1,.6);sting('drum',E1,.45)
