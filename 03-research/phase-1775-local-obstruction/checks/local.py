from fractions import Fraction as F
from math import comb,factorial
# Unnormalized vectors (a*)^n |0>.
def power(n,k):
    v={n:1}
    for _ in range(k):
        w={}
        for i,x in v.items():
            w[i+1]=w.get(i+1,0)+x
            if i:w[i-1]=w.get(i-1,0)+i*x
        v=w
    return v
for n in (0,1):
    norms=[sum(factorial(i)*x*x for i,x in power(n,k).items()) for k in range(4)]
    print(n,norms)
    assert norms==([1,1,3,15],[1,3,15,105])[n]
for j in range(4):
    c=sum((-1)**k*comb(3,k)*power(0,k).get(j,0)*power(j,3-k).get(1,0) for k in range(4))
    print(j,c)
    assert c==[6,-12,6,0][j]
for n in range(24):
    assert F(power(n,4)[n],12)-n-F(1,4)==F(n*(n-1),2)
assert 105<11**2 and 15<4**2 and 11+4*4+9==36
T=600
assert 1+F(6,T)+F(21+24,T*T)<2
assert F(4*16*22**2,12)+F(40,T)<3000
assert 3000+2*600*3000**2+3000*21+2*120<11_000_000_000
R=10**15
delta=12*(F(351,T**2)+F(717,T**3)+F(11_000_000_000,R))
risk=F(332,1000)+(F(18,1000)+10*delta)**2-(F(18,1000)+120*(F(351,T**2)+F(717,T**3)))**2
assert risk<F(3,8)
print('risk upper ppm',-int(-risk*10**6//1))
