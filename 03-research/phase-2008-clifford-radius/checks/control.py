from fractions import Fraction as Q
for m in (2,3,4,6,10):
    v=[[int(i==j)-Q(1,m+1) for j in range(m+1)] for i in range(m+1)]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))*Q(m+1,m)
    assert all(sum(row)==0 for row in v)
    for i,x in enumerate(v):
        for j,y in enumerate(v):
            assert dot(x,y)==(1 if i==j else -Q(1,m))
    for k in range(1,m+1):
        assert sum(dot(v[0],y) for y in v[:k])>0
    d2=2-2*dot(v[0],v[1])
    assert 4/d2==Q(2*m,m+1)>1
    print(m,d2,4/d2)
