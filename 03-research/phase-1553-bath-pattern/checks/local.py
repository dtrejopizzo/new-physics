from fractions import Fraction as F
from itertools import combinations
from math import prod
words=list(map(frozenset,combinations(range(4),2)))
AB=(words[0],words[-1])
t,b=F(1,10),F(4,5)
e=F(1,500)
def pair(w,r):
    def term(j,a):
        p=[t*(i in j)+b*(i in w) for i in range(4)]
        return prod((p[i] if i in a else 1-p[i])+r*((i in j)+(i in w)) for i in range(4))
    return sum((F(1,4) if j in AB else F(1,8))*term(j,a) for j in words for a in AB)
s=sum(pair(w,0) for w in words)/6
h=t*t/4
L=1/(1+100000*4*h*h/s)
S=max(pair(w,e) for w in words if w not in AB)
U=16*S/(52000*(t-e)**4)+(2*(t+e)/(t-e)**2)**2*(t+e+(t+e)**2/2)/25000+F(1,10**12)
print('nominal pattern masses',*(pair(w,0) for w in words))
print('outward millionths mass, risk upper, lower, ratio',-(-S*10**6//1),-(-U*10**6//1),L*10**6//1,L/U*10**6//1)
assert L>F(83734,10**6) and U<F(52528,10**6) and L/U>F(159,100)
assert (2*F(9,10)**2/3-F(52,100))==F(2,100)
assert 2*F(1,2**80)<F(1,10**12)
