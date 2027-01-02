from fractions import Fraction as F
for r in [F(0),F(1,4),F(1,2)]:
    def info(u):
        return sum((s*u/4)**2/((1+s*r*u/2)/2) for s in (-1,1))
    late=info(F(1))
    assert late==1/(4-r*r)
    for x,y in [(F(1),F(0)),(F(3,5),F(4,5)),(F(1,3),F(2,3))]:
        assert (info(x)+info(y))/2<=late/2
    print(r,late,late/2)
