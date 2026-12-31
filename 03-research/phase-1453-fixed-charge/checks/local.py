from fractions import Fraction as Q
from math import comb
m=16
delta=Q(2,5)
ends=[(0,Q(2,5)),(Q(1,3),Q(3,5))]
def bound():
    result=0
    total=0
    for a in range(15):
        for b in range(15-a):
            c=14-a-b
            weight=comb(14,a)*comb(14-a,b)*Q(2,5)**(a+b)*Q(1,5)**c
            total+=weight
            h=Q(3*a+2*b+11*c,5)
            for p,x in ends:
                for r,y in ends:
                    D=(p+delta)*(1-r)+p*(1-r-delta)+h*p*(1-r)
                    D+=(r+delta)*(1-p)+r*(1-p-delta)+h*r*(1-p)
                    result+=weight*x*y*2*delta**2/D
    assert total==1
    return result
control=bound()
print('control ceiling ppm',-(-control*10**6//1))
def mass(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)
d,g=Q(4,15),Q(8,15)
w=(1-g)**8/2
w0=(d+(1-g-d)*(1-g)**7)/2
slope=d/2*(1-w+w*(1-g)**6)
second=((1-w)*d+w*((g+d)*(1-g)**7+(1-g-d)*mass(7,1,g))+w0*mass(8,1,g))/2
assisted=slope**2/second
print('ratio floor ppm',assisted*10**6//control)
def pilot(k):
    n=16-2*k
    wrong=(1-g)**k/2
    wrong0=(d+(1-g-d)*(1-g)**(k-1))/2
    L=Q(n,16)*d*(1-wrong+wrong*(1-g)**(n-2))
    R=Q(n,16)*((1-wrong)*d+wrong*((g+d)*(1-g)**(n-1)+(1-g-d)*mass(n-1,1,g)))
    R+=Q(k,16)*(wrong+wrong0)*mass(n,1,g)
    return L,R
for k in range(1,5):
    L,R=pilot(k)
    print(k,'F floor ppm',L**2*10**6//R,'ratio floor ppm',L**2*10**6//(R*control))
L,R=pilot(2)
u=Q(1,10)
c=5*u*u/9
cut=Q(16,1000)
null=u*u*control/(9*(u-c*Q(17,9)))
alt=-u*(2*L-R)/9+c*Q(13,81)*R
print('exponents floor',100000*(u*cut-null)//1,100000*(-u*cut-alt)//1)
assert control<Q(113487,10**6) and assisted>Q(116,100)*control
assert L**2/R>Q(1569,1000)*control
assert min(u*cut-null,-u*cut-alt)*100000>19
assert delta==Q(4,5)*Q(1,2)
assert Q(1,3)==Q(1,2)*delta/Q(3,5)
