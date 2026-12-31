from itertools import product
from fractions import Fraction as F
for k in (2,3):
    cube=list(product((-1,1),repeat=k))
    half=[x for x in cube if x[0]==1]
    words=set()
    for bits in product((-1,1),repeat=len(half)):
        h=dict(zip(half,bits))
        h.update({tuple(-z for z in x):-v for x,v in zip(half,bits)})
        words.add(tuple(h[x] for x in cube))
    axes={tuple(s*x[i] for x in cube) for i in range(k) for s in (-1,1)}
    if k==2:
        assert words==axes
    else:
        parity={tuple(s*x[0]*x[1]*x[2] for x in cube) for s in (-1,1)}
        majority=set()
        for signs in cube:
            vals=[]
            for x in cube:
                a,b,c=(s*t for s,t in zip(signs,x))
                val=(a+b+c-a*b*c)*F(1,2)
                assert val==(1 if a+b+c>0 else -1)
                vals.append(val)
            majority.add(tuple(vals))
        assert words==axes|parity|majority and len(words)==16
    print(k,'ports:',len(words),'odd Boolean rules,',len(axes),'signed axes')
