from fractions import Fraction as F
def complement(x):
    phase=1
    for j in reversed(range(4)):
        phase*=(-1)**bin(x & ((1<<j)-1)).count("1")
        x^=1<<j
    return x,phase
def z(x): return 1-2*(x&1)
def column(x,r):
    # On the middle sector these integer columns carry a common 1/sqrt(2).
    if bin(x).count("1")!=2: return {x:1}
    y,h=complement(x)
    return {x:1,y:r*z(y)*h}
for x in range(16):
    for y in range(16):
        total=0
        for r in (-1,1):
            u,v=column(x,r),column(y,r)
            norm=2 if bin(x).count("1")==2 else 1
            assert sum(u[a]*v[a] for a in u.keys()&v.keys())==norm*(x==y)
            total+=F(r*sum(z(a)*u[a]*v[a] for a in u.keys()&v.keys()),2*norm)
        a,h=complement(y)
        assert total==h*(x==a and bin(y).count("1")==2)
v=F(255,256)*F(199,200)
assert v>F(99,100)
assert (F(1,80000)+(1+F(1,64))*(1-F(99,100)**2)/10000)/F(99,100)**2<F(15,10**6)
print("256 entries and both unitaries checked; visibility >=",v,"; FR4 threshold passes")
