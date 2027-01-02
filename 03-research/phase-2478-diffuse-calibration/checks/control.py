from fractions import Fraction as F
for m in range(16,513):
    k=1
    sizes=[]
    while k<=m:
        sizes.append(min(k,m-k+1))
        k*=2
    assert sum(sizes)==m and max(sizes)>=m//4
    assert all(d*d<=m*m for d in sizes)
    assert m//2-1>2*3
    assert F(m*(m-1)//2,m*m)<F(1,2)
for i in range(1,100):
    s=F(i,200)
    assert (4*s<=1)==(i<=50)
print('497 partitions and 99 scale comparisons passed')
