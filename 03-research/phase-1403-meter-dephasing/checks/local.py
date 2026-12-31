from fractions import Fraction as F
from math import comb
m=255
q,J,K,H,v,s=F(211,1600),F(32413,181600),F(3,2),F(900,271),F(49,50),F(199,200)
def gray(j):
    return j^(j>>1)
def split(j):
    return (gray(j//2)<<1)+(j%2)
def weights(code,l):
    table=[0]*9
    assert sorted(code(j) for j in range(256))==list(range(256))
    for j in range(256):
        assert code(j)^code(m-j)==code(m)
    for j in range(m-l+1):
        table[bin(code(j)^code(j+l)).count('1')]+=comb(m-l,j)
    assert sum(table)==2**(m-l)
    return [F(t,2**(m-l)) for t in table]
def evaluate(w,z):
    return sum(t*z**i for i,t in enumerate(w))
for code in (int,gray,split):
    f,g=weights(code,1),weights(code,2)
    if code==split:
        assert f[1]==f[2]==F(1,2) and g[1]==1
    if code==gray:
        assert f[1]==g[2]==1
    for b,j,L in [(2500,105,300000),(2500,105,500000),(2500,115,1000000),(4000,122,1000000),(5000,146,2000000)]:
        a=F(1,j)
        z=1-F(b,L)
        A,D=evaluate(f,z),evaluate(g,z)
        u=a*a*b*J
        x=1-a*a*(K/3+b*J+2*K*H)
        y=1-K*m*a*a/2
        assert 0<u<F(1,2) and min(x,y)>0 and 100000%b==0
        X=s*J/q*A*A*x*x/(1/(m*v*v*u)+F(m-1,m)*((1-D)/(2*u)+D))
        Y=s*J/q*v*v*y*y/(1+2*K*H*m*a*a)
        print(code.__name__,b,j,L,'ppm floors',X*10**6//1,Y*10**6//1)
    b=2500
    a=F(1,105)
    u=a*a*b*J
    x=1-a*a*(K/3+b*J+2*K*H)
    def passes(L,upper):
        t=F(b,L)
        z=1-t+t*t/2-t**3/6+t**4/24-(0 if upper else t**5/120)
        A,D=evaluate(f,z),evaluate(g,z)
        return s*J/q*A*A*x*x>1/(m*v*v*u)+F(m-1,m)*((1-D)/(2*u)+D)
    lo,hi=100000,2000000
    assert not passes(lo,True) and passes(hi,False)
    while hi-lo>2:
        mid=(lo+hi)//2
        if passes(mid,False):
            hi=mid
        elif not passes(mid,True):
            lo=mid
        else:
            break
    assert hi-lo<=2 and not passes(lo,True) and passes(hi,False)
    print(code.__name__,'certificate crossing in slots',lo,hi)
