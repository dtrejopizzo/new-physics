from fractions import Fraction as Q
from math import prod
t,d,h=Q(9,10),Q(3,40),Q(1,250)
m=(Q(1,20)-h)/d
L,U,V=(3,12),(5,10),(9,6)
def sign(i):
    return int(i in U)-int(i in V)
def bit(i,j):
    return (i>>j)&1
def law(x):
    out=[Q(0)]*16
    for w in range(16):
        prob=prod(m if bit(w,j) else 1-m for j in range(4))+x*sign(w)
        assert prob>0
        for a in L:
            r=[t*bit(a,j)+h+d*bit(w,j) for j in range(4)]
            for z in range(16):
                out[z]+=prob*prod(r[j] if bit(z,j) else 1-r[j] for j in range(4))/2
    assert sum(out)==1
    for j in range(4):
        assert sum(out[z]*bit(z,j) for z in range(16))==Q(1,2)
    return out
a,b=Q(19,20)**2,Q(1,20)**2
x,gamma=Q(-1,200),Q(1,100)
assert m*m*(1-m)**2+x>gamma
out=law(x)
def mass(prob,pair):
    return sum(prob[j] for j in pair)
p,u,v=[mass(out,k) for k in (L,U,V)]
w=p+u
a=2*d*d*gamma
assert v==u+a
means=[]
for i,j in [(1,1),(1j,-1j)]:
    score=0
    for e in (-1,1):
        for f in (-1,1):
            s=-e*f
            cross=(f*j).conjugate()*(-e*i)
            assert cross in (-1,1)
            prob=(w+a*int(cross.real))/4
            assert prob==(w+s*a*(1 if i==1 else -1))/4
            score+=s*prob
    means.append(score)
assert means==[a,-a]
xp=x-a*a/(2*d*d*w)
assert -Q(1,100)<xp<x
opt=t**4*(1/(w-a)+1/(w+a))/2
assert opt==t**4/(p+mass(law(xp),U))
print('score difference',2*a,'relative Fisher gain',opt*w/t**4-1,'rival',xp)
