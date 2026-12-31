from fractions import Fraction as F
def q(s):return F(str(s))
b=q(.054); j=1-b; rho=q(.67); L=q(.001278)
m=q(.08); e=q(.55); delta=q(.44); eta=q(.21)
k=1-F(3,16)/24-2*(F(1,4)+F(3,16)/5)
assert k>q(.417)
assert 2*e*k-e*e*k*k*m>delta
assert 2-e*e*q(1.017)**2*m-e*e/eta>delta
assert delta-eta==q(.23)
print('middle contrast lower',k,'saving per omitted mass',delta-eta)
def check(m,tmin,tmax,w):
    R=rho*(1+m*tmin/(b*(rho+m*tmin/j)))
    ratio=m*(w*w/L+tmax*tmax)/((delta-eta)*b*j*R)
    assert ratio<1
    print('mass per 10000',int(m*10000),'cost ratio upper ppm',1+int(ratio*10**6))
assert q(1.035)*(q(.0092)*q(2.029)+q(.0008)*q(1.515))<q(.021)
assert 2*q(.978)*(q(.193429)-q(.041))>q(.298)
check(q(.015),q(.298),q(.486),q(.021))
check(m,q(.381),q(.387),q(.0008))
