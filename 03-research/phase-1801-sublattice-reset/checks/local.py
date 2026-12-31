from fractions import Fraction as F
from math import factorial,isqrt
def sqrtup(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def up(x):
    return -(-x*10**9//1)
N=100000
n=N//2
sites=2*N
# On each round site 1 feeds the dot and site 2j+1 feeds 2j-1.
# Check origin labels in closed form for all uses, plus a small full circuit.
assert all(2*k-1-2*(k-1)==1 for k in range(1,N+1))
for length in range(1,33):
    line=list(range(2*length+1))
    for k in range(1,length+1):
        for start in (0,1):
            for j in range(start,2*length,2):
                line[j],line[j+1]=line[j+1],line[j]
        assert line[0]==2*k-1
eps=F(1,1000)/20
pi=F(314,100)
off=F(68244010,10**9)
lo=F(19,20)*F(273524,10**6)
hi=F(19,20)*(F(1741,1000)/(2*pi)+F(1,300))
a=F(19,20)*F(165,128)**2/F(499,192)/(2*pi*9)
b=eps+(sqrtup(F(20,3))*a+eps)**2/(F(1,2)-hi-off-eps)
m=eps+(sqrtup(F(5,3))*a+eps)**2/(F(1,2)-off-eps)
assert off+hi+eps<F(1,2) and b<lo/2 and m<F(1,2)
rad=F(729,1000)*(1-F(1,8000000))*4*((lo-b)**2-b*b)
cut=F(145,1000)
d=rad-cut
assert d>0
z=n*d*d/(4+F(8,3)*d)
tail=1/sum(z**k/factorial(k) for k in range(65))
pulses=1
for i in range(2):
    pulses=3*pulses+2
area=F(11,7)+F(1,50)
peak=4*pulses*area
slew=peak*2*pulses*F(22,7)
gates=4*N*N
reset=2*gates*F(1,50)**9
risk=4*((sqrtup(F(2,n))+b/1000)**2/cut**2+4*tail)+4*reset
sep=F(1682,1000)-4*(sqrtup(N*m*m/(1-4*m*m))+reset)
print('sites both chains, composite gates, primitives per gate',2*sites,gates,pulses)
print('peak and slew integer ceilings',-(-peak//1),-(-slew//1))
for name,x in [('pair',b),('single',m),('control TV',reset),('joint risk',risk)]:
    print(name,'upper ppb',up(x))
print('separate lower ppb',-up(-sep))
assert risk<F(1,100) and sep>1
