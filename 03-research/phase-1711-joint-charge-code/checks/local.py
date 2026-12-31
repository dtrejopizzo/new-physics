from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
words=defaultdict(list)
for i,j in combinations(range(4),2):
    words[i//2+j//2,i%2+j%2].append((i,j))
assert words[1,1]==[(0,3),(1,2)]
assert sorted(map(len,words.values()))==[1,1,1,1,2]
for i in range(1,40):
    for j in range(1,40):
        f=[i,j,1,2]
        assert sum(f[x]**2+f[y]**2 for x,y in words[1,1])==sum(x*x for x in f)
N=99000
s=300
g=F(81,100)
q=g+F(47,1000)
bound=F(N,100000)*g*g*(1/(q+F(s,N))+(1-F(1,s))/q)
print('charge blocks',dict(words))
print('trace lower',bound,'millionths',int(bound*10**6))
assert bound>F(3,2)
pi=F(314,100)
def tail(j,L):
    return 8*j*j/(3*pi*pi*L**3*(1-F(j*j,L**2))**2)
from math import factorial
assert sum(F(18)**k/factorial(k) for k in range(31))>10**7
g=F(99*94,10000)**2*(1-tail(1,4))*(1-tail(2,4))
noise=2*sum(F(94,6)*(tail(j,18)+F(1,10**7))+F(1,1000) for j in (1,2))
q=g+noise
B=F(N,100000)*g*g*(1/(q+F(s,N))+(1-F(1,s))/q)
print('refined g lower, noise upper, trace lower millionths',int(g*10**6),int(noise*10**6)+1,int(B*10**6))
assert B>F(8,5)
