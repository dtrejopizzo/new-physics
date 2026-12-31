from fractions import Fraction as F
from math import comb
from itertools import product
def tail(m,q):
    return sum(F(2*(2*j>m)+(2*j==m),2)*comb(m,j)*q**j*(1-q)**(m-j) for j in range(m+1))
for n in range(1,14,2):
    for w in product(range(2),repeat=n):
        h=sum(b^w[0] for b in w[1:])
        assert w[0]^(2*h>n)==(2*sum(w)>n)
    for q in (F(1,8),F(1,10),F(2,5)):
        assert tail(n,q)==tail(n+1,q)
m,N=17,100000
q,z=F(1,10),F(1,16)
qp=q+z*(F(1,2)-q)
assert qp==F(1,8)
e=tail(m,qp)
assert 2*N*e*e<F(32,1000)**2
g=(6*m-3)*(m-1)
heat=N*m*(1-z)*(F(1,2)-q)
assert g==1584 and heat==637500
print('majorities through 13; tail',e,'two-site budget',g,'mean heat in gap units',heat)
