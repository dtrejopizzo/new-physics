from fractions import Fraction as F
from math import factorial
R,e=F(15,100),F(98,100)
q=e*F(99,100)
N=40000
a=(1-e)/e
for t,w,z in [(0,0,0),(F(1,25),F(18,1000),F(9,1000))]:
    m=(1-z)*(1-w/2-2*R/3-8*t)
    H=R+F(1,3)*R**2+4*t
    J=4-(1-R)**2*(1-t*t)+3*H*H
    for p in (F(47,100),F(1,2),F(53,100)):
        M=q*q*(1-p)**2
        S=q*q*(1-e*p+e*p*a*a)**2
        delta=F(1,8)
        x=N*(delta*M/(1+a))**2
        tail=1/sum(x**i/factorial(i) for i in range(48))
        risk=2*S*J/((1-delta)*M*m)**2+4*N*R*R*tail
        print(t,p,'scaled risk upper thousandths',int(risk*1000)+1,'tail ppt upper',int(tail*10**12)+1)
        # First-order cost at zero for the ideal terminal.
        if t==0:
            print('center scaled limit floor thousandths',int(6000*S/(M*M)))
        assert risk < (148 if t else 55)
