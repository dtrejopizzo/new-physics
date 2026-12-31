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
            z.append(sum(F(1,4)*prod(b if i in out else 1-b for i,b in enumerate(F((975-T)*(i in w)+(T+int((i in out)==sign))*(i in j),1000) + F((8 if i in w else 4)*bits[i],1000) for i in range(4))) for j in [(0,1),(2,3),(0,3),(1,2)] for out in active))
        vals.append(sum(z)/len(z))
 return (max if sign else min)(vals)
T=320
a=F(32,100)**2/4
A,C=[bounds((0,1),b) for b in (False,True)]
B,D=[bounds((0,3),b) for b in (False,True)]
assert A>D and B>2*a
N=100000
hi=2*C*D/(N*a*a*(C+D))
def info(p):
 return 4*a*a/p*(1+(a/p)**2/(1-4*(a/p)**2))
w=F(85355,100000)
assert (4*w-2)**2<2<(4*(w+F(1,100000))-2)**2
bad=w*A+(1-w)*B
good=(1-w-F(1,100000))*A+(w+F(1,100000))*B
lo=4/(24+N*(3*info(bad)+info(good))/4)
print(A,C,B,D)
print(hi,lo,hi*10**6//1+1,lo*10**6//1)
assert hi<F(2101,10**6) and lo>F(4166,10**6)
L,H=F(315,1000),F(325,1000)
V=F(3,5)**2*F(5,1000)**2+F(2,5)**2*F(254,1000)/6000
for T in range(315,325):
 c=bounds((0,1),True)
 d=bounds((0,3),True)
 assert bounds((0,1),False)>d
 risk=2*(F(13,100)**2*c+F(87,100)**2*d)/(97000*(L**2/4)**2)+(2*H/L**2)**2*V
 print(T,risk*10**6//1+1)
 assert risk<F(31,10000)
