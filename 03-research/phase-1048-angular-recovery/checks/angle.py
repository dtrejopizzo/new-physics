from fractions import Fraction as F
q=F(139,4000000)
assert 4*q*100000*F(2,7)<4*(1-2*q)**2-F(1,1000)
for n,k in [(95,10**6),(134,10**8)]:
    p=F(n,4000000)
    a,b=q*(1-p),p*(1-q)
    assert a+b>F(1,k) and (a+b-F(1,k))**2>4*a*b
    print(n,'mean squared fidelity deficit and entropy drop above',F(1,k))
