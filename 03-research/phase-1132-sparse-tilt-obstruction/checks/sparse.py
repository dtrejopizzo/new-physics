from fractions import Fraction as F
for d in (4,8,16,32,64,128):
    m=d*d
    u=F(1,d**3)
    xi=F(4*(d-1),3*d**5)
    eta=xi+F(4,3)*u*(4+m+F(m+1,2))
    assert 2<eta*d<4
    assert xi/(2*d*u)<1/F(d*d)
    assert (u/d)*m*d/eta>F(1,4)
    assert F(2,16)<F(1,4)
    print(d,xi/(2*d*u),u*m/eta)
