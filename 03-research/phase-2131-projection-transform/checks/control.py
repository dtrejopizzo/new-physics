from fractions import Fraction as F
from math import factorial
def expfloor(x):
    return sum(x**i/F(factorial(i)) for i in range(300))
B,m=83,1200
N=B*m
R=F(56235,10**6)
assert R**4*100000>1
# Integrals in the positive half of a uniform angular slice, R scaled to one.
for r in [F(1,7),F(1),F(11,10),F(2),F(12)]:
    u=min(r,1)
    assert (u**3+r-u)/r==u**2
    assert (u**3+r*r-u*u)/(r*r)==u
fits=[(512155312,2489419056,0),(513112493,2371205976,-43212877),
      (439592008,1950115040,0),(440465166,1861500499,-37436374),
      (518000000,0,0),(470000000,0,0),
      (480954900,-764234400,-900911200),(441132900,-559372400,-681800800)]
cut=F(7,100)
for row in fits:
    a,k,l=[F(v,10**8) for v in row]
    assert max(abs(a),abs(a+k))<=31 and abs(k)<=25 and abs(l)<=F(91,10)
    assert 4<=a<=F(71,10) and 4<=a+k*cut<=F(71,10)
L=F(1005001005,10**9)
v=m*L**2+F(13,2)
assert m*L*R<68
single,avg=F(37,100),F(9,100)
assert F(174,100)**2>3
size=F(174,100)*(F(71,10)*avg+F(25,B-1)*single)+F(91,10)*cut
assert size<2
def prob(t,b):
    return 6*F(b)/expfloor((t*m-68)**2*F(B//b)/(2*v))
bad=1/expfloor(2*N*(cut-F(5,100))**2)
wrap=prob(single,B)+prob(avg,1)
J=6000
sigma2=F(25,4)*4**2/(m*m*B)
z=sigma2*(F(3,2)*J)**2/2
tail=34*R**2/3/(2*z*expfloor(z))
loss=4*R**2*bad+18*R**2*wrap+tail
assert loss<F(1,10**15)
print('support envelope thousandths upper',int(size*1000)+1)
print('frequencies',J,'exponent lower',int(z),'line truncation times 1e18 upper',int(loss*10**18)+1)
# Freeze midpoint labels, compare phased read probabilities to second order.
pi=F(22,7)
offset=3*B*(16*pi*pi*R**2/F(24*2**60)+4*R*31*F(1152,1024*2**31*N))
alias=4*R**2*(4*B*F(1,10**18)+6*B*F(1,10**42))
print('finite transfer times 1e12 upper',int((offset+alias)*10**12)+1)
assert loss+offset+alias<F(1,10**11)
# Error from replacing the complete mask expectation by the sum of single-batch changes.
q=F(15*m,4)*F(7,10**6)**2
multi=4*R**2*B*(B-1)*(3*q)**2
assert multi<F(4,10**11)
print('multi-batch mask remainder times 1e12 upper',int(multi*10**12)+1)
