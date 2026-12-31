from fractions import Fraction as Q
def floor6(x):
    return (10**6*x).__floor__()
def ceil6(x):
    return -floor6(-x)
for n,d,expected in [
 (91,100,(1128668,1164768,1177469,30993)),
 (95,100,(1069306,1095642,1137465,24036)),
 (99,100,(1013437,1019844,1101992,6282)),
 (999,1000,(1001334,1001999,1094563,663)),
 (9999,10000,(1000133,1000200,1093831,67))]:
    l=Q(n,d)
    F=lambda x:(11-4*x+20*x*x)/27
    k=(1+2*l)/12
    z=4*(1-k)/9
    r=F(l)/2-z
    den=4*k*((1-k)*z+(l-k)*r)
    B=den/F(l)**2
    K=Q(9,8)*(1-l*l)*(2*r/l/F(l))**2
    f=K/(B+K)
    assert B/(1-f)==K/f
    A=(20*l*l+2*l)/(11+2*l)
    sep=(A+1)**2/(4*A*A*F(l/A))
    assert F(l)*sep-1==(20*l*l-11)**2/(864*l*l)
    assert K/B/(F(l)*sep-1)==Q(4,3)*(1-l*l)/den<1
    upper=1/(1-f)/F(l)
    if d==1000:
        assert K/B<Q(67,100000)
        assert upper<Q(1002,1000)<Q(480,479)<Q(192,191)
    row=(floor6(1/F(l)),ceil6(upper),floor6(sep),ceil6(f))
    assert row==expected
    print(l,'outward millionths',*row)
