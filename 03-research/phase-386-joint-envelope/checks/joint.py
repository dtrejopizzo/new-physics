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
M=[5867,5871,5881,5897,5921,5952,5992,6041,6102,6177,6269]
e=F('.955')
R=F('.35')
a=e/2*(1-e/2)
assert 98000*sum(F(1,100)**j/j for j in range(1,6))+98000*F(1,100)**6/F('.99')<985
leaves=0
for j,c in enumerate(M):
    t=e**2*R**2*j/10
    A=[a,0,-t]
    B=[a,0,t]
    D=mul(A,A)
    D[2]-=(1-e)**2*t
    P=mul(mul(D,B),[F(c,i) for i in range(1,49)])
    for i,v in enumerate(mul(A,B)): P[i+1]-=985*2*e**2*(v+D[i])
    m=len(P)-1
    leaves+=prove([sum(P[i]*F(comb(j,i),comb(m,i)) for i in range(j+1)) for j in range(m+1)])
total=24/R**2
for j in range(10):
    high=1-F(j,10)
    low=high-F(1,10)
    slope=10*(M[j+1]-M[j])
    total+=(M[j]+slope*high)*(high**4-low**4)-4*slope*(high**5-low**5)/5
assert 4/total>F('.000657')
print('pieces',leaves,'signal lower',4/total)
l=F('.501702')
N=1414
s=52
b=F('-.0814')
c=F('.46')
L=F('1.013')
assert (L-1)*(L-c)>b*b and c>b*b
v=F('.705902')
V=F('.705903')
assert v*v<1-l<V*V
def cost(x,y,z):
    T=x*x+2*y*y+z*z
    A=x*z+y*y
    B=y*(x+z)
    # variance = eta*(T+2*r*B) - eta^2*(T/2+r^2*A+2*r*B)
    lin=T+2*v*B
    quad=T/2+v*v*A+2*V*B
    assert quad>0
    return (1-e)*max(0,lin-2*e*quad)+e*lin-e**2*quad+F('2e-10')*2*T
u=cost(1,b,c)
w=cost(1+b*b,b*(1+c),c*c+b*b)
t=L**2/s
tail=t**2/2/(1-t/3)
extra=w/s+2*L**2*tail
# cos, sin variances via powers
even=F(1,2)*(1+(2+c)*b*b)**2/s**2+L**2*t**4/24/(1-t/5)
odd=L**2*t/(1-t/2)
var=(1-F('.9')*e)/(4000*F('.9')*e)
U,H=F('.995'),F('.95')
A=U**2+H**2*var
assert (U-H*(1/e-1))/e>F('.9947')
assert U+(U-H)*(1/e-1)<1
B=1+H**2*var/e**2
price=A*((2*u+extra)/(4*N*(e*l)**2)+F(s,N**2)/(4*(e*l)**2))
angle=B*R**2/2*(odd/N+even)
bias=R**2*(F('.0053')**2+H**2*var/e**2)
risk=price+angle+bias
print('upper millionths',-(-risk*10**6//1))
assert risk<F('.000654')
