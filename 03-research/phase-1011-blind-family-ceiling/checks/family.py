from fractions import Fraction as F
from math import comb
def power(n):
    return [(-1)**(j//2)*comb(n,j//2) if j%2==0 else 0 for j in range(2*n+1)]
def diff(a):
    return [j*a[j] for j in range(1,len(a))]
def inner(a,b):
    return sum(F(2*x*y,i+j+1) for i,x in enumerate(a)
               for j,y in enumerate(b) if (i+j)%2==0)
u=power(1)
g=power(5)
v=g
for _ in range(4):
    v=diff(v)
from math import factorial
def mul(p,q):
    z=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            z[i+j]+=x*y
    return z
def wave(p):
    return [inner(p,[0]*i+[1])*6**i*(-1)**(i//2)/factorial(i) if i%2==0 else 0 for i in range(40)]
U,V=wave(u),wave(v)
a=power(3)
b=[0,0]+[12*x for x in a]
def cos(n):
    return [F((-1)**(i//2)*n**i,factorial(i)) if i%2==0 else F(0) for i in range(112)]
c=cos(12)
c[0]+=1
r=mul(a,c)
D=inner(U,r)*inner(V,b)-inner(V,r)*inner(U,b)
S=inner(a,a)
e=inner(diff(diff(a)),diff(diff(a)))/6**4/32
assert 24**112*10**12<factorial(112)
assert 310*6**40*10**12<factorial(40)
assert 2*inner(u,u)<4 and 2*inner(v,v)<310**2
D0=inner(U,a)*inner(V,b)-inner(V,a)*inner(U,b)
assert abs(D0)+F(1,1000)<46 and abs(D-D0)+F(2,1000)<F(14,10)
assert inner(u,u)*inner(v,v)>220**2
assert abs(inner(mul(a,a),cos(12)))+F(1,10**9)<F(3,1000)
assert abs(inner(mul(a,a),cos(24)))+F(1,10**9)<F(1,1000)
assert S-F(3,1000)>F(67,100) and (S-F(1,1000))/2-F(3,1000)>F(33,100)
assert inner(b,b)>F(115,100)
assert e<F(27,1000)**2 and S/2<F(585,1000)**2
def dot(x,y):
    return x[0]*y[0]/F(67,100)+x[1]*y[1]/F(33,100)
p=(46,F(14,10))
q=(F(27,1000),F(306,1000))
assert dot(p,p)*dot(q,q)<(34-dot(p,q))**2 and dot(p,q)<34
assert F(107,100)**2<F(115,100) and F(141,100)**2<2
g=F(16,25)*F(6,2*F(314,100)*220)*17/(2*F(107,100)*F(141,100)*4)
risk=1/(100000*4*g/F(91,100)+(F(22,7)/F(3,10))**2)
print("slope upper",g,"MSE lower",risk)
assert g<F(4,1000) and risk>F(53,100000)
