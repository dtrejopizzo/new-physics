from fractions import Fraction as F
from itertools import product, combinations
from math import factorial
R=F(1)
def mats(s):
    return [(k,k*s*(R+t)/2,k*R*t) for k,t in product([F(5,6),F(1)],[F(1,2),F(1)])]
for j in [250]:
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
cal=F('.00005')
adj=f/(2-f)+ (t+24*err*f)/den
# determinant perturbation via exterior degree 11, thermal trace norm summed over two rails
dist=adj+cal*(1+adj)
gain=(1+cal)/(eta*q*(1-p)*den)
D=F('.801')
C=D*F(15,4)/F('.19996')+3*D**2+D**3
eps=F('.000048')+F(8,7*4**7)+F('1.415')*C/32**3+F('.0001415')+(2*err+(eta+2*err)*dist)/eta+4*gain*res
W=F(40,31)
beta=F('.18')
bias2=2*(F(3,32768)+W*eps)**2
V=2*(W*gain)**2*(eta+2*err+t+48*f+4*p+2*res)
risk=4*(V/((1-beta)*mu**2*50001)+bias2/(beta*(2-beta)*mu**2))
print("ceilings ppm: distortion, effective error, joint risk",*[-(-10**6*x//1) for x in (dist,eps,risk)])
assert risk<F('.01')
