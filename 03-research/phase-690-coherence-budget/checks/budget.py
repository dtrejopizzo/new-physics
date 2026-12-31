from fractions import Fraction as F
from itertools import product
u=F(49,50)
def rows(clocks,b,eff=u,tag=u,survive=u,contrast=F(43,125),match=F(99,100)):
    s,t,h=clocks
    x=2*(b-3)/(3+b*b)
    r,z=1+x,1-b*x
    assert 3*r*r+z*z==4 and 0<z<1<r
    for test,a in product(range(2),repeat=2):
        row=[F(0)]*4
        for m,e in product(range(2),repeat=2):
            prob=(s if a!=m else 1-s)*(t if e!=m else 1-t)
            link=survive if (a,m,e)==(0,1,0) else F(0)
            keep=link*match if test else link
            hit=tag*tag*(keep+(1-link)/(4 if test else 8))
            weight=hit
            if test:
                win=hit/2+keep*tag**2*eff**2*contrast
                weight=win/r+(hit-win)/z
            row[2+e]+=prob*weight
            row[e]+=prob*(1-hit)*(1-h)
            row[1-e]+=prob*(1-hit)*h
        yield row
def apply(M,v):
    return [sum(a*b for a,b in zip(row,v)) for row in M]
def certify(s,b,ppm,H,den,floor=F(99,100)):
    M=list(rows([s]*3,b,match=floor))
    v=[10**16]*4
    for _ in range(120):
        y=apply(M,v)
        v=[int(j*10**16/y[0]) for j in y]
    q=1-F(ppm,10**6)
    assert all(y<=q*x for y,x in zip(apply(M,v),v))
    for clocks in product((s,s+F(1,10000)),repeat=3):
        for args in product((u,F(1)),(u,F('.9801')),(u,F(1)),(F(43,125),F(7,20)),(floor,F(1))):
            w=apply(rows(clocks,b,*args),v)
            assert all(y<=q*x for y,x in zip(w,v)),(s,clocks,args)
    span=F(max(v),min(v))
    print(s,b,ppm,H,den,v)
    assert H*span*den*q**31066<1
from math import comb
def low(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,i)*a**i*(b-a)**(n-i) for i in range(k+1)),b**n)
def ceilppm(x):
    return -(-10**6*x//1)
print(ceilppm(low(3000,16,F(1,98))),ceilppm(1-low(3000,16,F(1,400))))
print(ceilppm(1-low(3400,400,F(9,100))))
assert 3400*2+31066*3<=100000
certify(F('.84'),F('3.10'),400,100,500)
certify(F('.8'),F('3.06'),150,10,9)
for k in (5,6):
    print(k,ceilppm(low(6000,k,F(1,392))),ceilppm(1-low(6000,k,F(1,4000))))
assert F('.98')**4*F('.99')>F('.91')
assert F('.98')**2*F('.98')>F('.91')
assert 1-8*F(1,392)==F(48,49)
assert low(6000,5,F(1,392))<=F(2236,10**6)
assert 1-low(6000,5,F(1,4000))<=F(4450,10**6)
assert 1-low(3400,400,F('.09'))<=F(1,10**6)
print("single probe shortage ppm",ceilppm(1-low(6800,800,F('.09'))))
assert 1-low(6800,800,F('.09'))<=F(1,10**6)
