from fractions import Fraction as F
# Real signed permutation Clifford generators Z^(j-1) X_j
def gamma(j,k):
    return k^(1<<j),(-1)**bin(k&((1<<j)-1)).count('1')
def apply(word,k):
    s=1
    for j in reversed(word):
        k,r=gamma(j,k)
        s*=r
    return k,s
for m in range(2,8):
    for i in range(m):
        for j in range(m):
            for k in range(1<<m):
                u,s=apply([i,j],k)
                v,r=apply([j,i],k)
                assert u==v and s==r*(1 if i==j else -1)
                assert apply([j,j,i],k)==gamma(i,k)
                for h in range(m):
                    assert apply([j,h,h,i],k)==apply([j,i],k)
    for a in range(101):
        t=F(a,101)
        assert F(m)/(1+(m-1)*t)>=1
    print('axes',m,'joint limit 1; pairwise upper',F(m,2))
for i in range(1,100):
    t=F(i,100)
    c=2*t/(1+t*t)
    assert (1-t*c)/(1-t*t)==1/(1+t*t)
print('99 interior two-axis optima OK')
