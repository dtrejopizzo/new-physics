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
t=[0]*19
t[::6]=[1,-3,3,-1]
a=mul(U,t)
b=[F(x,100) for x in mul(V,t)]
# Polynomial envelopes and exact physical second derivatives
S=inner(a,a)+inner(b,b)
a2,b2=diff(diff(a)),diff(diff(b))
E=(inner(a2,a2)+inner(b2,b2))/6**4
err=F(1,10**6)
assert S>1 and (E+err)/(S-err)<F(483,1000)
q=F(3,4)
def Clo(h):
    return q*6*h/(4*F(22,7))
def Chi(h):
    return q*6*h/12
lo=Clo(F(861,1000))
hi=Chi(F(862,1000))
old=Chi(F(630,1000))
B=q*F(483,1000)/32
assert B/lo<F(37,1000)
assert F(4,5)*lo>F(246,1000) and hi<F(324,1000)
assert old<F(237,1000)
assert F(128,1000)<F(358,1000)**2
assert F(128,204)<F(793,1000)**2
assert F(793,1000)*F(1037,1000)<1
den=1-F(246,1000)+2*F(37,1000)*F(1205,1000)
ratio=F(861*204,630*128)*F(642,1000)*(1-F(237,1000)*F(642,1000))/den
print("ratio lower",ratio)
assert ratio>F(7,5)
from math import factorial
m=49088
# van Trees with one adversarial efficiency
A=F(4,5)*old
z=1-F(3,10)*F(358,1000)
I=A*F(128,1000)/(z*(1-A*z))
L=1/(m*I+(F(22,7)/F(3,10))**2)
assert sum(F(1156,100)**j/factorial(j) for j in range(36))>100000
assert m*(F(246,1000)/10)**2>29
U=den/(m*F(246,1000)*F(204,1000)*F(9,10)**2)+F(4,100000)+F(4,2**29)
print("MSE upper, lower",U,L)
assert U<F(47,100000) and L>F(58,100000)
assert F(793*630,1000*861)<F(581,1000)
assert F(375+581,1000)<1
