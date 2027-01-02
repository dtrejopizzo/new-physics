from fractions import Fraction as F
from itertools import product
corners=list(product((-1,1),repeat=2))
for X,Y in product((F(-1),F(-1,3),F(0),F(1)),repeat=2):
 a=[(1+i*X+j*Y)/4 for i,j in corners]
 assert sum(a)==1 and sum(v*v for v in a)==(1+X*X+Y*Y)/4<=F(3,4)
 assert tuple(sum(u[k]*v for u,v in zip(corners,a)) for k in range(2))==(X,Y)
k=F('.98')
for a,b,c,d in product((0,1),repeat=4):
 z=(a-b)*(c-d)
 probs=[(1+s*k*z)/2 for s in (-1,1)]
 assert min(probs)>=0 and sum(probs)==1 and probs[1]-probs[0]==k*z
floor=(k*(F(1,64)-32*F(1,10**9)))**2/7
print('information floor ppb',int(floor*10**9))
assert floor>F('.000033')
