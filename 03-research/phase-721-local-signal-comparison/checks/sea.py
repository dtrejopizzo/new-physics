from fractions import Fraction as Q
from math import factorial
n=32
def coeff(k):
    return (Q(8**(k+1)-2**(k+1),factorial(k+1)),
            Q(10**(k+1)-8**(k+1)-2**(k+1),factorial(k+1)))
mom=[(Q(2,5)**(k+1)-Q(-3,5)**(k+1))/(k+1) for k in range(2*n+1)]
# Use i^k on both modes after a constant phase change.
M=[[Q(0) for _ in range(2)] for _ in range(2)]
I=[[Q(0) for _ in range(2)] for _ in range(2)]
for k in range(1,n+1):
    for l in range(k):
        d=sum(mom[k-1-j]*mom[l+j] for j in range(k-l))
        for a in range(2):
            for b in range(2):
                for u,v,sign in [(k,l,1),(l,k,-1)]:
                    z=sign*d*coeff(u)[a]*coeff(v)[b]/2
                    t=(1+v-u)%4
                    (M if t%2==0 else I)[a][b]+=z*(1 if t<2 else -1)
def bracket(x):
    return (x*10000//1,x*10000//1+1)
for r in (M,I):
    print([[bracket(x) for x in row] for row in r])
eps=6*Q(6**33,factorial(33))
deps=60*Q(6**32,factorial(32))
error=deps*6+(60+deps)*eps
assert error<Q(1,10000)
assert M[0][0]>81+error and M[1][1]>15+error
assert abs(M[0][1])+abs(I[0][1])+error<13
print("H strictly positive by diagonal dominance")
# Gram and bilinear entries, with second column multiplied by -i
for a,b in [(0,0),(0,1),(1,1)]:
    for sign in (-1,1):
        x,y=Q(0),Q(0)
        for k in range(n+1):
            for l in range(n+1):
                z=coeff(k)[a]*coeff(l)[b]*mom[k+l]
                t=(sign*(k-a)+l-b)%4
                z*=1 if t<2 else -1
                if t%2: y+=z
                else: x+=z
        print(a,b,sign,bracket(x),bracket(y))
assert (12+eps)*eps<Q(1,10000)
assert Q(201,100)**2+Q(268,100)**2<Q(34,10)**2
assert Q(37,100)**2+Q(151,100)**2<Q(16,10)**2
assert Q(399,100)**2+Q(198,100)**2<Q(45,10)**2
d0=Q(7,10)*Q(278,10)-Q(34,10)
d1=Q(7,10)*Q(867,100)-Q(45,10)
off=Q(7,10)*Q(274,100)+Q(16,10)
assert d0>0 and d0*d1>off**2
assert 1-Q(1,3)+Q(1,18)-Q(1,162)>Q(7,10)
print("bilinear norm < 7/10, real projection fraction <= 17/20")
x=Q(34,100)
assert 1-x+x*x/2-x**3/6>Q(7,10)
