from fractions import Fraction as F
def law(v,t2):
    a=F(1,4)
    return a,a,a+v*t2,a-v*t2
for i in range(1,51):
    b=F(i,100)
    for j in range(1,51):
        d=F(j,100)
        p=law(b,F(1,4))
        q=law(b*(1+d),F(1,4))
        assert sum(p)==sum(q)==1 and min(p+q)>0
        assert p==law(b*(1+d),1/(4*(1+d)))
        assert sum((x-y)**2/x for x,y in zip(p,q))<=b*b*d*d
print("2500 scale collisions and calibration bounds verified")
