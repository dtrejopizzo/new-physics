from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
def solve(M,b):
    M=[row+[t] for row,t in zip(M,b)]
    for i in R:
        M[i]=[x/M[i][i] for x in M[i]]
        for j in R:
            if i!=j:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [row[-1] for row in M]
A=[[sum(v for v,y in zip(row,W) if sum(y)==k) for k in R] for row in rows]
def thin(row,x):
    return [sum(row[j]*comb(j,k)*x**k*(1-x)**(j-k) for j in range(k,5)) for k in R]
def alt(x):
    q=thin([sum(c)/5 for c in zip(*A)],x)
    return solve([list(c) for c in zip(*A)],q)
print(alt(F(9,10)))
def peak(row,x):
    return (thin(row,x)[2]+2*x*x/25)/6
pi=alt(F(9,10))
assert min(pi)>0 and sum(pi)==1
assert [sum(a*b for a,b in zip(pi,col)) for col in zip(*A)]==thin([sum(c)/5 for c in zip(*A)],F(9,10))
def bern(row,i):
    # Degree-four values at five local nodes determine Bernstein coefficients.
    mat=[[F(comb(4,k))*F(j,4)**k*(1-F(j,4))**(4-k) for k in R] for j in R]
    return solve(mat,[peak(row,F(4*i+j,64)) for j in R])
b=max(max(bern(row,i)) for row in A for i in range(16))
print('P upper',b)
assert b==F(56,625)
N,m=100000,5000
L=F('.82')
e=F('.002')
v=(1-L**2+2*e+(F(N*N+m*m,(N-m)*(N-1))-1)*L*(1-L))/m
assert v<F('.0084')**2
risk=(F(112,N-m)+(F('.0084')+e)**2)/L**2
print('risk',risk)
assert risk<F('.00192')
assert F('1.0911')**5000*100 < F('1.1')**4625
assert F(112,95000)+(F('.0064')+e)**2<F('.00155')*F('.9')**2
print('false qualification < 1/100')
