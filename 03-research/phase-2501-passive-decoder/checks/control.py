from fractions import Fraction as F
from itertools import product
from collections import Counter
labels=['B','C','X','Y','XY']
powers=Counter()
for s in product(labels,repeat=4):
    if all(sum(q in v for v in s)==1 for q in 'XY'):
        powers[2*s.count('C')+s.count('X')+s.count('Y')]+=1
assert powers=={0:4,2:24,4:36,6:16}
def reciprocal_exp(x):
    assert x>0
    term=total=F(1)
    for k in range(1,41):
        term*=x/k
        total+=term
    return 1/total
def shortage(mu,m):
    assert mu>m
    return reciprocal_exp((mu-m)**2/(2*mu))
u=F(1,20)
assert F(66,1000)/((1+u*u)**2*(1+4*u*u))>=F(65,1000)
assert F(1,2)+(F(277,10000)-F(1,2))/(1+4*u*u)<=F(33,1000)
t=F(3,10)
assert 1+t+t*t/2+t**3/6/(1-t/4)<F(27,20)
a=reciprocal_exp(2100*F(65,1000)*(1-reciprocal_exp(t))-98*t)
b=reciprocal_exp(98*t-2100*F(33,1000)*F(7,20))
b+=4*reciprocal_exp(110*F(23,100)**2)
b+=2*shortage(10000*F(9,10)**6/18,220)
b+=shortage(80000*4*(1-u)**10/81,2100)
assert max(a,b)<F(1,20)
print('Acceptance coefficients',sorted(powers.items()))
print('Upper bounds per million, false rejection and miss:',a*10**6//1+1,b*10**6//1+1)
