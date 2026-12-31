from fractions import Fraction as F
x=[F(i,64) for i in (0,1,4,16,32,64)]
y=[0,4,3,2,1,0]
norm=sum((b-a)*(u*u+u*v+v*v)/3 for a,b,u,v in zip(x,x[1:],y,y[1:]))
s=[0]+[(v-u)/(b-a) for a,b,u,v in zip(x,x[1:],y,y[1:])]+[0]
jumps=list(zip(x,[b-a for a,b in zip(s,s[1:])]))
def logsum(z):
    r=(z-1)/(z+1)
    return 2*sum(r**i/i for i in range(1,43,2))
def lower(z,w):
    if not z:
        return 0
    k=0
    while z<1:
        z*=2
        k-=1
    return w*(logsum(z)+k*logsum(F(2)))-abs(w)*(1+abs(k))*F(3,3**43)
I=-sum(lower(a+b,-u*v*(a+b)**3/6) for a,u in jumps for b,v in jumps)/norm
assert I<F(1741,1000)
lam=F(19,20)
L=lam*F(165,128)**2/norm
pi=F(314,100)
lo=lam*F(273524,10**6)
hi=lam*(F(1741,1000)/(2*pi)+F(1,300))
N=100000
n=N//2
from math import factorial,isqrt
def exp_lower(z):
    return sum(z**k/factorial(k) for k in range(65))
def sqrtup(z):
    return F(isqrt(z.numerator*10**24//z.denominator)+1,10**12)
def up(z):
    return -(-z*10**9//1)
reset=4*N/exp_lower(F(30))
G=9
P=G+2
off=2*L*(F(1,2*P)+F(20,3)/(2*pi*P*G))
entry=L/(2*pi*G)
b=4*F(5,3)*entry**2/(F(1,2)-hi-off)
m=F(5,3)*entry**2/(F(1,2)-off)
rad=F(729,1000)*(1-F(1,8000000))*4*((lo-b)**2-b*b)
cut=F(145,1000)
d=rad-cut
assert off+hi<F(1,2) and 0<b<lo and d>0
tail=1/exp_lower(n*d*d/(4+F(8,3)*d))
risk=4*((sqrtup(F(2,n))+b/1000)**2/cut**2+4*tail)+4*reset
tv=sqrtup(N*m*m/(1-4*m*m))
sep=F(1682,1000)-4*(tv+reset)
print('G P',G,P)
for name,z in [('off',off),('pair shift',b),('single shift',m),('tail',tail),('joint risk',risk),('separate TV',tv)]:
    print(name,'upper ppb',up(z))
print('radial and separate risk lower ppb',-up(-rad),-up(-sep))
assert risk<F(1,100) and sep>1
