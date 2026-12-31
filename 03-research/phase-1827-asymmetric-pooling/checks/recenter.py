"""Exact budgets for recentered first modes."""
from fractions import Fraction as F
for rho,L,eps in [(F(143,200),8,F(1,10**7)),(F(997,1000),F(41,10),F(1,10**6))]:
    assert 4*eps<(F(18,25)-rho if L==8 else 1-rho)**2
    if L==8:
        assert F(1,1000)**2>=eps
        assert F(1,32)*F(16,25)+F(1,1000)<F(23,1000)
        assert 10*F(23,1000)**2<(F(1,5)-1/L)**2
    else:
        assert 10*F(1001,1000)*eps<(F(1,4)-1/L)**2
    T=F(3,10)
    g=F(4,15)
    a=F(12,25)
    D=g*F(16,25)/rho
    assert 5*D<F(11,10)**2
    r=5*T*F(146,100)**2*D
    u=(F(4,5)+F(11,10)*T)**2+10*D*T*(1-T)
    price=L*L*(10*u+5*r*(u+a)/(g*F(2,25)))
    assert price*eps/(1-eps)<g/50
    print("ratio floor",rho,"inverse",L,"margin",g/50-price*eps/(1-eps))
M=1+F(1,4)*2*10*F(9,4)
assert 100*(F(9,4)+F(19,6))+74*M*F(9,4)*F(17,6)<7000
d=F(4,15)/F(18,25)
assert 100*(50000+7000**2)*20*d<200000**2
assert 50*2*100*1000*F(9,4)+50*128000**2+4*200000**2*1125<2*10**14
print("column derivative and aggregate budget OK")
