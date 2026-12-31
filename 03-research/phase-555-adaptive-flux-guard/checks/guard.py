from fractions import Fraction as F
pi=F(22,7)
a=F(7,640)
h=2*pi/65536
E=F(642,10**6)
d=256
rho=pi*pi/(3*64*30)
v=F(14,4096)
far=2*rho+(v*20)**2+F(4,3*d)/F(47,100)
for R,pad in [(F(1,12500),0),(F(1,12500),F(1,12500)),(F(9,1000),F(9,1000))]:
    r=a+pad-2*h-F(1,10000)-R
    z=0
    for k in range(1,d):
        x=(k*r)**2
        y=1-x/6+x*x/120-x**3/5040
        assert y>0 and 0<k*v<1
        z+=y*(1-F(k,d))**2*(1-(k*v)**2/2)
    near=r/pi*(1+2*z*(1-2*rho)**2)
    print(R,pad,int(near*10**6),int(((1+near-far)/2-E)*10**6))
    exact=r/pi*(1+2*z)
    assert exact-E>F(492,1000) and (1+exact-far)/2-E>F(735,1000)
    assert 1-far-E>F(978,1000)
    assert 1-h-R-F(1,10000)>F(99,100)
    assert F(314,100)>3+3*h+2*R
    assert a+pad+R<F(314,100)-1-h-R
    assert 1+2*E<F(10013,10000) and F(1,2)+E<F(501,1000)
    print('perfect sector central floor ppm',int(exact*10**6),'radius',a+pad+R)
