from fractions import Fraction as F
from math import comb
def tail(m,q):
    return sum(F(int(2*i>m)*2+int(2*i==m),2)*comb(m,i)*q**i*(1-q)**(m-i) for i in range(m+1))
for m in range(1,12):
    for q in [F(1,10),F(2,5),F(1,2)]:
        w=sorted(q**bin(j).count("1")*(1-q)**(m-bin(j).count("1")) for j in range(2**m))
        assert sum(w[:2**(m-1)])==tail(m,q)
e=tail(13,F(1,10))
assert 200000*e**2<F(45,1000)**2
print('33 ordered spectra; q=1/10 m=13 lower half',e,'N=100000 pair distance < .045')
