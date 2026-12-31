"""Rational SLD, Bayes lower and self-normalized upper certificates."""
from fractions import Fraction as F
n=50000
eta=F(4,5)
def arrow(a,b,c,x,y):
    # Cross block c/sqrt(2), tangent (x/sqrt(2),y).
    det=a*b-c*c/2
    assert det>0
    return 4*(b*x*x/2+a*y*y-c*x*y)/det
def info(t):
    u=F(2,5)
    h=u*(1-u)
    j=u*u
    return (arrow(u,2*(u-3*j/2),h*t,h,j*t/2)
            +arrow(3*j/2,j,-j*t,j,-j*t/2))
avg=lambda f:F(2,5)*f(F(1))+F(3,5)*f(F(-2,3))
full=avg(lambda v:v*v)*avg(info)
count=F(6,25)*avg(lambda v:v*v)**2
print('SLD per coordinate full',full,'counted',count)
assert full<F(7,20) and count==F(8,75)
width=F(3,25)
lower=2/(n*full/(1-2*width**2)+10/width**2)
print('full minimax lower',lower)
assert lower>F(106,10**6)
lo,hi=F(79,100),F(81,100)
m=hi*(2-hi)+F(1,10000)
assert hi**4/2+2*hi**2-2*(2-eta)*lo**2-lo**4<0
exponent=n*lo**2/2/800
assert exponent>19 and F(27,10)**19>10**8
upper=(hi*m+m*m)/(n*(F(19,20)*lo**2)**2)+F(4,10**8)
print('independent minimax upper',upper)
assert upper<F(99,10**6)
# Independent expansion. Scale s by sqrt(2), giving rows a+p,c,r.
# In the occupied two-rail sector odd s count contributes 1/sqrt(2).
from itertools import product, combinations
sites=list(product(range(2),repeat=2))
pairs=list(combinations(range(3),2))
def minors(i):
    a,b=i
    l=[1-a,a,0]
    r=[1-b,0,b]
    return [l[j]*r[k]-l[k]*r[j] for j,k in pairs]
for v,t in product([F(1),F(-2,3)],repeat=2):
    for tangent in (False,True):
        def term(i,j):
            return F(1,4)*(v if tangent else 1)*(t if i[1]!=j[1] else 1)*((i[0]!=j[0])==tangent)
        M=[[sum(term(i,j)*minors(i)[a]*minors(j)[b] for i,j in product(sites,repeat=2))*eta**2/
             (2 if a<2 and b<2 else 1) for b in range(3)] for a in range(3)]
        # Entries connecting cr to the first two words are scaled by sqrt(2).
        u=eta/2
        j=u*u
        assert M==([[0,-j*v*t/2,0],[-j*v*t/2,0,j*v],[0,j*v,0]] if tangent else
                   [[j/2,0,-j*t],[0,j/2,0],[-j*t,0,j]])
print('signed exterior contractions verified')
# Validate independent records with signs chosen so the two X or Y parities agree.
for e in (lo,eta,hi):
    for theta in (-1,0,1):
        z3=z2=q3=q2=hz=hh=0
        for a,d in product((-1,1),repeat=2):
            for i,j in product((0,1),repeat=2):
                p=(1+F(a*d*theta))/4*(e if i else 1-e)*(e if j else 1-e)
                flag=int(d==1)*j
                h=a*i*(2*flag-eta)
                z3+=p*h
                q3+=p*h*h
                hz+=p*h*2*i*flag
                hh+=p*2*i*flag
                for sign in (-1,1):
                    r=(1+F(a*d*theta*sign))/8*(e if i else 1-e)*(e if j else 1-e)
                    h=sign*(2*i*int(a==1)-eta)*(2*j*int(d==1)-eta)
                    z2+=r*h
                    q2+=r*h*h
        m=e*(2-e)+(e-eta)**2
        assert z3==z2==e**2*theta and hh==e**2
        assert hz==(2-eta)*e**2*theta and q3==e*m and q2==m*m
print('independent sign and loss moments verified')
