from fractions import Fraction as F
ratios=[F(2)**j for j in range(-8,9)]
for u in ratios:
    for v in ratios:
        den=(1+u)*(1+v)
        g2=u*v/den**2
        for a,t in [(0,1),(1,0),(1,1)]:
            assert (a+u*v*t)/den/g2>=a+t
        if u==v:
            for a,t,s in [(1,0,0),(0,1,0),(0,0,1)]:
                assert (a+u*s+u*u*t)/den/g2>=a+t+4*s
for j in range(1,101):
    eps=F(1,4**j)
    r=F(1,16*2**j)
    assert eps/r/eps==16*2**j and r<=F(3,16)
print('289 ratio pairs, 51 common-ratio components and 100 scales passed')
