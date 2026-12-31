from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
for k in range(1,1025):
    t=k
    cover=[]
    while t:
        d=t&-t
        cover.append((t-d,t))
        assert t//d%2 and t<=k<t+d
        t-=d
    assert sum(y-x for x,y in cover)==k
    for j in range(11):
        d=1<<j
        assert sum(1 for t in range(d,k+1,2*d))<=F(k,2*d)+F(1,2)
print('1024 prefix decompositions')
N=100000
def risk(m,B,w):
    p=2*F(22,7)*m/F(10**7)
    miss=F(1,2**m)+F(1,4**m)
    loss=miss+p*(B-1)+up(F(1,N))
    d=B
    while d<N:
        count=F(N,2*d)+(1+(N-1)*p)/2
        loss+=count*(F(d,w)+min(1,d*p)*w)/N
        d*=2
    return loss
for m in (7,8,9,10,11,12,14):
    y,B,w=min((risk(m,1<<j,w),1<<j,w) for j in range(7,12) for w in range(300,501,5))
    print('pulse',m,'leaf',B,'variance',w,'loss ppm ceiling',int(y*10**6)+1)
