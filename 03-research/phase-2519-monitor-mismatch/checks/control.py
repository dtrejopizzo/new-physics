from fractions import Fraction as F
for i in range(-100,101):
    x=F(i,10)
    a=(1-x*x)/(1+x*x)
    z=2*x/(1+x*x)
    assert a*a+z*z==1
    assert abs(a-(2*a*a-1))<=5*(1-a)
for k in range(2,41):
    eta=F(1,k**3)
    n=k**90
    b=F(1,k**11)
    B=1/(n*eta**8)
    l=k*b
    assert b**6==B and l*l/eta**4==F(1,k**8)
    for j in range(1,k):
        p=F(j,k**3)
        assert n*(eta**4*(p*l**4)**2+eta**8*(p*l**3)**2)==j*j*(1+l*l/eta**4)
        assert (l*l*p*(1-p))**3/B<=F(j**3,k**3)
print("201 chord checks and 780 scale comparisons OK")
