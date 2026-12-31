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
s1=F(3,2)*S+2*inner(mul(a,a),cos(12))+inner(mul(a,a),cos(24))/2
s2=inner(b,b)+(S-inner(mul(a,a),cos(24)))/2
print(D//1,S,e,s1*1000//1,s2*1000//1)
assert 24**112*10**12<factorial(112)
assert 310*6**40*10**12<factorial(40)
assert 2*inner(u,u)<4 and 2*inner(v,v)<310**2
assert D>44+F(1,1000)
assert inner(u,u)*inner(v,v)<222**2
assert s1<F(11,10) and s2+F(1,10**8)<F(3,2)
l=F(23,100)
assert 12*l*l*F(3,2)<1
assert e<F(27,1000)**2 and S/2<F(585,1000)**2
B=6*l*l*((S/2-e)/4-F(27,2000)*F(612,1000))
J=36*l*l*44/(2*F(22,7)*222)
assert B*J*F(16,25)>F(9,10000)
print("sea imaginary overlap lower",B,"signal determinant lower",J)
print("absolute double slope above 9/10000")
