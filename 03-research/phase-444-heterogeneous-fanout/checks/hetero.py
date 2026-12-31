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
    V=x*x/n1+y*y/n3
    k=max(x/z1,y/z3)
    m=max(1/(A-h),1/B)
    bias=F(32,1000)+res+k*(1+m)*(loss+2*e)
    base=V+bias*bias
    shift=2*F(9,25)*F(2,branches)/F(16,25)*k*(1+m)*(loss+2*e)
    root=F(1,6)
    assert root**2>=base
    risk=4*(base+2*root*shift+shift**2)+36/F(27,10)**12
    print(R,*[-(-w*10**6//1) for w in (V,bias,risk)])
    assert risk<F(1,8)
# Period multiple of d, nearest foreign center at least period-64.
for j in (100,120,140,160,180,200):
    P=F(9,2)*j
    M=P-64
    c=3*F(183,2)/(16*p**2*beta**3*(M*M-1/(16*beta**2))**2)
    # per side sum n^-2 <= 2, sum n^-4 <= 4/3
    # cross trace norm <= 2*(sqrt(2*16/3)+8)*sqrt(c) <= 24 sqrt(c)
    influence=4*(x/n1+y/n3)
    surcharge=(2+2/(1-F(2,branches)))*influence*49995*(24**2+F(16,3))*c
    total=risk+surcharge
    print(P,*[-(-w*10**6//1) for w in (surcharge,total)])
    if j>=160: assert total<F(1,8)
