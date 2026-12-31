from fractions import Fraction as Q
from math import factorial
def tail(x):
    x=Q(x)
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(55))
u=Q(1,10)
c=5*u*u/9
eps=Q(1,22000)
eta=Q(4,5)
R=eta**2/2
F=eta**2/3
cut=Q(160,10000)
noise=Q(11,10)*u*6*eps
null=u**2*F/(16*(u-c*Q(21,16)))+noise
good=-u*R/16+c*Q(17,256)*R+noise
bad=u/16+c*Q(21,256)+noise
for name,x in [('passive',88000*(u*cut-null)),('score',88000*(-u*cut-good)-1000*(bad-good))]:
    print(name,x//1,-(-tail(x)*10**9//1))
assert tail(10)<eps and 3*R<=1
assert 4*tail(88000*(u*cut-null))<Q(4,100000)
assert tail(88000*(-u*cut-good)-1000*(bad-good))+tail(80)+tail(Q(25,2))+tail(Q(19,2))<Q(8,100000)
assert R/F==Q(3,2)
print('score and audit miss ppb ceiling',-(-(tail(88000*(-u*cut-good)-1000*(bad-good))+tail(80)+tail(Q(25,2))+tail(Q(19,2)))*10**9//1))
