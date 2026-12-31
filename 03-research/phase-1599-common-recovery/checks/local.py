from fractions import Fraction as F
from itertools import combinations,product
from math import prod
t=F(9,10)
q=t*t
a=q/4
pairs=list(combinations(range(4),2))
def prob(k,h,d,w):
 return sum(F(1+(j in [pairs[0],pairs[-1]]),8)*prod(p if i in k else 1-p for i,p in enumerate(t*(i in j)+h+d*(i in w) for i in range(4))) for j in pairs)
for d,h in [(F(3,40),F(1,200)),(F(71,1000),F(9,1000)),(F(2,25),0)]:
 m=(F(1,20)-h)/d
 vals=[]
 for sign in [-1,0,1]:
    def dist(w):
        return m**len(w)*(1-m)**(4-len(w))+F(sign,100)*((w in [pairs[0],pairs[-1]])-(w in [pairs[1],pairs[-2]]))
    words=[tuple(i for i in range(4) if mask>>i&1) for mask in range(16)]
    assert sum(map(dist,words))==1 and min(map(dist,words))>0
    assert all(sum(dist(w) for w in words if i in w)==m for i in range(4))
    def out(k):return sum(dist(w)*prob(k,h,d,w) for w in words)
    assert out(pairs[0])==out(pairs[-1])
    vals.append(2*out(pairs[0]))
 assert vals==[F(32761,80000)+F(i,100)*d*d*F(481,200) for i in [-1,0,1]]
 assert a*a/vals[0]>a*a/vals[1]>a*a/vals[2]
 print(d,h,vals,'slope',(vals[2]-vals[0])*50/d**2)
print('recovery',F(1,4)-a,F(1,4)-a/2)
