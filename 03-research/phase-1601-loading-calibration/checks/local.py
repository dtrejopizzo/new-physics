from fractions import Fraction as F
from itertools import combinations,product
from math import prod
pairs=list(combinations(range(4),2))
active=[(0,1),(2,3)]
def bounds(w,sign):
 # exact polynomial Bernstein coefficients by symmetrizing multilinear site selectors
 vals=[]
 for k in range(3):
    for l in range(3):
        z=[]
        for bits in product(range(2),repeat=4):
            if sum(bits[i] for i in w)!=k or sum(bits)!=k+l:continue
            z.append(sum(F(1+(j in active),8)*prod(b if i in out else 1-b for i,b in enumerate(F((975-T)*(i in w)+(T+int((i in out)==sign))*(i in j),1000) + F((8 if i in w else 4)*bits[i],1000) for i in range(4))) for j in pairs for out in active))
        vals.append(sum(z)/len(z))
 return (max if sign else min)(vals)
win=F(85355,100000)
assert (4*win-2)**2<2
L,H=F(315,1000),F(325,1000)
n=24250
for T in range(315,325):
 A=[bounds((0,1),b) for b in (False,True)]
 B=[bounds((0,3),b) for b in (False,True)]
 assert A[0]>B[1]
 lo=(A[0]+3*B[0])/4
 hi=(1-win)*A[1]+win*B[1]
 a=F(T+1,1000)**2/4
 upper=hi/(n*(L**2/4)**2)+((2*H)/L**2)**2*(F(3,5)**2*F(5,1000)**2+F(2,5)**2*F(254,1000)/6000)
 lower=4/(4*25000*a*a/(lo/(1+(a/lo)**2/(1-4*(a/lo)**2)))+24)
 print(T,upper,lower,upper*1000000//1+1,lower*1000000//1)
 assert lo>2*a and upper<F(973,100000)
 if T==315: assert lower>F(103,10000)
assert 4*n+3000==100000
