from itertools import combinations
M=((1,1,1,1),(1,-1,1,-1),(1,-1j,-1,1j),(1,1j,-1,-1j))
def double(a):
    return [M[i][a]*M[j][a+1]-M[j][a]*M[i][a+1] for i,j in combinations(range(4),2)]
x,y=double(0),double(2)
assert all(x) and all(y)
assert sum(a.conjugate()*b for a,b in zip(x,y))==0
for t in [x,y]:
    assert sum(z.conjugate()*z for z in t)==16
print('Both orthogonal double columns have support six')
