from fractions import Fraction as F
from math import factorial
def expneg(a):
    return 1/sum(F(a**k,factorial(k)) for k in range(181))
def ceil(x):
    return -(-x.numerator//x.denominator)
pi=F(22,7)
r=F(1,10**36)
N=100000
m=4*N
p=expneg(90)
f=m*p
d=1-(1-r)**2
e=m*d/(1-d)
z=F(1,10**15)
assert e<z*z and e+f<F(1,10**30)
assert 2*10**6*2*(e+f)<F(1,10**23)
assert 2*10**6*4*e+8*N*f<F(1,10**23)
assert 128*pi*(pi*F(2,25))**31*10**18<105
A=400**2+F(4,25)*105**2
assert A<403**2
carrier=320
assert 400*29+F(29**3,2)+2*pi*carrier*29<83000
assert expneg(83)<r
occ=F(A,2*(6*(carrier-5))**2)+expneg(21)
net=(1-r)*(1-p-4*occ)
assert net>F(9,10)
print('incident occupation ceiling ppm',ceil(occ*10**6))
print('net charge floor ppm per active cell',int(net*10**6))
print('coupling integral ceiling',8*96000*83)
print('loading fault ceiling times 1e36',ceil(f*10**36))
print('TV ceiling times 1e33',ceil((e+f)*10**33))
for n,root in ((86400,F(46476,1000)),(100000,F(50))):
    assert root**2>=F(n,40)
    upper=(root+10*n*z)**2+4*n*n*f
    L=F(2511336,1000)
    assert upper<L
    print(n,'upper millionths',ceil(upper*10**6),'ratio floor ppm',int(L/upper*10**6))
