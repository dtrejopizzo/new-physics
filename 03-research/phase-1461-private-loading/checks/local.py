from fractions import Fraction as Q
from math import comb, factorial
def tail(x):
    x=Q(x)
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
for L in range(2,13):
    for n in range(2*L+1):
        for a in range(max(0,n-L),min(n,L)+1):
            b=n-a
            dim=comb(L,a)*comb(L,b)
            assert comb(2*L,n)*comb(n,a)*comb(2*L-n,L-a)==dim*comb(2*L,L)
            if n==L:
                diff=sum((-1)**(L-r)*comb(L,r)*(r==a) for r in range(L+1))
                assert Q(diff,dim)==Q((-1)**b,comb(L,b))
eps=Q(1,22000)
R=Q(16,75)
D=R*(1-eps)**2
V=R*(1+4*eps+eps**2)
u=Q(3,25)
c=5*u*u/9
cut=Q(1,100)
null=Q(11,10)*u*6*eps+u*u*R/(32*(u-c*Q(21,16)))
good=-u*(2*D-V)/16+c*Q(17,256)*V
bad=u/16+c*Q(21,256)
assert R+V<1
print('error ceilings ppb')
for name,p in [('passive',4*tail(88000*(u*cut-null))),('missed defects',tail(Q(1000,10)*Q(1,2)**2/2)),('low count',tail(80)),('audit rejection',tail(25*(2*Q(69,100)-1))),('score miss',tail(88000*(-u*cut-good)-1000*(bad-good)))]:
    print(name,-(-p*10**9//1))
    assert p<Q(1,10000)
assert tail(Q(10))<eps
assert sum(Q(1,j*2**j) for j in range(1,10))>Q(69,100)
