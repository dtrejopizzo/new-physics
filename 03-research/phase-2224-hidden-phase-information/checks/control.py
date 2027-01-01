from fractions import Fraction as F
from itertools import product
p=F(1,10)
T=((1-F(1,9000),F(1,9000)),(F(1,1000),F(999,1000)))
def step(v):
    return tuple(sum(v[i]*T[i][j] for i in range(2)) for j in range(2))
def likelihood(word):
    v=(1-p,p)
    for s in word:
        v=step(v)
        if s is not None:
            v=(v[0]/2,v[1]*s)
    return sum(v)
def report(label,v):
    print(label,'floor in 1e-6 units',v*10**6//1)
N=12
J=[]
weights={w:likelihood(w) for w in product((0,1),repeat=N)}
assert sum(weights.values())==1
for i in range(N):
    q=F(0)
    for w,a in weights.items():
        if w[i]: continue
        b=weights[w[:i]+(1,)+w[i+1:]]
        q+=(b-a)**2/(a+b)
    assert p*p<q<p
    J.append(q)
assert J==J[::-1]
report('12-cell quantum contrast information',sum(J[:6])/2)
v=(1-p,p)
for _ in range(8):
    v=step(v)
    v=(v[0]/2,v[1])
P=sum(v)
H=[]
for _ in range(24):
    v=step(v)
    H.append(v[1])
S=sum(H[::2])
R=sum(H[1::2])
info=1/(12*P*(1/S**2+1/R**2))
base=32*p*p/4
report('pilot acceptance',P)
report('32-cell passive contrast information',info)
report('ratio to best iid allocation',info/base)
assert info>6*base and info<32*p/4
# Separate training blocks with all payload cells measured along X.
margin=F(1,4)
from math import factorial
train=1250
A=(S+R)/2
second=(24*P+2*sum(H[i]*(p+(1-p)*(T[1][1]-T[0][1])**(j-i)) for i in range(24) for j in range(i+1,24)))/4
d=margin*A
exponent=train*d*d/(2*(second-A*A+14*d/3))
bound=2/sum(exponent**j/factorial(j) for j in range(24))
report('training failure upper',bound)
sym=A*A/(24*P)
report('randomized contrast information',sym)
report('budget adjusted local slope ratio',sym/base*F(1875,3125))
assert sym>7*base and bound<F(1,20)
