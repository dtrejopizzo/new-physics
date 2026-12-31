"""Exact convolution and trace bounds for the original Fourier design."""
from fractions import Fraction as F
n=16
V=range(6,n)
G=range(2,n)
p=F(2,5)
q=1-p
L=F(len(V)*len(G),n*n)
c=[0]*n
e=[0]*n
for v in V:
    for g in G:
        c[(v+g)%n]+=(-1)**g-(-1)**v
        e[(v+g)%n]+=1
assert not any(c)
d=sum(t*t for t in e)/(L*n**3)
assert d==F(619,1120)
I=L*(2*p*p+2*p*q)
cap=2*I/(1+I/2)
fixed=2*p*L/q
switched=4*p*p*L+4*p*q*L/(1+p*d/q)
assert I==F(7,16) and cap==F(28,39)
assert switched>fixed>cap
print('signed convolution',*c)
print('unsigned convolution',*e)
print('restricted upper, fixed plane, switched planes',cap,fixed,switched)
# Check the fixed-plane charge and exclusive projections on the two branches.
for det,a,b in [(0,F(1),F(1)),(d,F(1),F(-1))]:
    t=p*p*(1-det)
    z=q*q-p*p*det
    u=p-t
    direct=(p*(a+b))**2/t+(q*(a+b))**2/z+((q*a-p*b)**2+(q*b-p*a)**2)/u
    charge=(a+b)**2*(p*p/t+q*q/z+(1-2*p)**2/(2*u))
    assert direct==charge+(a-b)**2/(2*u)
print('charge and contrast checks passed')
