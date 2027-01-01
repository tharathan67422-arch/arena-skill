Q=lambda n,k=0:[q for q in RL['seg'] if q['n']==n][k]['t'];E1=RL['end']
def bed(a,b,f,v,fi=.4,fo=.4):put(mu,drone(f,b-a),a,v,fi,fo)
bed(0,Q('D5'),46,.14);bed(Q('D5'),Q('F11'),43.7,.16);bed(Q('F11'),E1,41.2,.19);bed(E1,E1+1.8,49,.2,.01,1)
big(.02,.5);heart(Q('A2'),Q('D5')-Q('A2'),.30,76);heart(Q('D5'),Q('F11')-Q('D5'),.36,92);heart(Q('F11'),E1-Q('F11')-.3,.44,112)
for n,k in(('A3','glass'),('E6','scrape'),('G5','water'),('H8','cluster')):sting(k,Q(n)+.05,.2)
climb('string',max(0,E1-1.6),1.55,.3);big(E1,.7);snd('monster',E1,.2,1.6,.01,.6)
