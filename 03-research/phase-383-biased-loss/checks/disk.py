from fractions import Fraction as F
from math import comb
def mul(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            out[i+j]+=x*y
    return out
def prove(b,depth=22):
    if min(b)>0:return 1
    assert depth>0
    left=[b[0]]
    right=[b[-1]]
    while len(b)>1:
        b=[(x+y)/2 for x,y in zip(b,b[1:])]
        left.append(b[0])
        right.append(b[-1])
    return prove(left,depth-1)+prove(right[::-1],depth-1)
M=[2934,3005,3081,3165,3256,3357,3468,3593,3734,3894,4079]
e=F('.955')
R=F('.35')
a=e/2*(1-e/2)
assert 98000*sum(F(1,100)**j/j for j in range(1,6))+98000*F(1,100)**6/F('.99')<985
leaves=0
for j,c in enumerate(M):
    t=e**2*R**2*j/10
    A=[a,0,-t]
    D=mul(A,A)
    D[2]-=(1-e)**2*t
    P=mul(D,[F(c,i) for i in range(1,49)])
    for i,v in enumerate(A): P[i+1]-=985*2*e**2*v
    m=len(P)-1
    leaves+=prove([sum(P[i]*F(comb(j,i),comb(m,i)) for i in range(j+1)) for j in range(m+1)])
total=F(80,3)/R**2
for j in range(10):
    high=1-F(j,10)
    low=high-F(1,10)
    slope=10*(M[j+1]-M[j])
    total+=(M[j]+slope*high)*(high**5-low**5)-5*slope*(high**6-low**6)/6
assert total<3290
print('pieces',leaves,'joint trace bound',total)
l=F('.501702')
assert F('.7059')**2<1-l<F('.706')**2
bounds=[(e*(1-F('.706'))/2,e*(1-F('.7059'))/2),
        (e*(1+F('.7059'))/2,e*(1+F('.706'))/2)]
slope=0
for x,X in bounds:
    for y,Y in bounds:
        n=(X+Y)/2-2*x*y
        w=(x+y)/2-X*Y if n>0 else (X+Y)/2-x*y
        assert w>0
        slope+=n/w**2
assert slope<0
var=(1-F('.9')*e)/(4000*F('.9')*e)
plain=1/F(828)+R**2*var
shrink=F('.99')
upper=shrink**2/F(828)+R**2*(1-shrink+F('.0065'))**2
assert var<F('.0065')**2 and plain<4/total and upper<4/total
print('plain',plain,'shrunk',upper,'lower',4/total)
s,h=F('.99'),F('.95')
assert (s-h*(1/e-1))/e>F('.9897') and s+(s-h)*(1/e-1)<1
adjusted=(s*s+h*h*var)/828 + R*R*(F('.0103')**2+h*h*var/e**2)
assert adjusted<F('.001203') and 4/total>F('.001219')
print('linear correction',adjusted)
