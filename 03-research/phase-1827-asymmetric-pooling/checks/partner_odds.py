"""Exact conditional transition and scalar comparison checks."""
from fractions import Fraction as F
from itertools import product
law=[(F(2,3),F(3,5)),(-F(1),F(2,5))]
def avg(fun):return sum(p*fun(l) for l,p in law)
assert [avg(lambda l:l**j) for j in range(4)]==[1,0,F(2,3),-F(2,9)]
def R(x):return (1+x)/(1+F(2,3)*x)
def price(x,y):
    a=b=c=F(0)
    for (l,p),(m,q) in product(law,repeat=2):
        u,v=l*x,m*y
        k=F(3,20)*p*q/(1+(u+v)/2)
        A,B=l*(3+2*v),m*(3+2*u)
        a+=k*A*A
        b+=k*B*B
        c+=k*A*B
    def margin(x,y,a):
        return F(13,10)+F(17,60)*abs(x)-F(9,100)*x*x+F(3,50)*y*y-(1-x*x)*a-F(2,5)*R(x)
    h,j=margin(x,y,a),margin(y,x,b)
    assert min(h,j)>=0 and h*j>=(1-x*x)*(1-y*y)*c*c
grid=[F(i,20) for i in range(-19,20)]+[F(-999,1000),F(999,1000)]
for x,y in product(grid,repeat=2):
    assert (1-x*x)*avg(lambda l:l*l/(1+l*x))==F(2,3)*R(x)
    price(x,y)
print("conditional two-way comparisons",len(grid)**2)
for m in (F(0),F(3,5),F(6,7),F(1)):
    L=F(11,16)+F(3,16)*m
    a=L-F(2,3)
    b=F(17,60)*(1-m)+m/24
    c=max(4-4*m,F(8,3)-F(16,9)*m,2-m)-L-F(127,100)*(1-m)-F(13,120)*m
    assert min(a,c)>0 and 4*a*c>b*b
    print("endpoint",m,"discriminant margin",4*a*c-b*b)
