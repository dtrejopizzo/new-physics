from fractions import Fraction as R
from math import factorial
N,k=100000,93600
P,T=R(2,7),R(3,5)
C=R(3,8)*4*R(4,25)/R(14,25)+R(1,8)*4*(R(4,5)+R(2,5))
assert C==R(36,35) and C-P-T==R(1,7)
J0=k*T+(N-k)*P
J1=N*R(131,225)
J2=J0+(N-k)*(C-P-T)
assert sum(R(200**i,factorial(i)) for i in range(201))>2*10**80
eps=R(1,10**30)
for h in [R(1,200),R(2,10**10)]:
    v=h*h
    def lower(J):
        return (1-R(40,10**80))**2/(J+1/v)-1600*v*eps
    def upper(J,minimum,singles,pairs):
        L=R(singles+32*pairs,6)
        V=R(singles+64*pairs,2)
        b=1/(J+1/v)
        cross=minimum*v*(1-R(40,10**80))-3*L*v*v
        second=J+V*v+J**2*v+6*J*L*v*v+15*L**2*v**3
        return v-2*b*cross+b*b*second+1600*v*eps
    a=lower(J0)-upper(J1,J1-39*R(131,225)/R(117,125),N,0)
    b=lower(J1)-upper(J2,J2,2*k-N,N-k)
    print(h,J0,J1,J2,int(a*10**40),int(b*10**40))
    assert h!=R(1,200) or b>R(6,10**8)
    assert min(a,b)>(R(1,10**8) if h==R(1,200) else R(1,10**37))
