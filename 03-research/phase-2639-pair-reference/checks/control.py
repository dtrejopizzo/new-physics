from fractions import Fraction as F
p=[F(1,4),F(1,2),F(1,4)]
assert sum(p)==1 and p[0]*p[1]==p[1]*p[2]==F(1,8)
# (1,sqrt(2),1) eigenvector of half adjacency, in Q[sqrt(2)]
v=[(1,0),(0,1),(1,0)]
for i,(a,b) in enumerate(v):
    neighbors=[v[j] for j in range(3) if abs(i-j)==1]
    assert tuple(sum(t) for t in zip(*neighbors))==(2*b,a)
assert 4*p[0]*p[1]==F(1,2)>F(1,4)
for i in range(33):
    for j in range(33):
        x,y=F(i,32),F(j,32)
        assert (16*x*(1-x)*y*(1-y)==1)==(i==j==16)
        assert 16*x*(1-x)*y*(1-y)<=1
print("1089 Gram checks; nested squared contrasts / s^2 = 1/8 and 1/2")
