from fractions import Fraction as F
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def transpose(a):
    return (a[0],a[2],a[1],a[3])
I=(1,0,0,1)
J=(0,-1,1,0)
Z=(1,0,0,-1)
for t in map(F,['0','1/100','1/3']):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    a=(c,-s,s,c)
    pair=(a,mul(J,a))
    for u in pair:
        b=mul(Z,u)
        assert mul(b,b)==I
        assert mul(mul(u,u),mul(b,b))==mul(mul(b,b),mul(u,u))
    for j in range(4):
        e=tuple(int(i==j) for i in range(4))
        def act(u):
            return mul(mul(u,e),transpose(u))
        avg=tuple(sum(v)/2 for v in zip(*map(act,pair)))
        assert avg==tuple(F(x+y,2) for x,y in zip(e,act(J)))
        assert mul(avg,Z)[0]+mul(avg,Z)[3]==0
    print(t,(2*c*s)**2,"four units passed")
