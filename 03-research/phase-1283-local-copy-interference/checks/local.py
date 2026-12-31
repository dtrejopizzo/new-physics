from fractions import Fraction as F
from math import factorial
for L in range(2,6):
    n=2*L
    def word(x,y):
        return sum(1<<(2*(b*L+i)+j) for j,b in enumerate((x,y)) for i in range(L))
    P={word(x,y) for x in range(2) for y in range(2)}
    A,B=word(0,1),word(1,0)
    assert A^B==(1<<(2*n))-1
    for i in range(2*n):
        T={w^(1<<i)^(1<<j) for w in (A,B) for j in range(2*n) if j!=i}
        assert T.isdisjoint(P) and len(T)==2*(2*n-1)
    assert [h for h in range(n+1) if (2*n-2*h)%(2*n)==0]==[0,n]
    print(L,'leakage supports and cycle OK')
assert F(141,100)**2<2
for N,m,w in [(8000,16,8),(600,22,3)]:
    x=2*N*F(m,100)**2/w**2
    assert sum(x**j/factorial(j) for j in range(20))>400
    print(N,'tail exponent',x)
