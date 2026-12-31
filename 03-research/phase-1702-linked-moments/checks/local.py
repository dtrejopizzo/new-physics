from fractions import Fraction as F
from math import prod
def cheb(n,x):
    a,b=1,x
    for _ in range(n):
        a,b=b,2*x*b-a
    return a
count=0
for i in range(1,20):
    l=F(i,20)
    for n,cosines in [(1,[1,-1]),(2,[1,0,-1]),(3,[1,F(1,2),F(-1,2),-1])]:
        xs=[(1+l-(1-l)*c)/2 for c in cosines]
        w=[prod(y/(y-x) for y in xs if y!=x) for x in xs]
        T=cheb(n,(1+l)/(1-l))
        assert sum(w)==1 and sum(map(abs,w))==T
        for j in range(1,n+1):
            assert sum(v*x**j for v,x in zip(w,xs))==0
        for a in (F(1,2),F(9,10)):
            B=min(a+(1-a)**2,a*(T+1)/(T-1))
            for p in (a,B):
                c=F(1,2)-(B-p)/(2*(1-p)**2)
                assert 0<=c<=F(1,2)
                assert p+2*(1-p)**2*(F(1,2)-c)==B
            extra=a-(B-a)*(T-1)/2
            assert extra>=0
            for sign,p in [(1,B),(-1,a)]:
                assert extra+(B-a)*sum(max(sign*v,0) for v in w)==p
            count+=1
risk=4*(F(64,9*40000)+F(1,97)**2+F(16,9)*(F(224,97)**2/38000+F(128,97)**2/22000))
assert 5*risk<F(1,64)
print('matched settings',count,'finite upper',risk,'single floor',F(1,64))
