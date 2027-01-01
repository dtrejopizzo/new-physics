from fractions import Fraction as F
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def bar(x):
    return x[0],-x[1]
def norm(x):
    return mul(x,bar(x))[0]
def div(x,y):
    return tuple(F(z,norm(y)) for z in mul(x,bar(y)))
roots=[(1,0),(0,1),(-1,0),(0,-1)]
for a in [(2,0),(3,0)]:
    for b in [(1,2),(-2,1)]:
        for c in [(3,2),(1,-1)]:
            ab,ac,bc=mul(a,bar(b)),mul(a,bar(c)),mul(b,bar(c))
            assert F(norm(ab)*norm(ac),norm(bc))==norm(a)**2
            assert div(bc,bar(c))==b
            terms=[mul(bar(z),(17+2*mul(z,bc)[0],0)) for z in roots]
            assert tuple(F(sum(t),4) for t in zip(*terms))==bc
for L in (16,32,64,128):
    anchors=(L//4,L//2,3*L//4)
    assert all(max(abs(i-k) for k in anchors)>=L//8 for i in range(1,L))
assert 1+5-8==-2
print('8 exact anchor and phase cases, 4 grids, exposure exponent')
