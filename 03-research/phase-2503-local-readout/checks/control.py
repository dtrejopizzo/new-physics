from fractions import Fraction as F
from math import comb
def low(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k)),b**n)
def expminus(x):
    assert x>0
    a=t=F(1)
    for i in range(1,61):
        a*=x/i
        t+=a
    return 1/t
def shortage(mu,k):
    assert mu>k
    return expminus((mu-k)**2/(2*mu))
layers=[]
for t in range(1,9):
    edges=([8-t] if t<=7 else [])+([10-t] if t>=3 else [])
    assert all(1<=i<=7 for i in edges)
    assert len({j for i in edges for j in (i,i+1)})==2*len(edges)
    layers.append(edges)
assert sum(map(len,layers))==13
e,s=F(95,100),F(95,100)
assert F(96,100)*F(99,100)>e
x=(1-e)*(1-e*s)
p=4*e**10*s/81
d=F(64,10**6)
assert 2*d/(e**6/18)<F(4,1000)
assert 2*F(1,5)**2 < F(39,40)**2*(1-F(956,1000)**2)
assert F(66,1000)*F(998,1000)-d/p>F(63,1000)
q=F(1,2)+(F(237,10000)-F(1,2))/(1+4*x)
q+=3*F(1,100)*(1-e*s)+F(2,1000)+d/p
assert q<F(41,1000)
a=low(2000,103,F(63,1000))
b=1-low(2000,103,F(41,1000))+4*expminus(150*F(196,1000)**2)
b+=2*shortage(10000*(e**6/18-d),300)
b+=shortage(80000*(p-d),2000)
print(layers)
print('Upper bounds per million',a*10**6//1+1,b*10**6//1+1)
assert max(a,b)<F(1,20)
