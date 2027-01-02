from fractions import Fraction as F
from itertools import product
from collections import Counter
w=F(1,6)
e=F(9,10)
p=w*(1+2*(1-e)**2+3*(1-e)**4)
a=p+w*e**4
b=w*(e**2+e**4)
Q=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
v=2*F(39,40)*F(19,20)/(6*p+1)
h=w*w*e**8*(p+w)
weights={3:h,5:h*2*p**2,6:4*h*h,7:h*6*p**4}
best=[0,()]
tested=0
def visit(room,sizes,poly):
    global tested
    tested+=1
    score=sum(poly[k]*weights[k] for k in weights)
    if score>best[0]: best[:]=score,sizes
    for k in range(sizes[-1] if sizes else 2,min(7,room)+1):
        visit(room-k,sizes+(k,),[x+(poly[i-k] if i>=k else 0) for i,x in enumerate(poly)])
visit(24,(),[1]+[0]*7)
for n in range(5):
    for charges in product((1,2),repeat=n):
        speeds=Counter(sum(t for t,c in zip(word,charges) if c==1) for word in product((-1,1),repeat=n) if sum(t*c for t,c in zip(word,charges))==0)
        if speeds:
            if n==3:assert speeds==Counter({-2:1,2:1})
            else:assert set(speeds)=={0} and speeds[0]<=[1,0,2,0,6][n]
print("profiles",tested,"maximizer",best[1])
def ceil6(x):return -((-10**6*x.numerator)//x.denominator)
print("passive upper millionths",ceil6(best[0]))
print("fixed axes lower millionths",int(10**6*Q*v*v))
print("aligned lower millionths",int(2*10**6*Q*v*v))
print("ratio floors / 1000",int(1000*Q*v*v/best[0]),int(2000*Q*v*v/best[0]))
