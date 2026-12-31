from fractions import Fraction as F
w=[1,2,3,4,4,3,2,1]
D=sum(x*x for x in w)
r=lambda k:F(sum(x*y for x,y in zip(w,w[k:])),D)
c=F(2499,2500)
n=1000
eta=F(4,5)
q=eta-F(1,100000)
u=F(99999,100000)
C=1-(1-c)*F(sum((2*i-7)**2*x*x for i,x in enumerate(w)),D)
a=(1-eta*(1-c))**(n-1)
b=(1-2*eta*(1-c*c))**n
for v in [F(1),F(99,100),F(98,100)]:
    X=2*n*q*q*u*u*v*v*r(1)**2*(1-c*c)*a*a/(1-v*r(2)*b)
    Y=q*u*u*C*C
    print(v,int(X*10**6),int(Y*10**6),int((X+Y)*10**6))
    assert X+Y>F(4,3)
