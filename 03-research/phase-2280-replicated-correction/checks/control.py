from fractions import Fraction as Q
from math import floor,ceil
for i in range(1,101):
    t=Q(1,2)+Q(i-1,200)
    k=max(Q(5,3),1/t)
    d=(7-3*k)/2
    r=floor((2*k+2)/d)+1
    m=ceil(4/d)
    assert r*d>2*k+2 and m*d/2>=2
    assert 7-k+Q(10,7)>=6 and 14-4*k>=6
assert 14-4*Q(7,3)<6
for i in range(100):
    k=2+Q(i,100)
    D=5+2*k
    assert D-3*k-2>0 and D-2-Q(5,3)+2/k>=6
    assert D-k-2+10/(3*k)>=6 and 2*D-4-4*k>=6
for a in (Q(-1,6),Q(1,7)):
    b=a*Q(3,4)
    p=Q(5,6)
    assert 2*p*b-p*p*a+(b-p*a)**2/a==b*b/a
    den=a*Q(9,8)
    for m in range(1,16):
        assert sum((1-a/den)**j for j in range(m))/den==(1-(1-a/den)**m)/a

print('200 scale checks, failed extension regression, signed square and reciprocal identities pass')

from itertools import product
# Rational unit-circle weight pairs stand for two fractional coordinates.
for c,d in [(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13))]:
    weights=[i*j for i in (c,d) for j in (Q(8,17),Q(15,17))]
    values=[sum(x*y for x,y in zip(row,weights)) for row in product((-1,1),repeat=4)]
    assert sum(values)==sum(z**3 for z in values)==0
    assert sum(z*z for z in values)==16 and max(map(abs,values))<=2
for n in range(1,41):
    for parity in (0,1):
        rows=[i for j in range(parity,n,2) for i in (j,j+1)]
        assert len(rows)==len(set(rows))
# Exact chi-square for posterior predictive Bernoulli versus fair baseline.
for b in range(11):
    prob=Q(b,10)
    eps=Q(1,32)
    click=prob*(Q(1,2)+eps)+(1-prob)*(Q(1,2)-eps)
    chi=4*(click-Q(1,2))**2
    assert chi==4*(2*prob-1)**2*eps**2
for i in range(127):
    t=Q(1,3)+Q(i,756)
    exponent=max(Q(1,13),2/(11+3/t))
    assert exponent*(5+2/t)>1
    assert exponent*(11+3/t)>=2 and 13*exponent>=1
    assert (2*exponent<Q(2,9))==(t<Q(3,7))
print('adaptive converse: unit moments, 40 row covers, 11 predictive chi-squares, 127 exponent checks pass')

for m in (2,4,8,16):
    D=[[0 if j==0 else (-1)**bin(i&j).count('1') for j in range(m)] for i in range(m)]
    assert sum(map(sum,D))==0
    assert sum(d*(1+Q(d,8)) for row in D for d in row)==Q(m*(m-1),8)
    for i,j in product(range(m),repeat=2):
        assert sum(D[k][i]*D[k][j] for k in range(m))==m*(i==j and i>0)
for i in range(1,100):
    k=2+Q(i,300)
    q=1+floor((k-1)/(4*k-8))
    assert 14-4*k+(k-1)/q<6 and 3*k-2<9
# Three binary draws, conditional affine likelihoods. Compare centered
# differences with the cross-time derivative at each transcript.
for y in product((-1,1),repeat=3):
    a=[Q(y[0],5),Q(y[1]*(2+y[0]),7),Q(y[2]*(1-y[1]),9)]
    def likelihood(z):
        return (1+a[0]*z)*(1+a[1]*z)*(1+a[2]*z)
    assert likelihood(1)+likelihood(-1)-2==2*sum(a[j]*sum(a[:j]) for j in range(3))
print('Walsh curvature orders 2..16, 99 moment exponents, 8 adaptive likelihood identities pass')
