from fractions import Fraction as Q
from itertools import combinations,product
assert 21*(50000-340)<2**20
assert 21*(50000-340)>2**19
for n in range(2,7):
    k=n//2
    for z in product((-21,0,4),repeat=n):
        u=Q(sum(z)**2-sum(i*i for i in z),n*(n-1))
        p=[sum(z[i] for i in t) for t in combinations(range(n),k)]
        assert u==sum(Q(x*(sum(z)-x),k*(n-k)) for x in p)/len(p)
c=Q('.897')
assert 1-c*c>Q('.44')**2
h=Q('.675')
rate=160
assert 4*rate*Q('1.68')/(4200*h*Q('.44'))<1
checks=4*rate*(1-Q('.68')*Q('.655')*(1-Q('.01239')))/(h*Q('.44'))
assert checks<1210
g=Q(12,13)
K=Q(1,2)
floor=1/(1+12500*K*(1-g*g)/(2*(1-K*g*g)))
assert Q('.931')+1/(rate**2*floor)<Q('.966')
print('21 signed bits, partition identity n=2..6, clean expected checks < 1210')
print('oracle ratio upper millionths',int((Q('.931')+1/(rate**2*floor))*10**6)+1)
