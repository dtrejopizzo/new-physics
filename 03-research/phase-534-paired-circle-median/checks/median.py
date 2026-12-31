from fractions import Fraction as F
d=256
pi=F(22,7)
rounding=2*pi/65536
a=F(7,640)-rounding
assert F(1,12)-1/(2*pi*pi)<F(1,30)
rho=pi*pi/(3*64*30)
den=4096
w=F(1,den*8*d)
D=2000000000
tail=((pi/w+pi*d*den+F(3,2))/(D-10**8))**2
err=2*tail+6*F(25,10**6)
def coeff(k):
    drift=1-F(1,2)*F(k*14,den)**2
    assert drift>0
    return (1-F(k,d))**2*drift*F(98,100)**2*(1-2*rho)**2
s=F(0)
for k in range(1,d):
    x=(a*k)**2
    lower=1-x/6+x*x/120-x**3/5040
    assert lower>0
    s+=lower*coeff(k)
near=a/pi*(1+2*s)
loss=1-coeff(1)
coarse=1-loss/(1-F(708,1000)-rounding)-err
side=(1+near-loss/(1-rounding))/2-err
for item in [near,loss,err,coarse,side]:
    print(int(item*10**6),'ppm floored')
assert F(708,1000)**2>F(1,2)
assert coarse>F(815,1000) and side>F(713,1000)
survive=F(16,25)**2*F(9,10)
n=130
def fail(num):
    p=F(num,1000)
    # coefficients scaled by a common integer denominator
    good=survive*p
    bad=survive*(1-p)
    den=1000*survive.denominator
    c=[int(den*x) for x in (bad,1-survive,good)]
    assert sum(c)==den
    v=[1]
    for _ in range(n):
        y=[0]*(len(v)+2)
        for i,x in enumerate(v):
            for j,b in enumerate(c):
                y[i+j]+=b*x
        v=y
    return F(sum(v[:n+1]),den**n)
risk=fail(815)+2*fail(713)
assert risk<F(1,200)
print('failure ppm floored',int(risk*10**6))
assert 3*n*(d-1)<100000
print('attempts banks layers',2*n,3*n,3*n*(d-1))
assert near>F(48218,100000) and loss<F(5362,100000)
assert err<F(638,10**6) and risk<F(2911,10**6)
assert 255*F(7,640)<3
assert 4*F(3,10)**12*(1+F(10,11))+F(1,50000)<F(25,10**6)
