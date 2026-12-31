from fractions import Fraction as F
n=50000
B=F(10125,2546)
def certificate(P):
    b=F(11,7*P)+F(2,P*(P-1))
    h=F(8,(P-1)**2)
    assert b<1 and 2*h<1
    t=n*(h*b*b/(2*(1-b*b))+h*h/(1-2*h))
    if t>=1:
        return False
    chi=t/(1-t)
    L2=2400
    cap=F(396,100)
    # U <= 3.94 + sqrt(chi * L2 * U)
    if (cap-F(394,100))**2<=chi*L2*cap:
        return False
    assert B*(1-cap/L2)**2>cap
    return True
for P,expected in ((12,False),(3000,False),(3200,True)):
    assert certificate(P)==expected
    print('period',P,'sufficient test',expected)
print('at 3200: independent scaled risk > 3.94')
