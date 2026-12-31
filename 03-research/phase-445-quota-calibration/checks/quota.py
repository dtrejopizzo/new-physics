from fractions import Fraction as F
a=F(853,1000)*F(623,1000)
aa=F(854,1000)*F(624,1000)
b=F(853,1000)*F(900,1000)
bb=F(854,1000)*F(901,1000)
A=2/aa
B=2/bb
h=F(1022,1000)
s=2*h/3
x=(2/a-s)**2/(A+B)
y=(2/b+s)**2/(A+B)
res=h**3/9/min(A*B,(A-h)*(B+h))
N=5555
d=F(1,10000)
e=5*F(22,7)*d+F(1,1000)
for R in (30,):
    L=R-1-d
    p=F(314,100)
    beta=F(2,9)
    loss=1/(4*p*p*beta**3*L**3*(1-1/(16*beta**2*L**2))**2)
    z1=F(2,7)*F(16,25)*(1-aa*h/2)-loss-e
    z3=F(2,7)*F(16,25)-loss-e
    n1,n3=465,665
    branches=14
    for z,n in [(z1,n1),(z3,n3)]:
        mu=N*z*(1-F(2,branches))
        assert mu>n and (mu-n)**2/(2*mu)>12
    m=max(1/(A-h),1/B)
    q=1-F(2,branches)
    D=N*q*max(x/n1,y/n3)*(1+m)*(2*e+loss)
    V=x*x/n1+y*y/n3+2*m*max(x/n1,y/n3)*D
    root=F(1,10)
    assert root**2>=V
    risk=4*((root+F(32,1000)+res+D)**2)
    print('drift variance risk',*[-(-w*10**6//1) for w in (D,V,risk)])
for P in (900,1350,1800):
    M=P-64
    c=3*F(183,2)/(16*p**2*beta**3*(M*M-1/(16*beta**2))**2)
    tv=49995*(24**2+F(16,3))*c
    short=18/F(27,10)**12
    print(P,*[-(-w*10**6//1) for w in (tv,risk+2*tv,risk+2*tv+F(2,3)*short)])
# Couple two masks differing only in the joint law of two fixed branches.
# Ideal distinct edge probability, before branch assignment, plus skew.
hit=(F(2,49)*(1+bb)+e)/branches**2
clear=1-2*F(1,25)*hit
# likelihood-independent coupling survives N attempts
sep=1-clear**N+2*tv
assert sep<F(17,100)
print('test TV in millionths',-(-sep*10**6//1))
