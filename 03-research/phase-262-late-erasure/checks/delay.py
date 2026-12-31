from fractions import Fraction as F
t,u=F('.9025'),F('.81')
eta=F('.99')
m=(t+u)/2
for a in [0,eta-t,1-t]:
    for b in [0,eta-u,1-u]:
        x,i=(t+a)*(1-b),(1-t-a)*b
        y,j=(u+b)*(1-a),(1-u-b)*a
        P,Q=(x+j)/2,(y+i)/2
        assert P+Q==m+i+j
        assert (P+Q==m)==((a,b) in [(0,0),(1-t,1-u)])
        if a==1-t and b==1-u:
            assert (P,Q)==(u/2,t/2)
# SWT3 errors with a nonzero indicator covariance
x,y=F(1,60),F(1,60)
C=F(1,75)-x*y
A=x*(1-x)
P,Q=t/2,u/2
# Difference in squares between the two equal-axis scores:
# (P-Q)^2 (A - sqrt(A^2-C^2))*2 > 0
assert A>C>0 and P!=Q
for n in range(1,100):
    b=F(n,100)
    assert 4*b*(1-b)==1-(1-2*b)**2
print('nine bath checks, strict covariance test and 99 one-rail identities')
