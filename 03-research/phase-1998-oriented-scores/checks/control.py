from fractions import Fraction as Q
b=Q(1,20)
for n in (1,4,12):
    w=[Q(1,2**(j+1)) for j in range(1,n+1) for _ in range(2)]
    h=sum(x*x for x in w)
    assert h==(1-Q(1,4**n))/6
    assert sum((-1)**i*x*x for i,x in enumerate(w))==0
    print(n,h,2/h,2*(1+b)/h)
for z in (Q(-1,40),Q(0),Q(1,40),b):
    r=2*z/(1+z*z)
    def cost(y):
        return 2*(1-y*y)/(1-y*r)
    assert r-2*z+r*z*z==0
    assert all(cost(z)>=cost(Q(i,1000)) for i in range(-50,51))
    print(z,r,cost(z))
