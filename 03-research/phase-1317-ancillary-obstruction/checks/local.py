from fractions import Fraction as F
from math import comb
for k in range(1,13):
    # k occupied orbitals in k doublets, classified by doubly occupied pairs
    weights=[comb(k,d)*comb(k-d,d)*2**(k-2*d) for d in range(k//2+1)]
    assert sum(weights)==comb(2*k,k)
    var=sum(F(w*(k-2*d),4) for d,w in enumerate(weights))/sum(weights)
    assert var==F(k*k,4*(2*k-1))
    assert (var<F(k,4))==(k>=2)
    if k<=3:
        print('k',k,'uniform exterior variance',var,'matching variance',F(k,4))
