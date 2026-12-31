from fractions import Fraction as F
from itertools import product, combinations_with_replacement
rows=[r for r in product(range(4),repeat=4) if sum(r)==3]
def radius2(t):
    p=[(a-b,c-d) for a,b,c,d in t]
    a,b,c=sorted(sum((x-y)**2 for x,y in zip(p[i],p[i-1])) for i in range(3))
    if c>=a+b:
        return F(c,36)
    return F(a*b*c,9*(4*a*b-(a+b-c)**2))
values=[radius2(t) for t in combinations_with_replacement(rows,3)
        if min(map(sum,zip(*t)))>=2]
assert max(values)==F(13,18)
print(len(values),'unordered tables, maximum squared radius',max(values))
C=F('.649519')
assert C*C < F(27,64)
for b,l,U in [(F(1,2),F('.11422'),F('.649520')),(F(3,5),F('.09235'),F('.653198'))]:
    R2=(1+b)**3/(16*b)
    assert U*U>R2
    # h=R/2, y=h*b/(1+b)
    h=(U-F('.000001'))/2
    assert 4*h*h<R2
    assert (h+l)*(h*b/(1+b)+l)>((3-b)/8)**2
v=F('.32')
assert F('.628013')**2>(1+F(19,25)**2)/4
assert (1-v)*(C-F('.628013'))>v*F(2,5)*F('.11422')
for z in (F(2,5),F(1,2)):
    assert (1-v)*2*z*(C-F(5,8))>v*(F('.653198')+z*F('.09235')-C)
assert F('.601')**2>F(13,36)
assert F('.707107')**2>F(1,2)
assert (1-v)*F('.601')+v*F('.707107')<C
assert (1-v)*F('.601')+v*(F('.653198')+F(2,3)*F('.09235'))<C
print('all 32 percent inequalities strict')
