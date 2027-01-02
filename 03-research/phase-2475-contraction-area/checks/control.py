from fractions import Fraction as F
from itertools import combinations
def skew(n,e):
    return [[int((i,j)==e)-int((j,i)==e) for j in range(n)] for i in range(n)]
def gram(a,b):
    return [[sum(x*y for x,y in zip(i,j)) for j in zip(*b)] for i in zip(*a)]
def moment(a,b):
    return sum(a[i][i]*b[j][j]+a[i][j]*b[j][i] for i in range(len(a)) for j in range(len(a)))
count=0
for n in range(3,8):
    for e,f in combinations(combinations(range(n),2),2):
        a,b=skew(n,e),skew(n,f)
        assert moment(gram(a,a),gram(b,b))-moment(gram(a,b),gram(b,a))==4
        count+=1
for i in range(1,100):
    s=F(i,200)
    assert max(4*s+F(3,2),2*s+2)-2>=max(2*s,4*s-F(1,2))
print(count,'determinant identities and 99 powers passed')
