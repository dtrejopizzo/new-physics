from fractions import Fraction as F
from itertools import product

def action(word,ket,a,b):
    v={ket:F(1)}
    for j,create in reversed(word):
        w={}
        for n,x in v.items():
            for k,c in ((j,a),(j+4,b)):
                bit=1<<k
                if bool(n&bit)==create:
                    continue
                m=n^bit
                w[m]=w.get(m,0)+x*c*(-1)**(bin(n&(bit-1)).count('1'))
        v=w
    return v

for a,b in [(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
    number=[(0,True),(0,False),(1,True),(1,False)]
    for h in range(16):
        p=[F(0)]*16
        for i,j in product(range(2),repeat=2):
            r=(1 if i else 4)+(2 if j else 8)
            for m,x in action(number,r+16*h,a,b).items():
                if m%16==r:
                    p[m//16]+=x*(2*i-1)*(2*j-1)
        assert p==[a**4*(h==k) for k in range(16)]
        for r in (3,9,12,6):
            word=[(i,True) for i in range(4) if r>>i&1]+[(i,False) for i in reversed(range(4)) if not r>>i&1]
            v=action(word,15-r+16*h,a,b)
            assert {m//16:x for m,x in v.items() if m%16==r and x}=={h:a**4}
    print("source amplitude",a,"bath matrix columns",16,"pilot and four signal orientations OK")
