from fractions import Fraction as F
def rows(s,k,L,j,bet,clocks=None,boost=None):
    # (1+x,1-bet*x) on 3 r^2 + t^2 =4
    x=2*(bet-3)/(3+bet**2)
    s,t,u=clocks or (s,s,s)
    eta=F(49,50)
    gain=eta**3
    for i in range(L+1):
        test=i>=k
        for a in range(2):
            row={}
            for b in range(2):
                for c in range(2):
                    base=(s if a!=b else 1-s)*(t if b!=c else 1-t)
                    p=F(1,2)
                    if (a,b,c)==(0,1,0):
                        p+=boost[test] if boost else gain*(F(172,500) if test else F(1,2))
                    for win in (0,1):
                        prob=base*(p if win else 1-p)
                        if test: prob/=1+x if win else 1-bet*x
                        skip=not win and not test
                        level=min(i+1,L) if win else max(0,i-j) if test else 0
                        for end in range(2):
                            mass=(u if c!=end else 1-u) if skip else int(end==c)
                            y=2*level+end
                            row[y]=row.get(y,0)+mass*prob
            yield row
from itertools import product
def certify(s,h,bet,ppm):
    mat=list(rows(s,3,3,3,bet))
    z=[10**15]*8
    for _ in range(130):
        u=[sum(b*z[a] for a,b in row.items()) for row in mat]
        z=[int(v*10**15/u[0]) for v in u]
    assert max(z)<2*min(z)
    for clocks in product((s,h),repeat=3):
        for boost in (None,(F(1,2),F(7,20))):
            for i,row in enumerate(rows(s,3,3,3,bet,clocks,boost)):
                assert sum(b*z[a] for a,b in row.items())<=(1-F(ppm,10**6))*z[i],(s,i,clocks,boost)
def grid(base,b,ppm):
    for i in range(base,10000,5):
        certify(F(i,10000),F(i+5,10000),F(b),ppm)
    print(base,b,ppm)
grid(9750,'3.09',510)
grid(9800,'3.11',780)
grid(9700,'3.07',295)
for ppm,root,den in [(295,32,200),(510,1000,10000),(780,1000,10**7)]:
    q=1-F(ppm,10**6)
    assert 2*root*den*q**33333<1
    print(ppm,'false alarm <= 1/',root**2,'miss < 1/',den)
