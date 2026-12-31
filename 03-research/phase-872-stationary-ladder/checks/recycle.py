from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
D,M,N=6144,502,100000
R=D+M-2
c,_=bracket(D+1,0)
v,_=bracket(M+1,0)
for L in [500000,550000]:
    P=L+M-1
    delta=F(16*R**2*(L+R),3*(L+1)**5)*F(22,7)**4
    bound=N*(1-(c*v)**2+2*(N-1)*delta)
    print('levels',P,'scaled upper millionths',(bound*10**6).__ceil__())
    assert bound<F('3.94')
# Rational stationary population and shift-column normalization checks
for jmax in range(1,8):
    r=[F(2**j,2**(jmax+1)-1) for j in range(jmax+1)]
    q=[F(i,15) for i in range(1,6)]
    out=[F(0)]*5
    for l in range(len(q)+jmax):
        row=[r[l-i]*a if 0<=l-i<=jmax else F(0) for i,a in enumerate(q)]
        p=sum(row)
        assert sum(x/p for x in row)==1
        for i,x in enumerate(row): out[i]+=p*(x/p)
    assert out==q
print('stationary checks OK')
