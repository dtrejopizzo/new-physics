from fractions import Fraction as F
a=F(7,2)
s=a-1
q=s/a
def r(n):return 2/a**2-4*n/(s*a**2)+n*(n-1)/(s*s*a*a)
def geom(f):
    row=[f(i) for i in range(8)]
    ans=0
    for k in range(7):
        ans+=row[0]*s**k
        row=[v-u for u,v in zip(row,row[1:])]
    assert row==[0]
    return ans
b=3/(32*a**4*(1+q**4))
def C(h):
    A=h*(h-1)
    B=(h-2)*(h-3)
    return 4*F(12,37)**2*((r(h)-r(h-2))**2*A+(r(h-2)-r(h-4))**2*B+b*b*A*B*(A+B))
K=(geom(lambda n:C(n+4))+sum((1-q)*q**n*C(n+2) for n in range(2)))/3
J=geom(lambda n:r(n)**2)+(1+q**4)*b*b*geom(lambda n:(n+4)*(n+3)*(n+2)*(n+1))/3
D=F(48,37)
print('commutator',K,'radial',J)
N=100000
m=18000
w=100
P=F(57*256,4*m)
lam=F(4,5)
assert K/(4*w*D)<F(1,400)
for loss in [F(m,N)+w/(N*J),F(m,N)+F(N-m,N)*((1-lam+lam/20)**2+lam**2*P*F(21,20)**2)]:
    print('retention ppm',int((1-loss)*10**6))
