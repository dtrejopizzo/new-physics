"""Integer commutator rows, exact sparse right inverses on the range."""
from fractions import Fraction as F
from itertools import product
def audit(n):
    support=[sum(v<<(4*i) for i,v in enumerate(s)) for s in product((0,1,2,4,8,3,12),repeat=n)]
    def sign(x,k):
        return (-1)**(bin(x&((1<<k)-1)).count("1"))
    for imag in (0,1):
        piv={}
        norm={}
        for x in support:
            for y in range(16**n):
                if bin(y).count("1")+1!=bin(x).count("1"):continue
                for i in range(n):
                    row={}
                    def put(a,b,v):
                        if imag and a==b:return
                        if a>b:
                            a,b=b,a
                            if imag:v=-v
                        row[a,b]=row.get((a,b),0)+v
                    for k in (4*i,4*i+2):
                        if x>>k&1:put(y,x^(1<<k),sign(x,k))
                        if not y>>k&1:put(y^(1<<k),x,-sign(y,k))
                    row={k:F(v) for k,v in row.items() if v}
                    price=F(1)
                    while row:
                        k=min(row)
                        c=row[k]
                        if k not in piv:
                            piv[k]=({j:v/c for j,v in row.items() if j!=k},price/abs(c))
                            break
                        r,b=piv[k]
                        del row[k]
                        price+=abs(c)*b
                        for j,v in r.items():
                            row[j]=row.get(j,0)-c*v
                            if not row[j]:del row[j]
        for k in sorted(piv,reverse=True):
            r,b=piv[k]
            norm[k]=b+sum(abs(v)*norm.get(j,0) for j,v in r.items())
        print(n,imag,len(piv),max(norm.values()))
        assert 2*len(piv)*max(norm.values())**2*2*25**n<=10**16
for n in (1,2):audit(n)
assert 4*1000+1296*2*8*5<800000
assert 6+20+7*4==54 and 6+7*3==27
gap=20*F(3,10)*F(27,10)/480
radius=gap**2/(4*27*20*10**28)
assert radius>F(1,10**35)
print("sufficient radius",radius)
