from fractions import Fraction as F
from itertools import product, combinations
from math import factorial
R=F(7,5)
def mats(s):
    return [(k,k*s*(R+t)/2,k*R*t) for k,t in product([F(5,6)*F(".947"),F(1)],[F(1,2),F(1)])]
for j in [330]:
    mu=F(j,1000)
    ok=True
    for m,n,(p,q) in product(mats(1),mats(-1),[(F('.3'),F('.3')),(F('.7'),F('.3')),(F('.3'),F('.7'))]):
        a,b,c=[p*x+q*y for x,y in zip(m,n)]
        if min(a,c)<mu or (a-mu)*(c-mu)<b*b:ok=False
    assert ok
print("curvature",mu)
eta=F('.9')
err=F('.0001')
f=F('.001')
t=(F('.00759')+7*err)**2
q=F('.98')
p=F('.001')
def exp_lower(x):
    return sum(F(x)**n/factorial(n) for n in range(50))
assert exp_lower(5)>100 and F('.99')/F('1.01')>=q
assert exp_lower(7)>999
assert 96/exp_lower(20)<F(1,10**6)
assert F(5,10000)<=p
res=F(1,10**6)
den=1-12*f
spread=12*f*(1-q)
assert q*(1-p)*den>F('.967')
assert (1+(1+spread)/(1-f))/2<F('1.001')
half=((1+spread)/(1-f)-1)/2
pert=t+24*err*f
delta=F('.0001')
dist=half+pert+delta+F(".02")*F(".01")+F(".0001")
gain=1/eta
D=F('.801')
C=D*F(15,4)/F('.19996')+3*D**2+D**3
eps=F('.000048')+F(8,7*4**7)+F('1.415')*C/32**3+F('.0001415')+(2*err+(eta+2*err)*dist)/eta+4*gain*res
W=F(40,31)
beta=F('.18')
bias2=(1+R**2)*(F(3,32768)+W*eps)**2
tail=t+48*f+4*p
V=(1+R**2)*(W*gain)**2*(eta+2*err+f+3*tail+tail**2+16*res)
risk=4*(V/((1-beta)*mu**2*50001)+bias2/(beta*(2-beta)*mu**2))
print("ppm ceilings distortion, effective error, risk",*[-(-10**6*x//1) for x in (dist,eps,risk)])
assert risk<F('.01')
assert F(".967")*(1-F(".2")**2/2)>F(".947")
