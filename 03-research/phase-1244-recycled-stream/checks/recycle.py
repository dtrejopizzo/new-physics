from fractions import Fraction as F
from math import factorial,comb
N=100000
x=F(3,100)**2/2
assert 2400*F(3,100)-N*F(4,5)*x/(1-x)>35
err=8*317/sum(F(35)**i/factorial(i) for i in range(90))
target=F(176,10**7)
for a in (F(11,10**14),F(134,10**15)):
    lower=F(17593367,10**12)+a*F(N+1,2)*F(9999,10000)*(1-a*N/4)
    upper=F(17594339,10**12)+a*F(N+1,2)+err
    print(a,'risk trillionths',int(lower*10**12),int(upper*10**12)+1)
    assert upper<target if a==F(11,10**14) else lower>target
for n in range(1,11):
    edges=[[0]*n for _ in range(n)]
    for word in range(2**n):
        j=bin(word).count('1')
        for i in range(n):
            if word>>i&1:
                edges[j-1][i]+=1
    for k,row in enumerate(edges):
        assert row==[comb(n-1,k)]*n
        assert sum(row)**2==comb(n,k)*comb(n,k+1)*(k+1)*(n-k)
print('Full edge multiplicities verified through ten survivors')
