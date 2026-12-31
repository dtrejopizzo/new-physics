from fractions import Fraction as F
from itertools import combinations,product
from math import prod
pairs=list(combinations(range(4),2))
active=[(0,1),(2,3)]
t=F(38,100)
a=t*t/4
assert F(98,100)-t/F(99,100)>F(596,1000)
assert t*(1/F(99,100)-1)<F(4,1000)
def p(w,d,h):
 return sum(F(1+(j in active),8)*prod(b if i in k else 1-b for i,b in enumerate(t*(i in j)+h+d*(i in w) for i in range(4))) for j in pairs for k in active)
def bounds(w):
 # exact polynomial Bernstein coefficients by symmetrizing multilinear site selectors
 vals=[]
 for k in range(3):
    for l in range(3):
        z=[]
        for bits in product(range(2),repeat=4):
            if sum(bits[i] for i in w)!=k or sum(bits)!=k+l:continue
            z.append(sum(F(1+(j in active),8)*prod(b if i in out else 1-b for i,b in enumerate(t*(i in j)+F(596*(i in w)+(8 if i in w else 4)*bits[i],1000) for i in range(4))) for j in pairs for out in active))
        vals.append(sum(z)/len(z))
 return min(vals),max(vals)
A=bounds((0,1))
B=bounds((0,3))
assert A[1]<F(1,2) and A[0]>B[1]
win=F(85355,100000)
assert (4*win-2)**2<2
lo=(A[0]+3*B[0])/4
hi=(1-win)*A[1]+win*B[1]
print('active',A,B,'local floor',lo,'quantum ceiling',hi,'ratio',lo/hi)
print('rounded outward',lo*100000//1,(hi*100000//1)+1,lo/hi*1000//1)
print('risks',hi/(25000*a*a),F(1,4)-a,F(1,4)-a/2)
assert max(sum((bits[x]^bits[2+y])==x*y for x,y in product(range(2),repeat=2)) for bits in product(range(2),repeat=4))==3
n=25000
upper=hi/(n*a*a)
lower=4/(4*n*a*a/(lo*(1-(a/lo)**2))+96)
assert lo>F(18038,100000) and hi<F(14633,100000) and lo/hi>F(123,100)
assert upper<F(45,10000) and lower>F(47,10000)
print('local minimax lower',lower,'ratio',lower/upper)
assert 2*100000*min(lo-F(163,1000),F(163,1000)-hi)**2>55
