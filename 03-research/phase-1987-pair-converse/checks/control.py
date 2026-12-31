from fractions import Fraction as F
# Basis e,e01,e10. Divide the full column by sqrt(2), preserving range.
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def solve(A,b):
    rows=[r+[v] for r,v in zip(A,b)]
    for i in range(len(rows)):
        pivot=rows[i][i]
        assert pivot>0
        rows[i]=[v/pivot for v in rows[i]]
        for j in range(len(rows)):
            if i!=j:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]
C=F(1,2)
for lag in range(1,25):
    q=F(1,2**lag)
    cols=[]
    for i in range(3):
        for j in range(3):
            v=[F(0)]*18
            for offset,rule in [(0,{0:(1,1),2:(0,-1)}),(9,{0:(2,1),1:(0,-1)})]:
                if i in rule:
                    a,z=rule[i]
                    v[offset+3*a+j]+=z
                if j in rule:
                    a,z=rule[j]
                    v[offset+3*i+a]+=q*z
            cols.append(v)
    gram=[[dot(x,y) for y in cols] for x in cols]
    m=3*q*q/(2+q*q+2*q**4)
    C-=m
    for a,b in [(1,0),(0,1),(1,1),(2,-3)]:
        target=[F(0)]*18
        target[0],target[9]=F(a),F(b)
        rhs=[dot(x,target) for x in cols]
        assert dot(target,target)-dot(rhs,solve(gram,rhs))==(a*a+b*b)*m
lo=C-F(1,2*4**24)
unit=10**12
assert int(lo*unit)==int(C*unit)
print('96 exact range distances passed')
print(int(lo*unit),'< 10^12 C <',int(C*unit)+1)
