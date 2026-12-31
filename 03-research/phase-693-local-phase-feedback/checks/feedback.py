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
    assert H*span*den*q**33333<1
# Machin identity, alternating bounds
def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
lo=16*atan(5,8)-4*atan(239,9)
hi=16*atan(5,9)-4*atan(239,8)
target=F(48,49)
upper=1-(lo/12)**2/6+(lo/12)**4/120
assert upper**2<target
for m in (16,):
    x=hi/13
    bound=(1-x*x/6)**2*(1-2*(x/m)**2)
    assert bound>target
    print('visibility lower ppm',int(u*bound*10**6))
assert 1-(2*hi/32)**2/2>target
z=2*lo/31
assert 1-z*z/2+z**4/24<target
print('12-bin upper ppm at .98',1+int(u*upper**2*10**6))
certify(F('.92'),F('3.17'),1600,1000,10**16)
