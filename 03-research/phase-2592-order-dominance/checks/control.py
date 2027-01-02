from fractions import Fraction as F
from itertools import product
I=(1,0,0,1)
X=(0,1,1,0)
Z=(1,0,0,-1)
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def word(u,rev):
    z=Z if u[0] else I
    x=X if u[2] else I
    return mul(x,z) if rev else mul(z,x)
def edge(u,v,rev,p):
    a,b,c,d=word(v,rev)
    A,B,C,D=mul((a,c,b,d),word(u,rev))
    return (1-p+p*A)*(p+(1-p)*D)-p*(1-p)*B*C
for p in [F(3,5),F(99,100),F(3,4)]:
    for u,v in product(list(product(range(2),repeat=3)),repeat=2):
        if sum(u)!=sum(v): continue
        sign=(-1)**((u==(1,0,1))+(v==(1,0,1)))
        assert edge(u,v,False,p)==sign*edge(u,v,True,p)
        if u!=v:
            pair=tuple(i for i in range(3) if u[i]!=v[i])
            assert edge(u,v,True,p)=={(0,1):2*p-1,(0,2):2*p*(1-p),(1,2):0}[pair]
e=F(1,10)
w=e*e/2
x,y=F(16,25)*(2*p-1),F(16,25)*2*p*(1-p)
triple=w**3*x*x*(2-x*x/2)/(4-x*x-y*y)
old=triple+w*w*(e-w)*x*x/2
new=old+w*w*(1-e)*x*x/2
assert 9<new/old<10
print('first diagonal ratio',new/old,'passive event ratio',1/e)
