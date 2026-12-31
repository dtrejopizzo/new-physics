from fractions import Fraction as Q
from math import factorial
def tail(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
assert tail(Q(10))<Q(1,22000)
R=(Q(4,5)*(1-Q(1,22000)))**2/3
F=Q(16,150)
u=Q(3,25)
c=5*u*u/9
cut=Q(1,100)
tv=Q(1,1000)
noise=Q(11,10)*u*tv
null=u*u*F/(16*(u-c*Q(21,16)))+noise
alt=-u*R/16+c*Q(17,256)*Q(16,75)+noise
pol=2*tail(1000*(R-2*tv)**2/2)
for label,p in [('false positive',tail(98000*(u*cut-null))),('false negative',pol+tail(98000*(-u*cut-alt)))]:
    assert p<Q(1,100)
    print(label,'ceiling ppb',-(-p*10**9//1))
print('information floor ppm',R*10**6//1)
eps=Q(1,10**6)
assert eps*Q(271503,10**6)>Q(147507,10**12)
assert 100000*eps==Q(1,10)
