from fractions import Fraction as F
from math import factorial
d=144
n=256
step=F(1,2**22)
rho=F(1,100000)
v=F(1,2000)**2/n
x=12
L=F(51,100000)
q=18*step
assert (L-q)**2/v>258
lam=rho*rho/v
assert 258>d+lam+2*x
assert (258-d-lam-2*x)**2>4*x*(d+2*lam)
assert (L+q)**2/v<272
assert (360-128)**2>4*x*(d+720)
assert sum(F(12**j,factorial(j)) for j in range(32))>160000
assert 4*d*n<160000
assert F(1184,1000)+rho+F(1,100)+step<2
assert 4*d*n*2*160000<2**100
assert 5*(F(4,9)**2+2*F(2,9)**2)/3==F(40,81)
tail=F(117,10**6)
assert F(1,25)/(2**6*64*720)<tail**2
assert 360*v<F(594,10**6)**2
delta=F(102,100000)
assert F(81,40)*(F(594,10**6)+tail)**2<delta**2
err=delta+F(3,4)*F(12,1000)**2
assert F(311649,819200)-F(3,100)-4*delta>F(34,100)
N=100000-4*n-800
k=F(36,100)
tau=F(58,1000)
assert N*(F(64,1000)-tau-k*err)**2/(2*k*k)>11
assert (1+k*k)/N<F(34,10000)**2
risk=(F(34,10000)+err)/tau+F(1,2**11)+F(2,2**11)
assert risk+F(5,160000)<F(8,100)
print("readings",4*d*n,"bytes",4*d*n*3,"science",N)
print("coupling radius",delta,"excess error",err,"risk upper",risk)
from math import isqrt,comb,lcm
# h(y) = 1/4 + 3/(4S) integral from -1 of (1-y^2)^6(1+B^2 y^(2j))
def targets(j,B):
    den=lcm(*range(1,18))
    poly=[0]*18
    for i in range(7):
        for shift,w in ((0,1),(2*j,B*B)):
            m=2*i+1+shift
            poly[m]+=(-1)**i*comb(6,i)*w*(den//m)
    S=2*sum(poly)
    # H(y)=4*S*h(y), S includes den
    poly[0]=S+3*sum(poly)
    poly[1:]=[3*z for z in poly[1:]]
    samples=1024
    D=72*samples
    weights=[z*D**(17-i) for i,z in enumerate(poly)]
    out=[]
    for i in range(72):
        acc=[0,0]
        for l in range(samples):
            x=2*(samples*i+l)+1-D
            H=0
            for z in reversed(weights):
                H=H*x+z
            # (c/sqrt(6))^2 = den*a^2/(12 H(y))
            num=den*(D*D-x*x)**6*D**5*2**80
            acc[0]+=isqrt(num//(12*H))
            acc[1]+=(1 if x**j>=0 else -1)*isqrt((num*B**2*x**(2*j))//(12*H*D**(2*j)))
        out.extend((z+2**27)//2**28 for z in acc)
    return out
assert F(113,48*36*1024**2)+F(1,2**40)<step/2
def accept(sums,reference):
    # sums of 256 signed codes per channel, None flags any overflow
    if sums is None:
        return False
    assert len(sums)==len(reference)==144
    return sum((s-n*r)**2 for s,r in zip(sums,reference))*step**2<=n*n*L**2
for j,B in [(1,3),(2,12)]:
    ref=targets(j,B)
    assert max(map(abs,ref))<2**23
    assert all(ref[2*i]>=ref[2*(71-i)] for i in range(36)) and ref[70]>ref[72]
    assert all(z*(-1 if j==1 and i<36 else 1)>=0 for i,z in enumerate(ref[1::2]))
    for sign in (1,-1):
        r=[z if i%2==0 else sign*z for i,z in enumerate(ref)]
        baseline=[n*z for z in r]
        assert accept(baseline,r) and not accept(None,r)
        for change,want in [(2139,True),(2140,False)]:
            test=baseline.copy()
            test[0]+=n*change
            assert accept(test,r)==want
    print("positive label, polynomial degree",j,"interleaved nominal codes",*ref)
