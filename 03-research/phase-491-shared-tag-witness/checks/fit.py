from decimal import Decimal as D,getcontext
from math import comb
getcontext().prec=260
def fit(k,a,w):
 def moments(t):
    u=(-D(t)).exp()
    m=[1-u]
    for i in range(1,2*k):
        u*=D(t)/i
        m.append(m[-1]-u)
    return m
 m=moments(2*a)
 # complex lower incomplete gamma recurrence
 def mul(x,y):
    u,v=x
    r,s=y
    return u*r-v*s,u*s+v*r
 z=(D(1),-D(15)/a)
 inv=(D(1)/(1+z[1]**2),-z[1]/(1+z[1]**2))
 term=(D(1),D(0))
 re,im=term
 for j in range(1,350):
    term=mul(term,(0,D(15)/j))
    re+=term[0];im+=term[1]
 E=(-D(a)).exp()
 b=[mul((1-E*re,-E*im),inv)]
 t=D(1)
 for i in range(1,k):
    t*=D(a)/i
    u,v=b[-1]
    b.append(mul((u-E*t*re,v-E*t*im),inv))
 G=[[D(comb(i+j,i))/2**(i+j+1) for j in range(k)] for i in range(k)]
 A=[[G[i][j]*(m[i+j]+D(w)) for j in range(k)]+list(b[i]) for i in range(k)]
 for i in range(k):
    v=[x/A[i][i] for x in A[i]]
    A[i]=v
    for j in range(k):
        if j!=i:
            t=A[j][i]
            A[j]=[x-t*y for x,y in zip(A[j],v)]
 for row in A:
    print(*(round(x*10**100) for x in row[-2:]))
fit(96,48,'1e-7')
