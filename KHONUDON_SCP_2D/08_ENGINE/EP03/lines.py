from script import *
G={1:'ABC',2:'DEF',3:'GHI',0:'ABCDEFGHI'}
def sets():
    o=[]
    for new,Q in((0,SETS),(1,NEWSETS)):
        for name,v,q,st in Q:
            q=q if new else G[q]
            o.append([(f'{i}_{j}',b.replace('เรื่อยๆ','เรื่อยเรื่อย').replace('จริงๆ','จริงจริง')) for i,_,_,L in S if (i not in BASE)==bool(new) and i[0] in q for j,(a,b) in enumerate(L) if a==v])
    return o
