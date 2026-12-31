from fractions import Fraction as F
from math import factorial
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
pi=F(314159265358979323846,10**20)
assert pi<16*atan(F(1,5),18)-4*atan(F(1,239),19)
assert pi+F(1,10**20)>16*atan(F(1,5),19)-4*atan(F(1,239),18)
def si(k):
    x=k*pi
    assert x**161/factorial(161)<F(1,10**25)
    return sum((-1)**j*x**(2*j+1)/((2*j+1)*factorial(2*j+1)) for j in range(80))
s={k:si(k) for k in (1,2,3,4,6)}
rows=[]
for n in (2,4,6):
    row=[]
    for m in (1,3):
        x=4*(n*s[m]+m*s[n])/((m*m-n*n)*pi*pi)
        row.append(F(x*10**12//1,10**12))
    rows.append(row)
    print(n,*[int(z*10**12) for z in row])
    a=sum(u*u for u,v in rows)
    b=sum(u*v for u,v in rows)
    c=sum(v*v for u,v in rows)
    print('Gram millionth floors',*[z*10**6//1 for z in (a,b,c)])
def det(t):
    return (a-t)*(c-t)-b*b
err=F(1,10**10)
assert abs(sum(u*v for u,v in rows[:2]))>err
l=F(650,1000)
h=F(651,1000)
assert a>l*l+err and det(l*l+err)>0
assert det(h*h-err)<0
alpha=l
g=F(89,100)
W=F(11,10)/g/alpha
eps=F(8,10)/g/122
n=60000
risk=(6*(3*W**2/n+eps**2)+9*((3*W**2)**2/n+((1+eps)**2-1)**2))/4
ref=8/(5000*(g*alpha)**2)
def up(x):
    from math import isqrt
    return F(1+isqrt(x.numerator*10**20//x.denominator),10**10)
total=(up(risk)+up(2*ref))**2
print('risk ceilings millionths',*[int(z*10**6)+1 for z in (risk,total)])
assert risk<F(5257,10**6) and total<F(29,1000)
assert (6*pi)**2>F(45,2)*pi**2
