from fractions import Fraction as F
from math import factorial
S=10**38
def arc(n):
    return sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(40))
pi=16*arc(5)-4*arc(239)
assert 20*S<5**81
P=int(S*pi)
def trig(x,odd):
    assert abs(x)<1 and factorial(40)>100*S
    return int(S*sum((-1)**(k//2)*x**k/factorial(k) for k in range(odd,40,2)))
def powers(x,n):
    c=trig(x,0)
    s=trig(x,1)
    a,b=S,0
    for i in range(n):
        yield a,b
        a,b=(a*c-b*s)//S,(b*c+a*s)//S
p=[b for a,b in powers(pi/194,194)][1:]
norm=sum(x*x for x in p)
a=[S*sum(x*y for x,y in zip(p,p[i:]))//norm for i in range(193)]
length=4096
assert length+192<=193*23
q=[b for x,b in powers(pi/(length+1),length+1)][1:]
den=sum(x*x for x in q)
a=[t*sum(x*y for x,y in zip(q,q[i:]))//den for i,t in enumerate(a)]
E=10**10
for j in range(4):
    n=len(a)-1
    a=[a[i//2]**2//S if i%2==0 else 4*sum((-1 if k%2 else 1)*a[abs(i//2-k)]*a[i//2+1+k]//(2*k+1) for k in range(n-i//2))//P for i in range(2*n+1)]
    E=200*E+10**6
    print('midpoint pilots',2**(j+1),'scaled loss lower',int(100000*(1-F(a[1]+E,S)**2)*1000),'in thousandths')
ds=[2232557,1649309,1278606,1034827,865682,742446,649002,575853,517102,468919,428712,394668,365483,340195,318079,298578]
a+=[0]
for j,dlt in enumerate(ds):
    a=[(200*a[i]*x+99*(a[abs(i-192)]-a[i+192])*y)//(200*S) for i,(x,y) in enumerate(powers(F(dlt,10**9),len(a)-192))]
    E=3*E+10**7
    assert E<S//100
upper=100000*(1-F(a[1]-E,S)**2)
assert 0<a[1]-E<S and upper<1
print('scaled orientation upper millionths',(upper*10**6).__ceil__())
c=F(10,11)
d=(1+3*c/4)/2
L=(1+F(702352223,708495360))/2
m=5768
f=F(100000,16*m)
B=f*((7*d/c**2-8*(2*L-1)**2)/L**2-1)/2+100000*(1-L)**2/(4*L**2)
C=f*(F(3,2)+F(50,152)+(1+d/2)/(c*L)**2)
u=f/(8*32*(c*L)**2)
s=F('0.054')
drift=F(1,5000)
assert 1-F(22,7)**2/(2*32**2)>F('.99')
assert F('0.96')*(s-drift)**2*64*m/42>24
assert 42/(64*F(m))<F('0.011')**2
extra=F('0.006')+6400000/F('2.7')**24+F('0.9')*(2*s+drift)**2
assert (1+1/L)/2<F('1.01')
h=-B-32*u-upper-100000*F('1.01')*drift**2
assert h>0 and 16*m+32+7680==100000
total=C+(12-2*c*c*(2*L-1)**2)*u+9*u*u/h+extra
print('scaled total upper millionths',(total*10**6).__ceil__())
assert total<F('3.94')
