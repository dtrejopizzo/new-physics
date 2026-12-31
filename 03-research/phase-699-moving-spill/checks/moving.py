from fractions import Fraction as F
from math import comb
d=F('.19996')
Y=F('1.1')
D=F('.801')
assert F('.8')+F(8,27)+F('.00004')*F('.8')<Y
assert F('.8')*(2*F('.25')/F('.24996')-1)<D
J=F('10.2')*F('1.3')*F(15,8)/d
M=Y*F(15,8)
k=[0,0,30,-60,30]
def deriv(v): return [i*x for i,x in enumerate(v)][1:]
def square(v): return sum(F(a*b,i+j+1) for i,a in enumerate(v) for j,b in enumerate(v))
assert square(k)==F(10,7)
assert square(deriv(k))==F(120,7)
assert square(deriv(deriv(k)))==720
def root(x):
    from math import isqrt
    return F(1+isqrt(10**6*x.numerator//x.denominator),1000)
P=D+Y*F(15,8)/d
A=D*root(J)+Y*root(M*square(k))/d
B=D*root(J)+D*root(M*square(k))/d+Y*root(M*square(deriv(k)))/d**2
C=D*F(15,4)/d*root(J)+D*root(M*square(deriv(k)))/d**2+Y*root(M*720)/d**3
R=root(J)*root((C+P**2*A)**2+9*P**2*B**2)
final=D*F(15,4)/d+3*D**2+D**3
print("numerator upper",int(R+final)+1)
for b in [550,600,1500,2000]:
    spill=(R+final)/b**3
    total=F('.000048')+spill
    mu=F(19,128)
    weight=F(40,31)
    bias=F(5,4)*(F(3,32768)+weight*total)
    risk=4*(F(25,16)*weight**2/(F(9,10)*mu**2*50001)+10*bias**2/(F(19,10)*mu**2))
    print(b,"ppm ceilings",*( -(-x*10**6//1) for x in (spill,total,risk)))
    assert R+final<110161
    if b>=550: assert risk<F('.11')**2
    if b>=1500: assert total<F('.000086') and risk<F('.010556')
    if b>=2000: assert spill<F('.000014')
# Opposite aperture cells: area 1/2 counting both orders.
assert F('.49')**2/64/F(10)>F(37,100000)
assert 2*(F('.2499')-F('.2499')**3/6)>F('.49')
print("sea electrons lower per extreme ramp",F(37,100000))
