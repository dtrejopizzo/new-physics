from fractions import Fraction as F
from math import factorial,isqrt
def tail(z):
    return 1/sum(z**i/factorial(i) for i in range(70))
def up(z):
    return F(1+isqrt(z.numerator*10**20//z.denominator),10**10)
N=100000
a=F(99,100)
s=F(51,400)
d=F(1,25)
m=F(15,100)
g=F(988,1000)
k=F(19,10)
for y in [-d,d]:
    h=m*m+s*y
    assert (g+k*y)**2*s*s*(1/h+2/(m-h)+1/(1-2*m+h))<1
pi=F(22,7)
lower=N*(1+g)**2/(N+4*pi*pi+k*k+(g+k*d)**2*pi*pi/d**2)
hmax=m*m+s*d
L=95000
p=F(989,1000)
c=F(978,1000)
assert 1-F(1000,L-1)>p and 1-F(2000,L)>c
assert 1/c>4*m+2*s*d/F(8,100)
var=hmax*(1/c-2*p*m)**2+4*m*m*(m-c*(m*m-s*d))/p**4
bias=(hmax*up(F(1,250000))/c**2+2*m*m*up(F(1,500000))/p**3)*N/L+m*m/(L-1)/p**2
bath=N/s**2*(var/L+2*m*m/(p**4*L*(L-1))+bias*bias)
k=5500
n=32800
t=1-F(1000,k)
b=F(985,1000)
z=F(1,4)
w=F(92,100)*t*(z-z**3/6)
f=2*tail(2*F(5950-k)**2/14000)+16*tail(k*w*w/8)
f+=2*tail(2*F(34425-n)**2/81000)+4*tail(n*F(6,100)**2/2)
r=F(33,100)
assert (z+F(6,100))/b<r
assert r*r/(1-r*r)**3/b**4<F(1,4)
assert 1-(z/b)**2>F(93,100)
assert F(1000,n)-(1-b)<F(16,1000)
pilot=4/F(k)/(t*(1-z*z/6))**2
lin=2/(n*b*b*F(93,100))+4*pilot*F(16,1000)**2/(b*b*F(93,100))
phase=F(N,4)*((up(lin)+1/F(n))**2+10*f)
print('thousandth ceilings bath phase total, lower floor',*[int(x*1000)+1 for x in (bath,phase,bath+phase)],int(lower*1000))
assert bath+phase<F(359,100) and lower>F(3692,1000)
