from fractions import Fraction as Q
from math import comb
# Moment of n independent fair signs as a polynomial in the site count.
# Its linear coefficient follows by exact interpolation at 0,...,k.
K=[0]
for k in range(1,11):
    j=2*k
    K.append(1-sum(comb(j-1,2*i-1)*K[i] for i in range(1,k)))
    def moment(n,r):
        return Q(sum(comb(n,s)*(n-2*s)**r for s in range(n+1)),2**n)
    def linear(f):
        return sum(Q((-1)**(n-1)*comb(k,n),n)*(f(n)-f(0)) for n in range(1,k+1))
    A=linear(lambda n:moment(n,j))/(j*(j-1))
    # Extract the hidden quadratic term by binomial expansion.
    B=linear(lambda n:comb(j+2,2)*moment(n,j))/((j+2)*(j+1))
    assert A==Q(K[k],j*(j-1)) and B==Q(K[k],2) and A
    print(k,A,B)
