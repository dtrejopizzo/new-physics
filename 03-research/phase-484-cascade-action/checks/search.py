from decimal import Decimal as D,getcontext
from math import comb
getcontext().prec=170
def fit(k,a,w):
 def moments(t):
    u=(-D(t)).exp()
    m=[1-u]
    for i in range(1,2*k):
        u*=D(t)/i
        m.append(m[-1]-u)
    return m
 m=moments(2*a)
 b=moments(a)
 G=[[D(comb(i+j,i))/2**(i+j+1) for j in range(k)] for i in range(k)]
 A=[[G[i][j]*(m[i+j]+D(w)) for j in range(k)]+[b[i]] for i in range(k)]
 for i in range(k):
    v=[x/A[i][i] for x in A[i]]
    A[i]=v
    for j in range(k):
        if j!=i:
            t=A[j][i]
            A[j]=[x-t*y for x,y in zip(A[j],v)]
 c=[r[-1] for r in A]
 norm=sum(c[i]*c[j]*G[i][j] for i in range(k) for j in range(k))/a
 return c
if __name__=='__main__':
 for k in [44,48,52,56]:
    fit(k,k//2,'1e-6')
 for x in fit(44,22,"1e-6"): print(round(x*10**65))
