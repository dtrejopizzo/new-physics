from fractions import Fraction as F
from math import comb

# eigenvalues of equal-distance blocks: coefficients for distances 0,2,4
def spectra(m,j):
    d=comb(m,j)
    if d==6:return [(1,4,1)]+[(1,0,-1)]*3+[(1,-2,1)]*2
    return [(1,d-1,0)]+[(1,-1,0)]*(d-1)
def design(k):
    for l in range(k+1):
        for h in range(5-k):
            m,j=4-l-h,k-l
            for co in spectra(m,j):
                yield l,h,m,j,F(comb(4,l)*comb(4-l,h),comb(4,k)),co
def prob(k,t,p):
    b=t*p
    u=t+b
    for l,h,m,j,w,co in design(k):
        yield w*(1-u)**l*b**h*sum(c*t**r*u**(j-r)*(1-b)**(m-j-r)
             for r,c in enumerate(co) if c)
def solve(A,b):
    M=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(5):
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(5):
            if j!=i:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    return [r[-1] for r in M]
def rows(k,t):
    z=[F(i,4) for i in range(5)]
    A=[[comb(4,r)*p**r*(1-p)**(4-r) for r in range(5)] for p in z]
    return list(zip(*(solve(A,v) for v in zip(*(prob(k,t,p) for p in z)))))
t=F(2,5)
p=(1+t)/2
q=1-p
z=t/p**2
zp=(1-t)/(2*p**3)
scores=[]
for k in range(5):
    for y in [t,F(399,1000)]:
        A=rows(k,y)
        assert all(min(row)>=0 and sum(row)==1 for row in A)
    J=F(0)
    for l,h,m,j,w,co in design(k):
        x,b,c=co
        poly=x+b*z+c*z*z
        score=m/(2*p)-(l+h)/(2*q)+zp*(b+2*c*z)/poly
        J+=w*q**(l+h)*p**m*poly*score**2
    scores.append(J)
    print(k,'labels',len(list(design(k))),'information',J)
print('lower price',25/max(scores))
assert 25/max(scores)>F('3.27')
# Upper bound via 1499 exchange; r bath occupations, d=t/(1-t).
def ceiling(r,x):
    return F(25,4)*(2*x*(1-x)+(3*r*x*(1-x)-r*(r-1)*x*x)/12)
for r in range(5):
    # derivative 2(1-2t)+(3r(1-2t)-2r(r-1)t)/12
    # use direct coarse bound on competing r if derivative negative
    B=F(25,4)*(2*t*(1-t)+(3*r*t*(1-t)-r*(r-1)*F('.398')**2)/12)
    assert B<F('3.64')
    print('charge',r,'exchange ceiling',B)
