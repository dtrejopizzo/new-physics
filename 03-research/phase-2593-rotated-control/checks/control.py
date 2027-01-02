from fractions import Fraction as F
c=(1,0,-1,0)
for k in range(4):
    assert sum(c[t]*c[(t+k)%4] for t in range(4))==2*c[k]
for d in (1,2,8,128):
    assert sum(i==j for i in range(d) for j in range(d))==d
    e=F(1,2*d*d)
    assert e**3/(32*d*d)==e**4/16
    print('bands',d,'crossover',e)
assert [(-1)**i-(1-2*i) for i in range(3)]==[0,0,4]
