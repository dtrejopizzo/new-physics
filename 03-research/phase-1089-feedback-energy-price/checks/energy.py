from fractions import Fraction as Q
from itertools import product
rays=[(a,b,a*b) for a,b in product((-1,1),repeat=2)]
for L in (1,2,4,16,128):
    q=Q(1,L)
    for v in rays:
        probs=[]
        for w in rays:
            dot=sum(i*j for i,j in zip(v,w))
            vals=[((dot+Q(3,5))**2+s*s)/16 for s in (Q(4,5),-Q(4,5))]
            assert vals[0]==vals[1]
            probs.append(q*vals[0]+(1-q)*(v==w))
        assert sum(probs)==1 and min(probs)>=0
    mean=Q(sum(j*j for j in range(1,4*L+1)),4*L)
    assert mean<=16*L*L
    print(L,q,mean,16*L*L)
