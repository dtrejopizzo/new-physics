from fractions import Fraction as F
from itertools import product
from math import comb
# Sign convention for decoding any single hit
for x,y in product((0,1),repeat=2):
    word=(x,x,y,y)
    votes=[(-1)**(b+(i>=2)) for i,b in enumerate(word)]
    for n in range(1,5):
        avg=sum(F(sum(v*m for v,m in zip(votes,mask)),n)
                for mask in product((0,1),repeat=4) if sum(mask)==n)/comb(4,n)
        assert avg==y-x
N=25000
eta=F(35,1000)
s=1-(1-eta)**4
m=10
n=N//m
z=(n+1)*s
# empty mass <= 1/((n+1)*s)
upper=4*(16/z+45/z**2+F(40,12*m*m))
assert F(1155,1000)**2>F(4,3)
lower=(2-F(1155,1000))*(1-N*eta**4/2)
assert upper<lower
print('trials',N,'electrons',4*N,'bins',m,'survival floor',eta)
print('passive risk lower millionths',int(lower*10**6))
print('interacting risk upper millionths',-(-upper*10**6//1))
print('local information ratio lower',int(s/(2*eta**4)))
# Conditional bias norm <= 4 sqrt(2) epsilon
eps=F(1,100)
bias=F(566,100)*eps
robust=4*(17/z+48/z**2+(F(183,1000)+bias)**2)
assert F(183,1000)**2>F(40,12*m*m)
assert robust<lower
print('perturbed risk upper millionths',-(-robust*10**6//1))
