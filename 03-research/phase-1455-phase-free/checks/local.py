from fractions import Fraction as Q
from math import comb
def mass(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)
def info(m):
    double=Q(4,25)
    total=counts=double
    trace=double
    for n in range(m+1):
        for k in range(n+1):
            weight=mass(m,n,Q(3,5))*mass(n,k,Q(2,3))/m
            r=Q(k,n) if n else Q(0)
            z=Q(n*(m-n),m-1)
            a=Q(11,5)-Q(12,5)*r+Q(4,5)*r*r
            b=-Q(6,5)+Q(4,5)*r
            c=Q(4,5)
            A=(m-n)*Q(2,5)+n*a
            beta=Q(k*(n-k),n*(n-1)) if n>1 else Q(0)
            B=c*beta
            trace+=weight*(A+max(n-1,0)*B)
            term=(a-Q(2,5))**2*z/A
            if beta:
                term+=4*b*b*beta*(n-z/n)/(A+B)
                term+=B*(n-2+z/n**2)
            total+=weight*term
            diag=A+max(n-1,0)*B
            # squared sum of centered local likelihood ratios
            norm=(n-k)*Q(9,5)**2+k*Q(1,5)**2
            sm=(n-k)*Q(9,5)+k*Q(1,5)
            counts+=weight*(m*norm-sm**2)/(m-1)/diag
    assert trace==1 and total>=counts>=double
    return total,counts
for m in (2,4,8,16):
    full,count=info(m)
    print(m,'full and counts floor ppm',full*10**6//1,count*10**6//1)
from math import factorial
def upper(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
assert full>Q(239,100)*Q(113487,10**6)
assert count>Q(17,10)*Q(113487,10**6)
d=Q(4,25)
L=d*Q(99,100)
u=Q(7,100)
c=5*u*u/9
cut=Q(15,1000)
null=u*u*Q(113487,10**6)/(9*(u-c*Q(17,9)))
alt=-u*(2*L-d)/9+c*Q(13,81)*d
for name,val in [('false positive',upper(91000*(u*cut-null))),('false negative',15*(1-d+d*(Q(995,1000)/10+Q(5,1000)*10))**600+upper(91000*(-u*cut-alt)))]:
    print(name,'ceiling ppm',-(-val*10**6//1))
    assert val<Q(1,100)
