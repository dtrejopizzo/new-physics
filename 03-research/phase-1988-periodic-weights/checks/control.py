from fractions import Fraction as F
r=[F(2,3)]*4+[F(3,8)]*4
u=[F(1)]
for x in r:
    u.append(u[-1]*x)
z=u.pop()
assert z==F(1,256)
first=(1-z)/sum(u)
H=first**2*sum(x*x for x in u)/(1-z*z)
assert first==F(20655,56344) and H==F(3041205735,12748189193)<F(1,3)
for name,w in [('dyadic',[F(1,2)]),('periodic',r)]:
    C=F(1,2)
    n=40
    for i in range(len(w)):
        q=1
        for j in range(n):
            q*=w[(i+j)%len(w)]
            C-=3*q*q/((2+q*q+2*q**4)*len(w))
    lo=C-F(3,2)*F(4,9)**(n+1)/(1-F(4,9))
    assert lo>0 if name=='dyadic' else C<0
    a=lo*10**10//1
    assert C*10**10<a+1
    print(name,a,'< 10^10 C <',a+1)
