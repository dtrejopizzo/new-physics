from fractions import Fraction as Q
e=Q(1,5)
lam=Q(1,2)
n=0
for m in range(4,81):
    for k in range(4,m+1,4):
        a=Q(2,2*m-k)
        R=e/(1-(1-lam)*a)
        v=k*a/2
        assert v==m*a-1 and v+(m-k)*a==1
        assert k*(1-a/v)==k-2 and R<=1-e
        if k>=8:
            g=k//4
            assert g*(1-Q(4,k))==g-1
        if (m,k)==(6,4):
            assert e/(1-(1-lam)/m)==Q(12,55)
            assert R==Q(8,35) and (1-e)*lam*v/2==Q(1,10)
        if (m,k)==(10,8):
            assert R==Q(12,55) and (1-e)*lam*v/2==Q(2,15)
        n+=1
for j in range(1,101):
    t=Q(j,300)
    d=t/(2-t)
    assert 2*d*d<=1 and (1-t)*(1+d)==1-d
print(n,'operating points; 100 corner identities')
