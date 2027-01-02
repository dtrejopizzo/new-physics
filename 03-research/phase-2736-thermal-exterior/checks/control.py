from fractions import Fraction as F
from itertools import product
words=list(product(range(2),repeat=4))
def prob(x):
    a,b=sum(x[:2]),sum(x[2:])
    if not a*b:return F(0)
    return F(3,32) if a==b==1 else F(3,8) if a==b==2 else F(1,16)
def hit(y):
    return y[0]+y[2]==1 and y[1]+y[3]==1
def rate(u,t):
    val=F(0)
    for x in words:
        for m in words:
            if hit([x[i] if m[i] else u[i] for i in range(4)]):
                val+=prob(x)*t**sum(m)*(1-t)**(4-sum(m))
    return val
assert sum(map(prob,words))==1
t=F(99,100)
den=max(rate(u,t) for u in words)
lower=(t*t*F(3,16))**2/den
print(den,lower,16*lower)
assert den==rate((0,0,0,0),t)==F(37763253,200000000)
assert 16*lower>F(286,100)
for eps in [F(1,100),F(1,50)]:
    L=((1-eps)*t*t*F(3,16)-eps)**2/((1-eps)*den+eps)
    U=(1-eps)/16+eps
    print(eps,L,U,L/U)
    assert L>U
assert L/U>F(153,100)
