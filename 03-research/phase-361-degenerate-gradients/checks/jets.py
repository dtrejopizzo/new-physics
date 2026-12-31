from fractions import Fraction as F
from math import comb
def diff(p):
    return [i*x for i,x in enumerate(p) if i]
q=[0]*6+[(-1)**j*comb(6,j) for j in range(7)]
for _ in range(3):
    q=diff(q)
assert all(sum(F(x,i+j+1) for i,x in enumerate(q))==0 for j in range(3))
norm2=sum(F(x*y,i+j+1) for i,x in enumerate(q) for j,y in enumerate(q))
assert norm2>0
p=q
bounds=[]
for j in range(4):
    bounds.append(sum(map(abs,p)))
    if j<3:
        assert p[0]==sum(p)==0
    p=diff(p)
a,b=F('.04'),F(1,3)
C=1/max((bounds[j]+(a+b)*bounds[j+1]+a*b*bounds[j+2])/cap
        for j,cap in enumerate([F('.09'),F('.16')]))
print('unit bump norm squared',norm2,'admissible scale',C)
assert F(86,16000)*2*F('.38')>F('.018')*F('.18')
assert F('.398')*(1-F('.18')**2/2)>F('.38')
assert 2*F('3.142')*F('.398')**2<1
print('trace margin positive for 0 < r <= .18')
