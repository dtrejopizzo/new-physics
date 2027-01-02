from fractions import Fraction as F
for i in range(1,200):
    s=F(i,400)
    p=2*s/max(2*s+2,4*s+F(3,2))
    g=4*s/min(8*s+1,6*s+F(3,2))
    assert p/g==((8*s+1)/(4*s+4) if i<=100 else (6*s+F(3,2))/(8*s+3))
    assert 0<p<g<1
    if i==100:
        assert p==F(1,5) and p/g==F(3,5)
for a in range(1,33):
    b=F(a,64)
    for k in range(1,33):
        u=F(k,64)
        assert b/4==b*(1+u)/(4*(1+u))
        assert (1-b)/4>=F(1,8)
        assert b*(1+u)<=1
print('199 rate comparisons and 1024 pilot collisions passed')
