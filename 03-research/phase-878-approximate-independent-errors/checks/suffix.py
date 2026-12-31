from itertools import product
from fractions import Fraction as F
# Three-level sine tokens, exact probabilities.
r={-1:F(1,4),0:F(1,2),1:F(1,4)}
for T in [1,2,4,7]:
    p=[{0:F(1)}]
    for n in range(1,8):
        p.append({k:sum(r[j]*p[-1].get(k-j,0) for j in r)
                  for k in range(-T,T+1)})
        mass=sum(p[n].values())
        check=0
        for seq in product(r,repeat=n):
            k=sum(seq)
            if max(abs(sum(seq[i:])) for i in range(n))>T:
                continue
            emitted=p[n][k]/mass
            target=1/mass
            for i,j in enumerate(seq):
                emitted*=r[j]*p[n-i-1][k-j]/p[n-i][k]
                target*=r[j]
                assert (T+k)+1==(1+j)+(T+k-j)
                k-=j
            assert emitted==target and k==0
            check+=emitted
        assert check==1
    print('T',T,'N=1..7 exact, final mass',mass)
