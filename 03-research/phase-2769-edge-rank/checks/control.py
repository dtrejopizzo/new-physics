from fractions import Fraction as F
from math import factorial as fac, comb
N=90
S=10**32
p=F('3.1415926535897932384626433832795028841971')
def arc(k):
    return sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(40))
assert abs(16*arc(5)-4*arc(239)-p)+F(20,5**81)<F(1,10**39)
assert 4*F(7**91,fac(91))+2*3**7*(F(5**100,fac(100))+F(2,10**39))+10*3**7*F(1,10**39)+F(91,S)<F(1,10**28)
def profile(j):
    t=[(-1)**k*(p*j/2)**(2*k)/fac(2*k) for k in range(50)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(N+1)]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(N+1)]
A,B=map(profile,(1,3))
def mul(x,y):
    a,b=x;c,d=y
    z=(a*c,a*d,b*c,b*d)
    return min(z),max(z)
def row(C,d):
    ans=[]
    for k in range(2):
        a=b=0
        for i in range(N+1):
            t=sum(C[n]*(-1)**((n-i)//2) for n in range(i+k,N+1,2))
            u,v=mul((t,t),d[i])
            a+=u;b+=v
        ans.append((a-10**38,b+10**38))
    return ans
def test(l,r):
    d=[(S,S)]
    for n in range(N):
        a,b=mul((l,r),d[n])
        u,v=d[n-1] if n else (0,0)
        den=S*(n+1)
        d.append(((-2*b-(n-1)*S*v)//den,-((2*a+(n-1)*S*u)//den)))
    x,y=row(A,d);z,w=row(B,d)
    a,b=mul(x,w);c,e=mul(y,z)
    return max(a-e,c-b)
todo=[(S//10000,S//4)]
g=S**4
count=0
while todo:
    l,r=todo.pop()
    t=test(l,r)
    if t<=S**4//10**9:
        assert r-l>10**19,(l,r,t)
        m=(l+r)//2
        todo.extend([(l,m),(m,r)])
    else:
        g=min(g,t)
        count+=1
print('intervals',count,'absolute cross determinant times 1e9 exceeds',g*10**9//S**4)
