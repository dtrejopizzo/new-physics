from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
pi=F(22,7)
m=F(1842,10000)
assert (1-F(9,1000))*(1-F(9,1000)-3*R-8*F(4,100))>m
u=(1-r)/2
assert u==F(1,51)
for p in (F(47,100),F(1,2),F(53,100)):
    prob=q*q*(p*e+(1-p*e)*u)**2/24**3
    print(p,'expected hits millionths',int(18844*prob*10**6),
          'no hit probability ppm lower',int((1-18844*prob)*10**6))
coef=m*q*q*F(47,100)**2*u*u/(8*24**3)
print('TV coefficient floor in trillionths',int(coef*10**12))
g=F(3560,1000000)
K=F(37,12)
n=34
bad=68*(1-F(78,100)**2)**(n//2)
for h in (10,20):
    t=F(h,500)
    low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(18,1000)/9)*F(991,1000)
    c=(low+top)/2
    x=pi*g
    D=(3*(x/2)**2/2+(3*(x/2)**3+(F(13,2)*x)**3)/24)
    tv=2*R*K*(D+2*pi*F(11,10**6))
    radius=(R*(top-c)+4*tv+4*bad/(q*q))/c
    print(h,'ambiguity diameter ppm upper',int(2*radius*10**6)+1)
