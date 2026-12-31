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
s=F('.92')
b=F('3.17')
def combined(delta,clocks,args,p,probe,discount,match=F('.99')):
    contrast=max(F('.05'),F('.344')-F('.297')*delta-F('1.176')*p)
    S,T,_=clocks
    change=S*(1-T)+(1-S)*T
    for i,row in enumerate(rows(clocks,b,*args,contrast=contrast,match=match)):
        alt=[1-change,change] if i%2==0 else [change,1-change]
        yield [(1-probe)*x+probe*y*(1-discount*F('.91')*p) for x,y in zip(row,alt+[0,0])]
N=33333
rate=F('.2')
v=[10000000000000000,10028787043520494,9975616266295379,10098619655267204]
q=1-F(1100,10**6)
count=0
corners=[(0,0),(0,F(1,4)),(0,1),(1,0),(1,1),(F(98,99),0)]
slope=F(0)
for clocks in product((s,s+F(1,10000)),repeat=3):
    for args in product((u,F(1)),(u,F('.9801')),(u,F(1))):
        for m,(delta,p) in product((F('.99'),F(1)),corners):
            y=apply(combined(delta,clocks,args,p,rate,F('.75'),m),v)
            for a,x in zip(y,v):
                if delta:slope=max(slope,(a/x-q)/delta)
                else:assert a<=q*x
            count+=1
print(count,slope)
assert slope<F('.0211')
for limit,den in [(F('.02'),20000),(F('.01'),10**7),(F('.005'),10**8)]:
    assert 1000*4**4*F(max(v),min(v))*(q+F('.0211')*limit)**N< F(1,den)
    print(limit,den)
assert F('.98')*(1-2*F(1,98))==F('.96')
assert 3**4*(1-rate*F('.91')*F(2,3)/392)**N<F(3,1000)
from math import comb
assert comb(N,5)*(rate*F(1,10000))**5<F(11,10000)
