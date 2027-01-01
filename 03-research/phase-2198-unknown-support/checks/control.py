from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod

def antisym(word,axes):
    for perm in permutations(range(len(axes))):
        parity=sum(i>j for k,i in enumerate(perm) for j in perm[k+1:])
        out=list(word)
        for i,j in enumerate(perm):
            out[axes[i]]=word[axes[j]]
        yield tuple(out),F((-1)**parity,factorial(len(axes)))

for weights in [(1,), (F(1,3),F(2,3)), (F(1,5),F(3,10),F(1,2))]:
    r=len(weights)
    a=F(prod(weights),r+1)
    mean=cross=0
    for refs in product(range(r),repeat=2*r):
        prob=prod(weights[i] for i in refs)
        word=(r,)+refs
        # Diagonal coefficient of the product with disjoint reference groups.
        if len(set(refs[:r]))<r:continue
        for out,v in antisym(word,range(r+1)):
            if out==word:mean+=prob*v
            if out[1:r+1]!=word[1:r+1]:continue
            for final,w in antisym(out,[0]+list(range(r+1,2*r+1))):
                if final==word:cross+=prob*v*w
    assert mean==a and cross==a*a
    print('rank, wedge mean, cross',r,mean,cross)
size=F(1,20)
for n in (1,2,5,10):
    for i in range(101):
        q=F(i,100)
        assert (1-q)**(19*n)*(1-(1-size)*(1-q)**n)<=size
q=F(1,10000)
assert (1-q)**18*(1-(1-size)*(1-q))>size
print('size grid 404, critical ratio', (1-size)/size)
for m in (1000,10000,100000):
    a=F(1,5**4*5)
    k=m//4
    print('references, rank-four conditional miss ceiling millionths',m,int((1-a)/(1+(k-1)*a)*10**6)+1)
