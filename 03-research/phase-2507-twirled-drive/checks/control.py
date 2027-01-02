from fractions import Fraction as F
from math import comb
def low(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k)),b**n)
def expminus(x):
    assert x>0
    a=t=F(1)
    for i in range(1,61):
        a*=x/i
        t+=a
    return 1/t
def shortage(mu,k):
    assert mu>k
    return expminus((mu-k)**2/(2*mu))
e=s=F(98,100)
D=F(2,10000)
p=4*e**10*s/81
x=(1-e)*(1-e*s)
delta=F(4,10000)
limit=F(16,10000)
risk=2*(limit/(1-D)+delta)
assert risk<F(41,10000)
assert F(66,1000)*(1-risk)/((1+x)**2*(1+4*x))-D/p>F(60,1000)
q=F(1,2)+(F(237,10000)-F(1,2))/(1+4*x)+3*(1-e)*(1-e*s)+risk+D/p
assert q<F(37,1000)
bad=[low(30000,2,D),low(6000,3,limit),low(18000,10,(1-D)*e**6/9/80)]
a=max(bad)+low(1650,79,F(60,1000))
b=1-low(1650,79,F(37,1000))+4*expminus(175*F(19,100)**2)
b+=2*shortage(9000*(e**6/18-D),350)
b+=shortage(46000*(p-D),1650)
for n,k,v in [(30000,2,3),(6000,3,80),(18000,10,120)]:
    b+=1-low(n,k,F(v,10**6))
print('Bounds per million',*[v*10**6//1+1 for v in (*bad,a,b)])
assert max(a,b)<F(1,20)
from itertools import permutations
# Exponents of i for H entries. Only off-diagonals are used.
def h(i,j):
    return 0 if 0 in (i,j) else (3 if (j-i)%3==1 else 1)
count=0
for perm in permutations(range(4)):
    if sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])%2:
        continue
    t=[0]+[h(perm[0],perm[j]) for j in range(1,4)]
    for i,j in permutations(range(4),2):
        assert (h(perm[i],perm[j])+t[i]-t[j]-h(i,j))%4==0
    count+=1
assert count==12
print('Tetrahedral lifts',count)
