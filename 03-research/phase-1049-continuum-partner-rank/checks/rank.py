from fractions import Fraction as F
N=100000
assert 2*N*F(1,2**127)<F(1,10**30)
full=4*F(4,5)*F(3,4)*F(1,4)
assert full==F(3,5)
for k,U,L,h in [(20000,95,97,2),(1500,134,135,F(4,10))]:
    J=(N-2*k)*F(2,7)+2*k*full
    z=F(L,10**6)+F(4,10**15)
    assert J*z<4*(1-z/2)**2
    p,q=F(U,4000000),F(L,4000000)
    a,b=q*(1-p),p*(1-q)
    t=F(h,10**9)
    assert a+b>t and (a+b-t)**2>4*a*b
    print(k,J,L,t)
