from fractions import Fraction as Q
from math import comb
m=16
p,q=Q(1,5),Q(3,5)
a,b=q/p,(1-q)/(1-p)
def mass(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)
signal=sum(mass(m,k,p)*(a-b)**2*k*(m-k)/(m-1)/m/(k*a+(m-k)*b) for k in range(m+1))
d,g=Q(4,15),Q(8,15)
w=(1-g)**8/2
w0=(d+(1-g-d)*(1-g)**7)/2
slope=d/2*(1-w+w*(1-g)**6)
second=((1-w)*d+w*((g+d)*(1-g)**7+(1-g-d)*mass(7,1,g))+w0*mass(8,1,g))/2
assisted=slope**2/second
for key,x in [('signal',signal),('slope',slope),('second',second),('assisted',assisted),('ratio',assisted/signal)]:
    print(key,'floor ppm',x*10**6//1)
assert assisted>2*signal
u=Q(1,10)
c=u*u*Q(5,9)
cut=Q(1,100)
C=Q(4,27)+Q(1,81)
A=u-c*Q(17,9)
B=2*u/3
null=B**2*signal/(4*A)
alt= -u*(2*slope-second)/9+c*C*second
print('exponents floor',100000*(u*cut-null)//1,100000*(-u*cut-alt)//1)
assert A>0 and assisted>Q(22,10)*signal
assert min(u*cut-null,-u*cut-alt)*100000>20
