from fractions import Fraction as F
from itertools import combinations
slots=[''.join(x) for x in combinations('12345',2)]
triples=['14 45 25','13 34 24','15 35 23']
assert sorted(' '.join(triples).split()+['12'])==slots
for s,t in zip(['12 34','13 24','14 23'],triples):
    a=set(s.split())
    for x,y in [('12','45'),('14','35'),('34','14')]:
        a={y if i==x else x if i==y else i for i in a}
    b=t.split()
    assert a<set(b)
    assert all(set(i)&set(j) for i,j in zip(b,b[1:]))
    assert [''.join(str(int(i in j)) for i in '12') for j in b]==['10','00','01']
for j,k in combinations(range(3),2):
    assert sorted(((j-k)*i)%3 for i in range(3))==[0,1,2]
e=F(521,10**6)
assert 1-3*e/2>F(9992,10000)
assert F(867,1000)**2>F(3,4)
assert 3*e*e/4<F(1,6)
assert 3*4+3*(3*2+3)==39
print('routing and Fourier residues OK; score > 0.9992 versus < 0.867')
